# 2026-10-14: Qwen client, qwen-task launcher and DfM critic: deviations from plan Task 15

Implemented by an Opus dispatch for the Fable orchestrator. Code in `biogripper/agents/` and
`biogripper/critics/dfm.py`; tests in `tests/agents/` and `tests/critics/`.

1. Structured output. `QwenClient.json` asks for schema-constrained decoding with
   `extra_body={"structured_outputs": {"json": schema}}`, never `guided_json` (ignored by the
   server, `docs/decisions/2026-10-14-qwen-serving.md`). After a reply that is not JSON, or a 400
   from the server, the remaining attempts use `response_format={"type": "json_schema", ...}`.
   Every answer is validated with jsonschema. Thinking is off by default for one-shot jobs
   (`chat_template_kwargs.enable_thinking=False`). A second failure returns
   `QwenError(kind="malformed")` when the last reply was not JSON, `kind="schema"` when it was
   JSON that broke the schema (the plan returned `malformed` for both).
2. Stream cap. `run_many`, `QwenClient.json_many` and `biogripper qwen bench` cap parallel
   streams at 24 by default (`QWEN_MAX_STREAMS`), leaving 8 of the server's 32 slots to the
   Slack bots (the orchestrator's answer to open question 3 of the serving decision). The bench
   default is `--streams 1,8,24`; levels above the cap are clamped with a printed note unless
   `--max-streams` is raised. `scripts/qwen_bench.py` is now a thin wrapper.
3. Read-only workers. `qwen-task` in its default plan mode cannot write files, so the prompt also
   asks for the JSON as the last fenced `json` block of the answer; when the output file is
   missing or older than the run, the launcher takes that block from the run's `full=` file and
   writes it. A stale output file is deleted before the first run.
4. Usage log. `experiments/usage.csv` gains `calls` as its last column; the four Task 4 rows were
   migrated (bench 42 calls: one model probe plus 1, 8 and 32 streams; two `qwen-task` runs, 1
   each; tools-API probe 9, from its note). `log_usage` adds the column to an old-header file on
   first write. A `qwen-task` attempt answered with 404 "does not exist" gets its own row before
   the run repeats on the next model.
5. DfM thickness. trimesh's ray and proximity code needs `rtree`, which is not installed; the
   minimum-thickness estimate uses a numpy Moller-Trumbore ray cast instead (inward rays from
   400 surface samples, 5th percentile). Faces lying on the bed are not counted as overhang (the
   plan's sketch counted the bottom face of a cube, 1/6 of its area).
6. Interfaces not yet in main. `dfm_raw` reads Task 11's `CompileResult`/`PartRecord` and Task
   13's `SliceResult` by field name (Protocols in `critics/dfm.py`); the tests use stand-in
   dataclasses with the plan's fields. `biogripper dfm` reads `compile.json` and `slice.json` as
   plain JSON with those fields; the registry comes from `biogripper.grammar.bricks.load_registry`
   when Task 6 has landed, else defaults (0.8 mm minimum wall, 50 degree overhang). A part may
   carry an optional `brick` field to select its registry entry.

- Decided by: no human decision; recorded by Claude (Opus 5.5) for the Fable orchestrator.
