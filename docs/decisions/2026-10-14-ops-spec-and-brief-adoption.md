# 2026-10-14: operational spec and project brief adopted

Two documents arrived on 2026-10-14 and are stored verbatim: the operational specification
(`docs/specs/2026-10-14-ops-spec.md`) and the project brief (`docs/specs/2026-10-14-project-brief.md`).
The comparison with the 2026-10-05 spec and plan is
`docs/research/2026-10-14-ops-spec-and-brief-vs-plan.md`. Raman Talwar settled each difference
on 2026-10-14; this entry records the settlements and the concrete readings that the spec, the
plan, `CLAUDE.md`, the agents and the skills now follow. Items marked "proposed" are Claude's
readings of a settlement; they stand unless Francis or Raman change them, and the ones that
touch the protocol freeze in `prereg-v1` (G1).

## D1. Who leads: the ops spec

- Decision: the Fable orchestrator is the main research agent. It runs in the Slack-connected
  Claude Code session (`~/tools/slack-agents/start-orchestrator.sh`, tmux `orch`), drives the
  plan, keeps the Research Plan and the task tracker current, and runs the loops (scouting
  batches, design rounds, search arms) itself. It spawns Opus subagents (`.claude/agents/`);
  Opus subagents spawn Qwen workers through `qwen-task` (the `qwen` skill). Web search is
  delegated by the orchestrator to an Opus agent, which manages Qwen searchers.
- Replaces: "Fable plans with Francis and never runs inside a loop" (spec section 8,
  `CLAUDE.md`).
- Humans keep these decisions, requested in `#request`: print approval and print-success
  confirmation (approvers Raman, Francis, Elias, per `~/.config/bambu/NOTES.md`), stopping
  Qwen, gate go/no-go (Francis), shortlist approval (Francis, still written as
  `experiments/shortlist-approved.md`), and any change to score
  weights, task set or protocol after `prereg-v1`.

## D2. Slack: the ops spec

- Decision: communication with humans goes through Slack, five channels: `#general`
  (orchestrator and humans), `#request` (decisions, permissions, print approvals, print
  confirmations, GPU requests), `#investigate` (humans open threads with the investigator),
  `#reports` (the reporter's daily report at 18:00), `#show-and-tell` (the orchestrator posts
  qualitative results, images, videos and quantitative figures).
- `CLAUDE.md` changes: Slack joins git pushes and the AIRO OneDrive as the allowed ways off
  the machine. Kept (proposed): secrets are never posted; CAD files are not posted, renders
  and photos are.

## D3. Priority: library and paper combined

- Decision: two co-primary deliverables. (a) The library: bio-block cards, bricks with
  per-brick elite archives, the composition archive of gripper and wrist-gripper
  morphologies, CAD generators, print profiles, assembly guides, the kit documentation.
  (b) The IROS 2027 paper, whose contribution is the agentic quality-diversity design loop
  that produces that library and its sim-to-real check on cleaning tasks. The shortlist and
  the trial block stay as the paper's real-world evidence; the archive is the library's.

## D4. Documentation: the ops spec, kept under docs

- Decision: a living Research Plan, `docs/research-plan.md`, owned by the orchestrator
  (it may delegate edits to Opus with guidance), plays the business-plan role: goal, status
  per stage, next milestones, risks, open requests. Task management moves to an Excel file,
  `docs/tasks.xlsx`, layout owned by the orchestrator. Documentation stays under `docs/`
  in git, not `~/documentation`. The spec and the detailed plan stay as the binding record;
  the Research Plan points into them.
- Note: the reporter (`~/tools/slack-agents/reporter/report.ts`) reads `STATUS.md` at the
  repo root and `docs/plans/README.md`; pointing it at `docs/research-plan.md` is a one-line
  change outside this repo.

## D5. Quality-diversity: used at both levels, with the composite score and the novelty filter

