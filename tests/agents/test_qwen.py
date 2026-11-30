from openai import NotFoundError

from biogripper.agents.qwen import QwenClient, QwenError

SCHEMA = {"type": "object", "properties": {"a": {"type": "integer"}}, "required": ["a"]}


class FakeCompletions:
    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = 0
        self.kwargs = []

    def create(self, **kw):
        self.calls += 1
        self.kwargs.append(kw)
        txt = self.replies.pop(0)
        if isinstance(txt, Exception):
            raise txt

        class M:
            pass
        m = M()
        m.choices = [type("C", (), {"message": type("Msg", (), {"content": txt})()})()]
        m.usage = type("U", (), {"prompt_tokens": 10, "completion_tokens": 5})()
        return m


def test_malformed_twice_returns_error():
    c = QwenClient(base_url="http://x", model="m")
    fake = FakeCompletions(["not json", "{still bad"])
    c._client.chat.completions = fake
    out = c.json("s", "u", SCHEMA)
    assert isinstance(out, QwenError) and out.kind == "malformed" and fake.calls == 2


def test_schema_violation_then_ok():
    c = QwenClient(base_url="http://x", model="m")
    c._client.chat.completions = FakeCompletions(['{"a": "x"}', '{"a": 3}'])
    assert c.json("s", "u", SCHEMA) == {"a": 3}
    assert c.last_usage == {"prompt_tokens": 20, "completion_tokens": 10, "calls": 2}


def test_schema_violation_twice_is_schema_error():
    c = QwenClient(base_url="http://x", model="m")
    c._client.chat.completions = FakeCompletions(['{"a": "x"}', '{"b": 1}'])
    out = c.json("s", "u", SCHEMA)
    assert isinstance(out, QwenError) and out.kind == "schema"


def test_structured_outputs_first_then_response_format_after_non_json():
    c = QwenClient(base_url="http://x", model="m")
    fake = FakeCompletions(["not json", '{"a": 1}'])
    c._client.chat.completions = fake
    assert c.json("s", "u", SCHEMA) == {"a": 1}
    first, second = fake.kwargs
    assert first["extra_body"]["structured_outputs"] == {"json": SCHEMA} and "response_format" not in first
    assert "guided_json" not in first["extra_body"]
    assert second["response_format"]["type"] == "json_schema"
    assert second["response_format"]["json_schema"]["schema"] == SCHEMA
    assert "structured_outputs" not in second["extra_body"]


def _not_found():
    import httpx
    req = httpx.Request("POST", "http://x/chat/completions")
    resp = httpx.Response(404, request=req, json={"message": "The model `qwen3.8-flash-next` does not exist."})
    return NotFoundError("The model does not exist", response=resp, body=None)


def test_model_fallback_on_404():
    c = QwenClient(base_url="http://x", models=("qwen3.8-flash-next", "qwen3.8-27b"))
    fake = FakeCompletions([_not_found(), '{"a": 2}'])
    c._client.chat.completions = fake
    assert c.json("s", "u", SCHEMA) == {"a": 2}
    assert [k["model"] for k in fake.kwargs] == ["qwen3.8-flash-next", "qwen3.8-27b"] and c.model == "qwen3.8-27b"


def test_no_model_served_is_unavailable():
    c = QwenClient(base_url="http://x", models=("a", "b"))
    c._client.chat.completions = FakeCompletions([_not_found(), _not_found()])
    out = c.json("s", "u", SCHEMA)
    assert isinstance(out, QwenError) and out.kind == "unavailable"


def test_json_many_caps_streams(monkeypatch):
    monkeypatch.setenv("QWEN_MAX_STREAMS", "2")
    import threading
    import time
    live, peak, lock = [0], [0], threading.Lock()

    class Slow:
        def create(self, **kw):
            with lock:
                live[0] += 1
                peak[0] = max(peak[0], live[0])
            time.sleep(0.05)
            with lock:
                live[0] -= 1
            m = type("M", (), {})()
            m.choices = [type("C", (), {"message": type("Msg", (), {"content": '{"a": 1}'})()})()]
            m.usage = None
            return m

    c = QwenClient(base_url="http://x", model="m")
    c._client.chat.completions = Slow()
    out = c.json_many([("s", "u", SCHEMA)] * 6, parallel=10)
    assert out == [{"a": 1}] * 6 and peak[0] <= 2 and c.last_usage["calls"] == 6
