"""Usage log: one row per Qwen job, qwen-task run, bench or Opus dispatch in experiments/usage.csv.

Header (2026-10-14, Task 15): the Task 4 columns plus `calls` as the last column.
`BIOGRIPPER_USAGE` overrides the path (the tests point it at a temporary file).
"""
from __future__ import annotations

import csv
import datetime as dt
import os
import pathlib
import re
import threading

HEADER = ["timestamp", "phase", "role", "model", "prompt_tokens", "completion_tokens", "wall_s", "note", "calls"]
_LOCK = threading.Lock()

FOOTER = re.compile(r"\[qwen-task: ([^\]]*\bexit=-?\d+[^\]]*)\]")


def usage_path() -> pathlib.Path:
    env = os.environ.get("BIOGRIPPER_USAGE")
    if env:
        return pathlib.Path(env)
    return pathlib.Path(__file__).resolve().parents[2] / "experiments" / "usage.csv"


def _now() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def _blank(v) -> str:
    return "" if v is None else str(v)


def _ensure_header(path: pathlib.Path) -> None:
    """Create the file with the header, or add the `calls` column to a Task 4 file."""
    if not path.exists() or path.stat().st_size == 0:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="") as f:
            csv.writer(f, lineterminator="\n").writerow(HEADER)
        return
    with path.open(newline="") as f:
        rows = list(csv.reader(f))
    if rows and rows[0] != HEADER and rows[0] == HEADER[:-1]:
        with path.open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(HEADER)
            for r in rows[1:]:
                w.writerow(r + [""])


def log_usage(phase: str, role: str, model: str, input_tokens: int | None = None,
              output_tokens: int | None = None, calls: int | None = None, *, wall_s: float | None = None,
              note: str = "", path: pathlib.Path | None = None) -> dict:
    """Append one row. Tokens left blank when the caller does not know them."""
    path = path or usage_path()
    row = {"timestamp": _now(), "phase": phase or "", "role": role, "model": model or "",
           "prompt_tokens": _blank(input_tokens), "completion_tokens": _blank(output_tokens),
           "wall_s": "" if wall_s is None else f"{wall_s:.1f}", "note": note, "calls": _blank(calls)}
    with _LOCK:
        _ensure_header(path)
        with path.open("a", newline="") as f:
            csv.writer(f, lineterminator="\n").writerow([row[k] for k in HEADER])
    return row


def parse_footer(text: str) -> dict:
    """Fields of the last `[qwen-task: model=... mode=... session=... exit=N full=...]` line."""
    found = FOOTER.findall(text or "")
    if not found:
        return {}
    return dict(kv.split("=", 1) for kv in found[-1].split() if "=" in kv)


def log_qwen_task(footer: str | os.PathLike, phase: str, role: str, *, wall_s: float | None = None,
                  model: str | None = None, note: str = "", path: pathlib.Path | None = None) -> dict:
    """One usage row for a qwen-task run.

    `footer` is the run's stdout (or a path to a file holding it). The footer names the model,
    session, exit code and the full-output file; qwen-task does not report tokens, so the token
    columns stay blank and the note says `tokens_unreported` unless the footer carries
    `prompt_tokens=` and `completion_tokens=`.
    """
    text = str(footer)
    if isinstance(footer, os.PathLike) or (len(text) < 4096 and "\n" not in text and pathlib.Path(text).is_file()):
        text = pathlib.Path(text).read_text(errors="replace")
    f = parse_footer(text)
    pt, ct = f.get("prompt_tokens"), f.get("completion_tokens")
    parts = [p for p in [note, "" if (pt and ct) else "tokens_unreported",
                         f"session={f['session']}" if "session" in f else "",
                         f"mode={f['mode']}" if "mode" in f else "",
                         f"exit={f['exit']}" if "exit" in f else "no footer",
                         f"full={f['full']}" if "full" in f else ""] if p]
    log_usage(phase, role, f.get("model") or model or "", pt, ct, 1, wall_s=wall_s, note="; ".join(parts), path=path)
    return f
