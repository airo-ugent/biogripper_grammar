# 2026-10-14: Qwen serving facts, environment pins and throughput (plan Task 4)

Observed on Mammoet on 2026-10-14 between 13:20 and 13:30 CEST by the Task 4 dispatch (Opus),
read only. The server command line is in `scripts/serve_qwen.sh`.

## Model and server

- Model answering: `qwen3.8-flash-next` (served name), weights
  `RadixArk/Qwen3.8-Flash-Next-NVFP4` (NVFP4, `--quantization modelopt`), max model length
  1,010,000. `qwen-task "say ok"` answered `ok` (58.7 s wall, agentic overhead included);
  `qwen-task --model qwen3.8-27b "say ok"` returned `404 The model qwen3.8-27b does not exist`,
  the normal state under D12.
- Server: vLLM `0.1.dev20073+g8e685d198` in the Docker image `vllm/vllm-openai:qwen38-flash-next`
  (container `qwen4-flashnext`, started 10:22 by user louadria), both RTX PRO 6000 cards,
  host port 8084, about 90.5 of 97.9 GB used on each card.
- Flags against the 2026-10-05 proposal: `--tensor-parallel-size 2`, `--reasoning-parser qwen3`,
  `--enable-auto-tool-choice` and `--tool-call-parser qwen3_coder` match. Different or extra:
  `--max-model-len 1010000` (proposal 131072), `--max-num-seqs 32`, `--max-num-batched-tokens 4096`,
  expert parallel, MTP speculative decoding with 3 tokens, a request-tracking middleware
  (`mammoet_tracker.middleware`; the server logs requests, so confidential code stays out of
  Qwen, as the `qwen` skill says). No flag change is needed for this project.
- Authentication: `GET /v1/models` without the key returns 401; with the key, 200.

## Tools API smoke test (`tests/test_qwen_api.py`)

- Tool calling: a chat call with a `get_weather` dummy tool returns a `tool_calls` entry with
  `{"city": ...}` arguments. Pass.
- Guided JSON: `extra_body={"guided_json": schema}` is accepted and ignored by this build; three
  of three calls returned free JSON with the model's own keys (`segmentCount`,
  `segment_count`). Schema-constrained decoding works through
  `extra_body={"structured_outputs": {"json": schema}}` (3/3 valid) and through the OpenAI
  `response_format={"type": "json_schema", "json_schema": {...}}` (3/3 valid). The test keeps
  `guided_json` as an expected failure and tests the two working forms.
- Consequence for Task 15: `QwenClient.json` uses `structured_outputs` (or `response_format`),
  never `guided_json`, and still validates every answer against the schema.

## Throughput (`scripts/qwen_bench.py`, run once through `scripts/check_env.sh`)

256 output tokens per stream (fixed with `min_tokens` and `ignore_eos`, thinking off), one pass
per level, on the server shared with the investigator and reporter bots (their load at the
time was not measured). Row in
`experiments/usage.csv` (2026-10-14T13:28:17+02:00).

| Streams | Single-stream tok/s (median) | Aggregate tok/s | Wall s |
|---|---|---|---|
| 1 | 121.5 | 121.5 | 2.1 |
| 8 | 100.2 | 781.5 | 2.6 |
| 32 | 42.3 | 1303.2 | 6.3 |

`--max-num-seqs 32` caps concurrency at 32 sequences for all clients together; the bots take
slots from the same pool. MTP speculative decoding makes the rate depend on how predictable the
text is, so these are indicative for prose, not for JSON. For sizing Tasks 16 and 21: 8 to 16
concurrent workers keep about 100 tok/s each; 32 streams give the most total tokens at about
40 tok/s each.

## Pins

- `mujoco==3.15.0` resolved under `mujoco>=3.15,<3.16` (3.15.0 is the only 3.15 release, 2026-10-05;
  3.16.0 is current).
- `ribs==0.12.0` (pyribs, current release on 2026-10-14). The `GridArchive` smoke test passes.
- Others as resolved in `uv.lock`: Python 3.12.3 (system interpreter, used by uv), build123d
  0.11.1, openai 3.31.0, numpy 2.5.4, trimesh 5.1.1. uv 0.13.1 installed for the user in
  `~/.local/bin`. The `spike` extra (Genesis) is not installed.

## Secrets and tool paths

- Convention: secrets live in `~/.config/biogripper/env`, a shell file of `export VAR=...` lines,
  chmod 600, outside the repo. `scripts/check_env.sh` sources it; other shells run
  `. ~/.config/biogripper/env`. `scripts/env.example` lists the names with placeholders.
- The file holds `QWEN_BASE_URL=http://localhost:8084/v1`, `QWEN_API_KEY` (copied from the
  `QWEN_CUSTOM_API_KEY_*` entry in `~/.qwen/settings.json`), `QWEN_MODELS` and
  `BAMBU_STUDIO=/home/biobricks/tools/bambustudio/squashfs-root/AppRun` (the default path of
  `slice.sh`, `~/.local/share/bambu-agent/BambuStudio`, is a symlink to the same directory).
  `OPENALEX_API_KEY` and `S2_API_KEY` are still missing; `test_scout_keys_present` skips until
  they are set, and fails with `BIOGRIPPER_REQUIRE_KEYS=1`.

## Other checks

- `bambu list`: H2D (10.10.130.122) and P1S (10.10.130.226) answer.
- `slice.sh` on a 20 mm cube for the H2D: Generic PLA 20 min 3.60 g, Generic PETG 27 min 3.57 g,
  Generic TPU 23 min 3.67 g and Generic TPU for AMS 23 min 3.73 g, all on the right nozzle
  (extruder 2). Generic TPU on the left nozzle (`EXTRUDER=1`, external spool) fails with code -68
  ("Some filaments cannot be printed on the extruder mapped to"); PLA on the left nozzle slices.
- Slack bots: tmux sessions `orch` and `inv` present; the 18:00 reporter cron present.

## Open for the humans

1. `OPENALEX_API_KEY` and `S2_API_KEY` for scouting batch 1 (Task 16), to go into
   `~/.config/biogripper/env`.
2. TPU feed on the H2D: the slicer refuses Generic TPU on the left nozzle. Which nozzle and
   which TPU profile the lab uses for TPU bricks goes into `hardware/print-profiles/` (Task 11).
3. Whether the bots and the swarms may use all 32 server slots at once, or the swarm should cap
   itself (for example at 24) to leave room for `#investigate`.

- Decided by: no human decision taken; facts recorded by Claude (Opus 5.5) for the Fable
  orchestrator. The pins stand under plan Task 4; raising either is a decision-log entry.
