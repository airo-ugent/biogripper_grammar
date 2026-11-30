"""Qwen throughput bench (plan Task 4 Step 6, moved here in Task 15): N concurrent chat
completions of a fixed output length for each N, single-stream and aggregate output tokens per
second, one usage row per bench. Levels above the stream cap (24 by default; the Slack bots share
the server's 32 slots) are clamped unless `max_streams` is raised explicitly.
"""
from __future__ import annotations

import asyncio
import os
import statistics
import time

from openai import AsyncOpenAI, NotFoundError

from .qwen import max_streams as default_max_streams
from .qwen import model_order
from .usage import log_usage

PROMPT = "Write a long, detailed technical description of how a tendon-driven robotic finger works."


async def _pick_model(client: AsyncOpenAI, models: tuple[str, ...]) -> str:
    for m in models:
        try:
            await client.chat.completions.create(model=m, messages=[{"role": "user", "content": "ok"}], max_tokens=1)
            return m
        except NotFoundError:
            continue
    raise SystemExit(f"unavailable: none of {models} answered; ask in #request whether Qwen is down")


async def _one(client: AsyncOpenAI, model: str, tokens: int):
    t0 = time.perf_counter()
    r = await client.chat.completions.create(
        model=model, messages=[{"role": "user", "content": PROMPT}], max_tokens=tokens, temperature=0.7,
        # fixed output length; thinking off so the count is plain decode
        extra_body={"min_tokens": tokens, "ignore_eos": True, "chat_template_kwargs": {"enable_thinking": False}},
    )
    return r.usage.prompt_tokens, r.usage.completion_tokens, time.perf_counter() - t0


async def _level(client, model, n, tokens) -> dict:
    t0 = time.perf_counter()
    res = await asyncio.gather(*(_one(client, model, tokens) for _ in range(n)))
    wall = time.perf_counter() - t0
    per_stream = [c / w for _, c, w in res]
    return {"streams": n, "prompt": sum(p for p, _, _ in res), "completion": sum(c for _, c, _ in res),
            "wall": wall, "single": statistics.median(per_stream), "aggregate": sum(c for _, c, _ in res) / wall}


def clamp_levels(levels: list[int], cap: int) -> list[int]:
    return sorted({min(max(1, n), cap) for n in levels})


async def _bench(levels: list[int], tokens: int) -> tuple[str, list[dict]]:
    client = AsyncOpenAI(base_url=os.environ["QWEN_BASE_URL"], api_key=os.environ.get("QWEN_API_KEY", "none"),
                         timeout=600)
    model = await _pick_model(client, model_order())
    return model, [await _level(client, model, n, tokens) for n in levels]


def run_bench(levels: list[int], tokens: int = 256, phase: str = "G0", role: str = "qwen-bench",
              max_streams: int | None = None, echo=print) -> list[dict]:
    cap = max_streams or default_max_streams()
    use = clamp_levels(levels, cap)
    if use != sorted(set(levels)):
        echo(f"levels clamped to the stream cap {cap}: {use} (raise --max-streams to bench more)")
    model, rows = asyncio.run(_bench(use, tokens))
    echo(f"model {model}, {tokens} output tokens per stream")
    echo(f"{'streams':>7} {'single tok/s (median)':>22} {'aggregate tok/s':>16} {'wall s':>8}")
    for r in rows:
        echo(f"{r['streams']:>7} {r['single']:>22.1f} {r['aggregate']:>16.1f} {r['wall']:>8.1f}")
    note = "bench " + "; ".join(f"n={r['streams']}: single {r['single']:.1f} agg {r['aggregate']:.1f} tok/s"
                                for r in rows)
    log_usage(phase, role, model, sum(r["prompt"] for r in rows), sum(r["completion"] for r in rows),
              1 + sum(r["streams"] for r in rows), wall_s=sum(r["wall"] for r in rows), note=note)
    return rows
