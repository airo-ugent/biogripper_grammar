"""Against the live server (three calls). Skipped when QWEN_BASE_URL is unset."""
import csv
import os

import pytest

from biogripper.agents.jobs import run_job_text
from biogripper.agents.qwen import QwenClient

pytestmark = pytest.mark.skipif(not os.environ.get("QWEN_BASE_URL"), reason="QWEN_BASE_URL unset")

SCHEMA = {"type": "object", "properties": {"name": {"type": "string"}, "segments": {"type": "integer"}},
          "required": ["name", "segments"], "additionalProperties": False}


def test_live_json_matches_schema():
    c = QwenClient(timeout=180)
    out = c.json("You describe gripper fingers.", "A finger called vert-1 with 7 segments.", SCHEMA)
    assert out == {"name": "vert-1", "segments": 7}
    assert c.model in c.models and c.last_usage["calls"] >= 1 and c.last_usage["completion_tokens"]


def test_live_dfm_summary_job(usage_file):
    rep = {"status": "fail", "reasons": ["f0_seg00: mesh not watertight"], "per_part": [{"part": "f0_seg00"}]}
    out = run_job_text("dfm-summary", str(rep), QwenClient(timeout=180), phase="G0")
    assert isinstance(out, dict) and out["summary"] and len(out["top_reasons"]) <= 5
    (row,) = csv.DictReader(usage_file.open())
    assert row["role"] == "job:dfm-summary" and row["prompt_tokens"] and row["completion_tokens"]


def test_live_json_many_two_streams():
    c = QwenClient(timeout=180)
    out = c.json_many([("You describe gripper fingers.", f"A finger called f{i} with {i + 3} segments.", SCHEMA)
                       for i in range(2)], parallel=2)
    assert out == [{"name": "f0", "segments": 3}, {"name": "f1", "segments": 4}]