- Decision: MAP-Elites style search is the search method at both levels of the brief:
  per-brick (brief stage 3) and composition (brief stage 6). The composite score is the
  fitness of the composition archive; the novelty filter stays in the funnel.
- Per-brick QD (proposed; new plan Task 14b, sim-engineer). For each segment, tip and wrist
  family: a MuJoCo bench scene, the brick YAML ranges as design variables, the validators and
  quick DfM as constraints, a family fitness and two behaviour descriptors, a grid archive,
  2,000 evaluations per family on CPU.
  | Family group | Bench | Descriptors (bins) | Fitness |
  |---|---|---|---|
  | Tips (`pad_*`, `tip_bistable`) | pad pressed on a plane at 5 N and dragged 5 cm | contact patch area (8 bins); lateral-to-normal force ratio (8 bins) | 0.7 fraction of 2 mm patch cells above 0.5 N + 0.3 (1 - normalised print cost) |
  | Wrist (`wrist`, `dxl_wrist`) | wrist with a 300 g payload and a 5 N tip load | lateral compliance (8 log bins); maximum bend angle (8 bins) | 0.7 load margin + 0.3 (1 - normalised print cost) |
  Locks, tendons, antagonists, hubs and mounts get no archive of their own; their
  parameters are searched at composition level. Calibration coupons (Task 18) are three elites
  per family spread over the descriptor grid instead of one canonical brick; after the fits
  the archives are re-run with the fitted parameters (the sim-to-real refinement loop of the
  brief). The library freeze (`library-v1`) carries each `printed_ok` brick with its archive;
  the composition search seeds brick parameters from the elites and mutates within the ranges.
- Composition QD (proposed; plan Tasks 10, 20, 21, 24). One descriptor space for every arm:
  b1 morphology class (finger set on a host gripper, complete two-finger, complete
  three-finger) times wrist (none, present): 6 cells; b2 reach slenderness, finger length over
  the largest cross-section width of the distal half: 5 bins (the "difficult-to-reach" axis);
  b3 compliance, lateral stiffness of the grasp frame under a 5 N probe: 5 log bins; 150 cells.
  Fitness: the pre-registered composite score. Each arm keeps its own archive.
  - Agent arm (LLM-driven MAP-Elites): the Opus lead reads its arm's archive heat map and
    results, writes the directive targeting empty or weak cells; Qwen workers propose; the
    funnel (validate, dedupe by design_id, tree-edit novelty against the arm's evaluated set,
    quick DfM, predicted b1 and b2 from geometry) filters; the lead selects K = 10; simulated
    candidates enter the archive by cell when they beat the cell's elite.
  - MAP-Elites arm (replaces the evolutionary arm): uniform selection of elites, the mutation
    and crossover operators of Task 8, batches of 10, ten batches.
  - Blind arm: uniform samples, inserted into an archive for the same metrics.
  - Optional workers-only arm: unchanged.
  - RQ2 at equal budget, 100 simulated candidates per arm. Metrics: QD-score (sum of elite
    scores shifted to be non-negative), coverage (filled cells over 150), best score.
  - Library run (not in RQ2): after the arms, a MAP-Elites run of 2,000 evaluations seeded
    with the union of the three archives fills the composition archive that ships with the
    library. It runs after the ten agent rounds, so isolation by ordering holds.
  - Shortlist: three designs from three different b1 cells among the elites, with the
    existing constraints (at least one complete gripper with a servo on the UR flange, at
    least one passive finger set on the Robotiq 2F-85).
- Archive library: pyribs (`GridArchive`), version pinned in Task 4.

## D6. Arm and base: simulated, base static

- Decision: every task scene carries the arm on its base. Arm: UR5e from MuJoCo Menagerie
  (commit `d7b481b`, 2026-10-13, BSD-style ROS-Industrial licence), vendored unchanged into
  `assets/arms/menagerie/universal_robots_ur5e/`; the `iso50` mount attaches at its
  `attachment_site`. The Kinova Gen3 (Menagerie, Kinova licence) is vendored as the
  alternative the brief names and is used only if the lab mounts one; the Robotiq 2F-85
  (Menagerie) is vendored as the host gripper for `rq85_finger` designs and the baseline.
