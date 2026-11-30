"""Tools-API smoke test against the running vLLM server (plan Task 4, Step 5): tool calling
and schema-constrained JSON.

Skipped when QWEN_BASE_URL is unset. Model order from QWEN_MODELS (D12): try the first,
repeat with the next when the server answers that the model does not exist.
"""
import json
import os

import pytest

pytestmark = pytest.mark.skipif(not os.environ.get("QWEN_BASE_URL"), reason="QWEN_BASE_URL unset")

MODELS = os.environ.get("QWEN_MODELS", "qwen3.8-flash-next,qwen3.8-27b").split(",")


@pytest.fixture(scope="module")
def client():
    from openai import OpenAI
    return OpenAI(base_url=os.environ["QWEN_BASE_URL"], api_key=os.environ.get("QWEN_API_KEY", "none"),
                  timeout=180)


def _chat(client, **kw):
    from openai import NotFoundError
    last = None
    for model in MODELS:
        try:
            return client.chat.completions.create(model=model.strip(), **kw)
        except NotFoundError as e:  # "The model ... does not exist"
            last = e
    raise last


WEATHER_TOOL = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"],
        },
    },
}


def test_tool_call(client):
    r = _chat(client, messages=[{"role": "user", "content": "What is the weather in Ghent? Use the tool."}],
              tools=[WEATHER_TOOL], tool_choice="auto", max_tokens=1024, temperature=0)
    calls = r.choices[0].message.tool_calls
    assert calls, f"no tool_calls; content={r.choices[0].message.content!r}"
    assert calls[0].function.name == "get_weather"
    args = json.loads(calls[0].function.arguments)
    assert "city" in args


SCHEMA = {
    "type": "object",
    "properties": {"name": {"type": "string"}, "segments": {"type": "integer"}},
    "required": ["name", "segments"],
    "additionalProperties": False,
}


PROMPT = [{"role": "user", "content": "Describe a gripper finger with a name and a segment count as JSON."}]

# The plan asked for extra_body={"guided_json": schema}. The vLLM build on Mammoet
# (0.1.dev20073+g8e685d198, 2026-10-14) accepts that field and ignores it: the model answers
# free JSON with its own keys. Schema-constrained decoding works through
# extra_body={"structured_outputs": {"json": schema}} and through the OpenAI
# response_format json_schema. See docs/decisions/2026-10-14-qwen-serving.md.
STRUCTURED = {
    "structured_outputs": {"extra_body": {"structured_outputs": {"json": SCHEMA}}},
    "response_format": {"response_format": {"type": "json_schema",
                                            "json_schema": {"name": "finger", "schema": SCHEMA, "strict": True}}},
}


@pytest.mark.parametrize("variant", sorted(STRUCTURED))
def test_structured_json(client, variant):
    import jsonschema
    r = _chat(client, messages=PROMPT, max_tokens=1024, temperature=0, **STRUCTURED[variant])
    data = json.loads(r.choices[0].message.content)
    jsonschema.validate(data, SCHEMA)


@pytest.mark.xfail(reason="guided_json is ignored by the vLLM build on Mammoet (2026-10-14); use structured_outputs",
                   strict=False)
def test_guided_json_legacy(client):
    import jsonschema
    r = _chat(client, messages=PROMPT, extra_body={"guided_json": SCHEMA}, max_tokens=1024, temperature=0)
    data = json.loads(r.choices[0].message.content)
    jsonschema.validate(data, SCHEMA)
