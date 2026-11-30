import csv
import json
import os
import stat

import pytest

from biogripper.agents.qwen import QwenError
from biogripper.agents.qwen_task import QwenTaskSpec, run_many, run_qwen_task

SCHEMA = {"type": "object", "properties": {"cards": {"type": "array"}}, "required": ["cards"]}


@pytest.fixture(autouse=True)
def _path(monkeypatch):
    monkeypatch.setenv("PATH", os.environ["PATH"])  # restored after each test


def _install(tmp_path, body):
    script = tmp_path / "qwen-task"
    script.write_text(body)
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    os.environ["PATH"] = f"{tmp_path}:{os.environ['PATH']}"


def fake_qwen_task(tmp_path, payloads):
    state = tmp_path / "n"
    state.write_text("0")
    argv_log = tmp_path / "argv"
    _install(tmp_path, f"""#!/usr/bin/env python3
import sys, json, pathlib
n = int(pathlib.Path("{state}").read_text()); pathlib.Path("{state}").write_text(str(n + 1))
with open("{argv_log}", "a") as f: f.write(json.dumps(sys.argv[1:-1]) + "\\n")
payloads = {json.dumps(payloads)}
prompt = sys.argv[-1]; path = prompt.split("Write the JSON to ")[1].split()[0]
pathlib.Path(path).write_text(payloads[n])
print("[qwen-task: model=qwen3.8-flash-next mode=plan session=s1 exit=0 full=/dev/null]")
""")
    return argv_log


def fake_served(tmp_path, served):
    # a qwen-task that answers only for the model in `served`, like the server on Mammoet
    log = tmp_path / "models"
    _install(tmp_path, f"""#!/usr/bin/env python3
import sys, pathlib
model = sys.argv[sys.argv.index("--model") + 1]
with open("{log}", "a") as f: f.write(model + "\\n")
if model != "{served}":
    print("[qwen-task: model=" + model + " mode=plan session=s0 exit=1 full=/dev/null]")
    print("[API Error: 404 The model `" + model + "` does not exist.]", file=sys.stderr); sys.exit(1)
path = sys.argv[-1].split("Write the JSON to ")[1].split()[0]
pathlib.Path(path).write_text('{{"cards": []}}')
print("[qwen-task: model=" + model + " mode=plan session=s1 exit=0 full=/dev/null]")
""")
    return log


def spec(tmp_path, **kw):
    return QwenTaskSpec(role="scout-worker", prompt_file=None, prompt="find cards", out_file=str(tmp_path / "o.json"),
                        schema=SCHEMA, dir=str(tmp_path), phase="G0", **kw)


def rows(usage_file):
    return list(csv.DictReader(usage_file.open()))


def test_invalid_then_valid_output_resumes_once(tmp_path, usage_file):
    argv = fake_qwen_task(tmp_path, ['{"oops": 1}', '{"cards": []}'])
    assert run_qwen_task(spec(tmp_path)) == {"cards": []}
    calls = [json.loads(line) for line in argv.read_text().splitlines()]
    assert "--resume" not in calls[0] and calls[1][calls[1].index("--resume") + 1] == "s1"
    r = rows(usage_file)
    assert len(r) == 2 and all(x["calls"] == "1" and x["role"] == "scout-worker" for x in r)
    assert "tokens_unreported" in r[0]["note"] and r[0]["model"] == "qwen3.8-flash-next"


def test_two_failures_return_schema_error(tmp_path, usage_file):
    fake_qwen_task(tmp_path, ['{"oops": 1}', 'not json'])
    out = run_qwen_task(spec(tmp_path))
    assert isinstance(out, QwenError) and out.kind == "schema"
    assert len(rows(usage_file)) == 2


def test_write_mode_flags(tmp_path):
    argv = fake_qwen_task(tmp_path, ['{"cards": []}'])
    run_qwen_task(spec(tmp_path, mode="write", worktree="w1", time="10m"))
    a = json.loads(argv.read_text().splitlines()[0])
    assert a[:3] == ["--write", "--worktree", "w1"] and a[a.index("--time") + 1] == "10m"


def test_stale_output_is_not_accepted(tmp_path):
    (tmp_path / "o.json").write_text('{"cards": [1]}')
    _install(tmp_path, '#!/bin/sh\necho "[qwen-task: model=m mode=plan session=s1 exit=0 full=/dev/null]"\n')
    out = run_qwen_task(spec(tmp_path))
    assert isinstance(out, QwenError) and out.kind == "schema"


def test_read_only_answer_block_is_written_to_the_file(tmp_path):
    full = tmp_path / "full.md"
    full.write_text('Summary: done.\n\n```json\n{"cards": [{"id": 1}]}\n```\n')
    _install(tmp_path, f'#!/bin/sh\necho "[qwen-task: model=m mode=plan session=s1 exit=0 full={full}]"\n')
    assert run_qwen_task(spec(tmp_path)) == {"cards": [{"id": 1}]}
    assert json.loads((tmp_path / "o.json").read_text()) == {"cards": [{"id": 1}]}


def test_falls_back_to_27b_when_flash_next_is_not_served(tmp_path, usage_file):
    log = fake_served(tmp_path, "qwen3.8-27b")
    assert run_qwen_task(spec(tmp_path, models=("qwen3.8-flash-next", "qwen3.8-27b"))) == {"cards": []}
    assert log.read_text().split() == ["qwen3.8-flash-next", "qwen3.8-27b"]
    r = rows(usage_file)
    assert [x["model"] for x in r] == ["qwen3.8-flash-next", "qwen3.8-27b"] and "404" in r[0]["note"]


def test_flash_next_served_is_used_without_trying_27b(tmp_path):
    log = fake_served(tmp_path, "qwen3.8-flash-next")
    assert run_qwen_task(spec(tmp_path, models=("qwen3.8-flash-next", "qwen3.8-27b"))) == {"cards": []}
    assert log.read_text().split() == ["qwen3.8-flash-next"]


def test_no_model_served_is_unavailable_not_schema(tmp_path):
    fake_served(tmp_path, "none")
    out = run_qwen_task(spec(tmp_path, models=("qwen3.8-flash-next", "qwen3.8-27b")))
    assert isinstance(out, QwenError) and out.kind == "unavailable"


def test_run_many_keeps_order(tmp_path):
    fake_served(tmp_path, "qwen3.8-flash-next")
    specs = []
    for i in range(3):
        d = tmp_path / f"w{i}"
        d.mkdir()
        specs.append(QwenTaskSpec(role="w", prompt_file=None, prompt="x", out_file=str(d / "o.json"), schema=SCHEMA,
                                  dir=str(d), models=("qwen3.8-flash-next",)))
    assert run_many(specs, parallel=50) == [{"cards": []}] * 3
