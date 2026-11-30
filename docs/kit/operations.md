# Operations: Slack, requests, bots, GPU window, print log

Conventions for the day-to-day running of the project (plan Task 4b; ops spec
`docs/specs/2026-10-14-ops-spec.md`; settlements D1, D2, D4, D8, D10 in
`docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md`). The orchestrator follows them;
Opus subagents never post to Slack themselves, they report to the orchestrator.

## Channels

| Channel (Slack name) | Who posts | What goes there |
|---|---|---|
| `#general` (`00--general`) | humans and the orchestrator | general talk; the orchestrator's progress report at the end of every working block (tasks moved, what is running, what is blocked) |
| `#request` (`01--requests`) | the orchestrator asks, humans answer in the thread | every decision or permission: print approval, print-finished notice and success confirmation, GPU request (Qwen stop), gate go/no-go, shortlist approval, protocol amendments after `prereg-v1`, any question the lead or curator cannot settle from the brief |
| `#investigate` (`02--investigate`) | humans open threads | questions to the investigator (local Qwen, read-only) about the project state |
| `#reports` (`03--reports`) | the reporter | the daily PDF at 18:00 |
| `#show-and-tell` (`04--show-and-tell`) | the orchestrator | renders, photos, plots, archive heat maps, ranked tables, videos |

Every post that shows hardware or a result names the `design_id` and the file path behind
each number. Never on Slack: secrets, CAD files (STL, STEP, 3MF). Renders, photos, plots and
videos are fine.

## Request templates

One message per request, the answer in its thread. Each message starts with a bold title
"Request: ...", names who is asked and the deadline, and ends with what the human should
reply. The orchestrator records the answer (who, when, what) where the decision lives: the
print log for prints, a `docs/decisions/` entry for decisions, the gate file for gates, the
`Requests` sheet of `docs/tasks.xlsx` for every request.

Print approval
```
Request: print approval, <print class>
Printer: h2d, nozzle <left|right>, material <TPU 95A|PETG|PLA>
File: <plate.gcode.3mf>, design_id <id>, parts <list>
Print class: calibration | finger proof | first print | trial
Estimate: <h:mm>, <g> g, supports <yes|no>
Plate-clear snapshot: attached
Reply "approved" (Raman, Francis or Elias) or say what to change.
```

Print finished
```
Request: print finished, job <job>, design_id <id>
Final snapshot: attached. The plate is ready for removal.
Reply "print OK" to confirm, or describe the defect. The part counts as printed only after
this confirmation; the inspection goes into hardware/prints/<job>.yaml.
```

Print failure
```
Request: print paused, job <job>, design_id <id>
Snapshot at layer <n>: attached. What I see: <spaghetti | detached | under-extrusion | ...>.
The print is paused. Reply "resume", "stop" or "stop and reprint".
```

GPU request
```
Request: GPU, <job name>
VRAM: <n> GB on <one|two> cards. Duration: <h>. Proposed start: <date> <20:00 to 07:00>.
While Qwen is stopped: no scouting batch, no design round, no Qwen job; the investigator
and the reporter are down too.
Reply "Qwen stopped" when done; I post "GPU job finished, please restart Qwen" at the end.
```

Gate go/no-go
```
Request: gate G<n> decision (Francis)
Evidence: <paths>. Reviewer verdict: <path to the review>.
Open items: <list or none>.
Reply "go", "go with conditions: ..." or "no-go: ...".
```

Decision or permission
```
Request: <question>
Options: (a) ..., (b) ...
Recommendation: <option> because <reason>. Needed by: <date>.
Reply with the option letter or your own answer.
```

## Investigator and reporter

Both live in `~/tools/slack-agents` (README there), outside this repo, and are not
reimplemented here (D9). Changes there go through Raman.

- Investigator: tmux session `inv`, `bun run start` in `~/tools/slack-agents/investigator`,
  local Qwen (`qwen3.8-flash-next`, read-only, 6 minute wall budget per answer). It reads
  the orchestrator's transcript, git and Slack activity. Humans open a thread in
  `#investigate`; `reset` and `help` work inside a thread.
- Daily report (since 2026-10-28, `docs/decisions/2026-10-28-daily-report-opus.md`): the
  orchestrator has an Opus writer draft the report from `scripts/daily_report.py` evidence, renders
  HTML and a two-page PDF, posts both to `#reports` about 18:30 and archives them in `~/reports/`.
  Fallback since 2026-11-03: cron `45 18 * * *` runs `scripts/daily_report_cron.py`, which does
  nothing if today's PDF exists and otherwise writes and posts the report with a headless writer,
  or posts a warning (log `~/.cache/daily-report/cron.log`; its posting path has not yet run live).