- Base: the beam-shaped platform that moves vertically on the real setup is a static box in
  simulation; its top height is a scene parameter set per task family so that the five
  approach poses are reachable (proposed default 0.75 m, fixed per family at G1). The arm
  follows the scripted primitives through inverse kinematics with an admittance loop on the
  surface normal, the same primitives as on the robot.
- Consequences: a reachability validator (IK solution for the five approach poses of each
  pair, joint limits respected); the payload check against the UR5e's 5 kg; per-candidate
  simulation cost rises and is measured in Task 5.

## D7. Actuation: Dynamixel bricks are created

- Decision: tendon via a Dynamixel spool stays the default; new brick families with an
  integrated Dynamixel: `dxl_joint` (a segment with the servo as a direct-drive joint, servo
  model from the inventory) and `dxl_wrist` (a servo-driven wrist joint). Combinations are
  allowed (servo proximal joint with a tendon-driven distal chain). They enter the library
  through the usual route (card, curator promotion, cad-engineer template with a decision
  entry, calibration). MJCF: position actuators with the servo's torque and speed limits;
  readiness: servo margin and cable routing through `cable_in`/`cable_out`; the mass budget
  becomes printed mass under 400 g and total mass with servos under 1 kg.

## D8. GPU: the ops spec

- The two RTX PRO 6000 Blackwell cards (96 GB each, about 90 GB used by Qwen on 2026-10-14)
  belong to Qwen. Only a human stops Qwen; the orchestrator asks in `#request` with the VRAM
  estimate and the expected duration. GPU jobs (the Genesis spike, batched GPU simulation, any
  training) run at night (proposed window 20:00 to 07:00). While Qwen is stopped, no scouting
  batch, design round or Qwen job runs. MuJoCo on the Threadripper CPUs is the default and
  needs no request.

## D9. Duplicates removed from the repo plan

Checked against the tools on Mammoet on 2026-10-14:
- Printer control: true duplicate. `~/tools/bambu-agent` (`bambu` CLI, skill `bambu`) does
  status, snapshot, upload, print, pause, stop and wait over LAN for the H2D. The plan's
  `biogripper/compiler/slice/printer.py` (`bambulabs_api`), the `biogripper print` command and
  the `BAMBU_IP`, `BAMBU_ACCESS_CODE`, `BAMBU_SERIAL` variables are dropped. Printer
  configuration lives in `~/.config/bambu/`. The bambu flag `--calibrate` (printer vibration
  and flow calibration) is unrelated to the repo's former `--calibration` (print class); the
  print class is now recorded in the print log.
- Slicing: partial duplicate. `~/tools/bambu-agent/scripts/slice.sh` drives the Bambu Studio
  CLI and flattens the profile inheritance the CLI cannot resolve (without it jobs print in
  the air). The plan's own CLI invocation is dropped; `biogripper slice` calls `slice.sh`
  per part and per material plate and parses `slice_info.config` for time, grams and support.
  `hardware/print-profiles/` keeps the material mapping (printer, process, filament, nozzle).
  `BAMBU_STUDIO_CLI` is replaced by slice.sh's `BAMBU_STUDIO`.
- Qwen: partial duplicate. `qwen-task` is an agentic Qwen Code CLI (tools, worktrees,
  resume, wall budget). The plan's hand-built tool-calling loop (`QwenAgent`) duplicates it
  and is dropped: the scout and designer workers are `qwen-task` runs spawned by Opus agents,
  calling `biogripper` subcommands as their tools and writing JSON files that the package
  validates against the schemas. The one-shot JSON jobs (`dfm-summary`, `results-table`,
  `trial-sheet`, `assembly-guide`, `catalogue-tables`, `critic-explain`) keep the thin
  `QwenClient.json` over the vLLM OpenAI API: they are called from Python in bulk with schema
  validation, which `qwen-task` does not offer, so this is not a duplicate.
