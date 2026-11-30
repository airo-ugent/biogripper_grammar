"""Named one-shot Qwen jobs (plan Task 15, Step 6): one prompt in `prompts/<job>.md` and one
schema in `schemas/<job>.json` each, run through `QwenClient.json`, one usage row per job.

Job names use hyphens on the command line (`dfm-summary`), underscores in file names. The agentic
workers (`scout-worker`, Task 16; `designer-worker`, Task 21) are qwen-task runs through
`run_qwen_task`, not jobs.
"""
from __future__ import annotations

import json
import os
import pathlib
import time

from .qwen import QwenClient, QwenError
from .usage import log_usage

HERE = pathlib.Path(__file__).resolve().parent
JOBS = ("dfm-summary", "results-table", "trial-sheet", "assembly-guide", "catalogue-tables", "critic-explain")


def _stem(name: str) -> str:
    if name not in JOBS:
        raise KeyError(f"unknown job {name!r}; jobs: {', '.join(JOBS)}")
    return name.replace("-", "_")


def prompt_path(name: str) -> pathlib.Path:
    return HERE / "prompts" / f"{_stem(name)}.md"


def schema_path(name: str) -> pathlib.Path:
    return HERE / "schemas" / f"{_stem(name)}.json"


def load_job(name: str) -> tuple[str, dict]:
    return prompt_path(name).read_text(), json.loads(schema_path(name).read_text())


def run_job_text(name: str, text: str, qwen: QwenClient, *, phase: str | None = None,
                 note: str = "") -> dict | QwenError:
    """Run job `name` on input `text`; log one usage row whatever the outcome."""
    prompt, schema = load_job(name)
    t0 = time.time()
    out = qwen.json(prompt, text, schema)
    u = qwen.last_usage
    status = "ok" if isinstance(out, dict) else f"QwenError {out.kind}; escalate to Opus"
    log_usage(phase if phase is not None else os.environ.get("BIOGRIPPER_PHASE", ""), f"job:{name}",
              qwen.model, u.get("prompt_tokens"), u.get("completion_tokens"), u.get("calls"),
              wall_s=time.time() - t0, note="; ".join(p for p in (status, note) if p))
    return out


def run_job(name: str, inp: pathlib.Path, out: pathlib.Path, qwen: QwenClient) -> dict | QwenError:
    """Read `inp` as text, run the job, write the JSON answer to `out` (nothing on a QwenError)."""
    res = run_job_text(name, pathlib.Path(inp).read_text(), qwen, note=f"in={inp}")
    if isinstance(res, dict):
        out = pathlib.Path(out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(res, indent=2) + "\n")
    return res
