import csv
import json

import jsonschema
import pytest
from test_qwen import FakeCompletions

from biogripper.agents.jobs import JOBS, load_job, prompt_path, run_job, schema_path
from biogripper.agents.qwen import QwenClient, QwenError


@pytest.mark.parametrize("name", JOBS)
def test_every_job_has_prompt_and_schema(name):
    assert prompt_path(name).read_text().strip()
    _, schema = load_job(name)
    jsonschema.Draft202012Validator.check_schema(schema)
    assert schema["type"] == "object" and schema["required"]


def test_run_job_returns_parsed_object(tmp_path, usage_file):
    c = QwenClient(base_url="http://x", model="m")
    c._client.chat.completions = FakeCompletions(['{"explanation": "pitch_mm 30 over the 25 mm bound"}'])
    inp, out = tmp_path / "rep.json", tmp_path / "out.json"
    inp.write_text('{"errors": ["pitch_mm"]}')
    res = run_job("critic-explain", inp, out, c)
    assert res == {"explanation": "pitch_mm 30 over the 25 mm bound"} and json.loads(out.read_text()) == res
    (row,) = csv.DictReader(usage_file.open())
    assert row["role"] == "job:critic-explain" and row["calls"] == "1" and row["prompt_tokens"] == "10"


def test_schema_failure_twice_is_error_and_logged(tmp_path, usage_file):
    c = QwenClient(base_url="http://x", model="m")
    c._client.chat.completions = FakeCompletions(['{"md": 1}', '{"md": 2}'])
    inp, out = tmp_path / "results.csv", tmp_path / "out.json"
    inp.write_text("design_id,score\na,1\n")
    res = run_job("results-table", inp, out, c)
    assert isinstance(res, QwenError) and not out.exists()
    (row,) = csv.DictReader(usage_file.open())
    assert row["calls"] == "2" and "escalate to Opus" in row["note"]


def test_unknown_job():
    with pytest.raises(KeyError):
        schema_path("nope")