- Slack bots: the investigator, the reporter and the orchestrator channel live in
  `~/tools/slack-agents`; the repo documents them and does not reimplement them.
- Outside the repo and not touched: `~/tools/bambu/bambu.py` and `~/tools/bambu-agent/bambu.py`
  are byte-identical; the skill and `~/.config/bambu/NOTES.md` point at `~/tools/bambu`.

## D10. Printing: the ops spec

- Printers (fact correction): the lab's controllable printer is a Bambu H2D (two nozzles: the
  AMS feeds the right, the external spool the left) in LAN Only and Developer Mode; a P1S is
  cloud-connected and status-only. The spec's "H2S" becomes "H2D". The kit convention of
  bolted soft-hard joints stays (repairability), although the H2D could print TPU and PLA in
  one job.
- Workflow for every print: approval in `#request` (printer, file, filament, time, print
  class: calibration, finger proof, first print or trial); plate-clear snapshot; `bambu
  print`; snapshot at layer 3 or later to confirm extrusion; `bambu wait --snapshot` in the
  background with snapshots judged by the orchestrator; on a failure, pause and post to
  `#request`; on finish, post the snapshot to `#request` asking for removal and for a success
  confirmation. A part counts as printed only after a human confirms. Then inspection:
  dimensions of the key features (pin holes, tendon channels, walls) with callipers, defects,
  logged in `hardware/prints/<job>.yaml` with the design_id. Trial prints keep their extra
  gate (shortlist approval, readiness pass, finger proof).

## D11. Tasks: unchanged

- The twelve task-target pairs stay as written in spec section 6.1.

## D12. Qwen model order (added 2026-10-14, later the same day)

- Fact: a test run on 2026-10-14 reached `qwen3.8-flash-next` through `qwen-task`; the same
  run with `--model qwen3.8-27b` returned `404 The model qwen3.8-27b does not exist`. The local
  server runs one of the two at a time, and which one varies.
- Decision (Raman Talwar): every Qwen call tries `qwen3.8-flash-next` first; if the server
  answers that the model does not exist, the same call is repeated once with `qwen3.8-27b`.
  Implemented in `QwenClient` and `qwen_task.py` (plan Task 15) from `QWEN_MODELS` (default
  `qwen3.8-flash-next,qwen3.8-27b`), which replaces `QWEN_MODEL`. If neither model answers,
  the call fails as `unavailable`, not as a schema failure, so it does not trigger the Opus
  escalation; the orchestrator asks in `#request` whether Qwen is down. The model used is
  logged per call in `experiments/usage.csv`.

Decided by: Raman Talwar, 2026-10-14, on the comparison file; recorded with the proposals by
Claude (Opus 5.5).

## Confirmation of the proposals (added 2026-10-14, evening)

Raman Talwar confirmed in `#request` (request 4, "ok") on 2026-10-14 the items marked
"proposed" above: D5 (per-brick descriptors, bins and bench fitnesses; the composition
descriptors over 150 cells), D6 (static platform box, default top height 0.75 m) and D8
(GPU night window 20:00 to 07:00). They stand until the `prereg-v1` freeze (Task 23), where
Francis signs the pre-registration.

Addendum 2026-10-16 (Raman, `#request` thread of request 1, 14:08): the trial platform stands at an
average table-top height, which confirms the 0.75 m static box of D6 for the simulation scene;
fixed per task family at G1. The arm question (Kinova Gen3 or UR5e only) stays open; without an
answer by G1 the UR5e is the only arm in the protocol.

Addendum 2026-10-17 (Francis, `#request` 12:35): the UR5e is the only arm in the simulation
protocol and the trials; a Kinova Gen3 comes later for separate real-world tests. Request 1 closed.
