"""One-shot JSON client for the local Qwen server (plan Task 15, D12).

Structured output: the vLLM build on Mammoet ignores `guided_json`
(docs/decisions/2026-10-14-qwen-serving.md). Each call asks for schema-constrained decoding with
`extra_body={"structured_outputs": {"json": schema}}`; after a reply that is not JSON the client
switches to `response_format={"type": "json_schema", ...}` for the remaining attempts. Every
answer is still validated with jsonschema.
"""
from __future__ import annotations

import json
import os
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

import jsonschema
from openai import (
    APIConnectionError,
    APITimeoutError,
    BadRequestError,
    NotFoundError,
    OpenAI,
)


@dataclass
class QwenError:
    kind: str  # malformed | schema | unavailable | error
    raw: str


class QwenUnavailable(Exception):
    pass


DEFAULT_MODELS = ("qwen3.8-flash-next", "qwen3.8-27b")  # D12: flash-next first, 27b if it is not served


def model_order() -> tuple[str, ...]:
    env = os.environ.get("QWEN_MODELS", "")
    return tuple(m.strip() for m in env.split(",") if m.strip()) or DEFAULT_MODELS


def max_streams() -> int:
    """Default cap on parallel streams for bulk calls (24 of the server's 32 slots; the Slack
    bots share the rest). `QWEN_MAX_STREAMS` overrides it."""
    return int(os.environ.get("QWEN_MAX_STREAMS", "24"))


MODES = ("structured_outputs", "response_format")


def _structured(mode: str, schema: dict, thinking: bool) -> dict:
    extra: dict = {"chat_template_kwargs": {"enable_thinking": thinking}}
    if mode == "structured_outputs":
        extra["structured_outputs"] = {"json": schema}
        return {"extra_body": extra}
    return {"extra_body": extra,
            "response_format": {"type": "json_schema", "json_schema": {"name": "answer", "schema": schema}}}


class QwenClient:
    def __init__(self, base_url: str | None = None, models: tuple[str, ...] | None = None, timeout: float = 120,
                 *, model: str | None = None, max_tokens: int = 4096, thinking: bool = False):
        self.models = tuple(models) if models else ((model,) if model else model_order())
        self.model = self.models[0]  # model last used, for usage.csv
        self.max_tokens = max_tokens
        self.thinking = thinking
        self.last_usage = {"prompt_tokens": None, "completion_tokens": None, "calls": 0}
        self._client = OpenAI(base_url=base_url or os.environ["QWEN_BASE_URL"],
                              api_key=os.environ.get("QWEN_API_KEY", "none"), timeout=timeout)

    def _create(self, **kw):
        # the current model first, then the others in order when the server says it does not exist
        order = [self.model] + [m for m in self.models if m != self.model]
        for m in order:
            try:
                r = self._client.chat.completions.create(model=m, **kw)
                self.model = m
                return r
            except NotFoundError:
                continue
        raise QwenUnavailable(", ".join(order))

    def _json(self, system: str, user: str, schema: dict, retries: int) -> tuple[dict | QwenError, dict]:
        usage = {"prompt_tokens": None, "completion_tokens": None, "calls": 0}
        msgs = [{"role": "system", "content": system + "\nAnswer with one JSON object only."},
                {"role": "user", "content": user}]
        mode, last, kind = MODES[0], "", "malformed"
        for _ in range(retries + 1):
            try:
                usage["calls"] += 1
                r = self._create(messages=msgs, temperature=0.0, max_tokens=self.max_tokens,
                                 **_structured(mode, schema, self.thinking))
            except QwenUnavailable as e:
                return QwenError(kind="unavailable", raw=f"no served model among {e}"), usage
            except (APIConnectionError, APITimeoutError) as e:
                return QwenError(kind="unavailable", raw=f"{e.__class__.__name__}: {e}"), usage
            except BadRequestError as e:
                last, kind = str(e), "malformed"
                mode = MODES[1]  # the server refused the first form; try the other
                continue
            u = getattr(r, "usage", None)
            for k in ("prompt_tokens", "completion_tokens"):
                v = getattr(u, k, None)
                if isinstance(v, int):
                    usage[k] = (usage[k] or 0) + v
            last = r.choices[0].message.content or ""
            try:
                obj = json.loads(last)
                jsonschema.validate(obj, schema)
                return obj, usage
            except json.JSONDecodeError as e:
                kind, err = "malformed", e
                mode = MODES[1]
            except jsonschema.ValidationError as e:
                kind, err = "schema", e
            msgs.append({"role": "assistant", "content": last})
            msgs.append({"role": "user", "content": f"Invalid: {err.__class__.__name__}: {str(err)[:200]}. "
                                                    "Return only a JSON object matching the schema."})
        return QwenError(kind=kind, raw=last), usage

    def json(self, system: str, user: str, schema: dict, retries: int = 1) -> dict | QwenError:
        out, self.last_usage = self._json(system, user, schema, retries)
        return out

    def json_many(self, items: list[tuple[str, str, dict]], parallel: int | None = None,
                  retries: int = 1) -> list[dict | QwenError]:
        """Several `json` calls in parallel, capped at `max_streams()` streams by default."""
        n = max(1, min(parallel or max_streams(), max_streams(), len(items) or 1))
        with ThreadPoolExecutor(max_workers=n) as ex:
            res = list(ex.map(lambda it: self._json(it[0], it[1], it[2], retries), items))
        tot = {"prompt_tokens": None, "completion_tokens": None, "calls": 0}
        for _, u in res:
            tot["calls"] += u["calls"]
            for k in ("prompt_tokens", "completion_tokens"):
                if u[k] is not None:
                    tot[k] = (tot[k] or 0) + u[k]
        self.last_usage = tot
        return [o for o, _ in res]