- Former reporter (cron line commented out on 2026-10-28, Elias in `#general`): cron `0 18 * * *` as user biobricks, `bun report.ts` in
  `~/tools/slack-agents/reporter`. It collects the day's transcript, Slack activity,
  commits, printer status, `docs/research-plan.md` and `docs/plans/README.md`, has
  local Qwen write a LaTeX report and posts the PDF to `#reports`. Archive in `~/reports/`,
  log in `~/.cache/slack-reporter/cron.log`. First run 2026-10-13. Since 2026-10-14 it reads
  the Research Plan instead of a root `STATUS.md` (one line in `report.ts`, approved by
  Elias in `#request`; backup `report.ts.bak-20261014`).
  The 2026-10-14 run failed (Qwen write call over its 900 s budget) while ten scouting
  workers shared the server, so no scouting batch, design round or other Qwen swarm starts
  between 16:00 and 18:30; a running batch is paused before 17:45 (`qwen-task --status`).
- Orchestrator: tmux session `orch`, `~/tools/slack-agents/start-orchestrator.sh`; one
  session at a time. Both bots are started by `~/tools/slack-agents/start-bots.sh`.

## Research Plan and tracker rhythm

- `docs/research-plan.md`: updated at every stage status change, every gate, every decision
  entry, and at least once a working day before 18:00 so the reporter sees it.
- `docs/tasks.xlsx`: sheets `Tasks` (ID, title, phase, gate, due, owner, agents and jobs,
  status, progress notes, blocked by, last update), `Gates` (date, needs, decision, decided
  by, decision file) and `Requests` (opened, channel, request, asked of, status, answer,
  closed). Updated on every task status change and every request opened or answered.
  Statuses: `not started`, `in progress`, `blocked`, `review`, `done`. Edited through
  `biogripper ops tracker` (Task 4b code) or openpyxl.

## GPU window

The two RTX PRO 6000 cards belong to Qwen (about 90 GB of 98 GB used on each). A GPU job
(the Genesis spike, batched GPU simulation, training):
1. is requested in `#request` with the template above (VRAM, duration, start time);
2. starts only after a human has replied that Qwen is stopped;
3. runs between 20:00 and 07:00;
4. ends with a `#request` message asking a human to restart Qwen.
Agents never stop Qwen. While Qwen is stopped, no scouting batch, design round or Qwen job
runs. MuJoCo on the CPUs needs no request.

## Print workflow and print log

Every print, in this order: approval in `#request`; plate-clear snapshot; `bambu print`;
snapshot at layer 3 or later; `bambu wait --snapshot` with the snapshots judged by the
orchestrator; on a failure, pause and post; on finish, the print-finished request with the
removal notice; human confirmation; inspection with callipers; `hardware/prints/<job>.yaml`
written and checked with `biogripper ops print-log check`. Trial prints additionally need
`experiments/shortlist-approved.md`, a readiness pass and a finger proof per design.
The print class (calibration, finger proof, first print, trial) is recorded in the log.
Schema and example: `hardware/prints/README.md`.

Camera recording (Raman, 2026-10-15): the user service `bambu-record` (`~/tools/bambu-agent/scripts/record.py`, unit in `~/.config/systemd/user/`) watches the H2D over
MQTT and records the LAN camera stream only while a job is in PREPARE, RUNNING or PAUSE, into
`/data/biobricks-printer/<date>-<time>-<job>/`: `video-NNN.ts` (stream copy, 10 min segments,
about 0.6 GB per hour), `frames/` (one JPEG every 30 s, extracted after the job) and `job.json`.
The access code never reaches the log. Check with `systemctl --user status bambu-record`; log in
`~/.cache/bambu-record.log`. A timelapse for `#show-and-tell` comes from
`~/tools/bambu-agent/scripts/timelapse.sh <job dir> <out.mp4> [seconds per frame, default 2.5]`
(25 fps, 720p; a 36 min print becomes about 22 s). First used for plate 1 of the first finger
on 2026-10-15 (`scratchpad/prints/plate-pla-timelapse-20261015.mp4`).

## Usage logging

Every Opus dispatch, Qwen one-shot job and `qwen-task` run writes one row to
`experiments/usage.csv` (timestamp, phase, role, model, prompt tokens, completion tokens,
wall-clock seconds, note, calls). `qwen-task` footers do not report tokens, so those rows leave
the token columns blank with the note `tokens_unreported`; a `qwen-task` attempt answered with
404 "does not exist" gets its own row before the run repeats on the next model (D12).
Implemented in `biogripper/agents/usage.py` (Task 15): `log_usage(phase, role, model,
input_tokens, output_tokens, calls, wall_s=, note=)` for dispatches, jobs and benches, and
`log_qwen_task(footer, phase, role)` for `qwen-task` runs. Bulk Qwen calls (`run_many`,
`QwenClient.json_many`, the bench) cap themselves at 24 parallel streams by default
(`QWEN_MAX_STREAMS`), leaving 8 of the server's 32 slots to the Slack bots.
