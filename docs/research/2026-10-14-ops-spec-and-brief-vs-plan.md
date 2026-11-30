# Operational spec and project brief against the repo plan

Date: 2026-10-14. Compares two documents received on 2026-10-14 (the "BioBricks agent:
operational specification", here "ops spec", and the project-goal brief, here "brief") with
what the repo holds: `docs/specs/2026-10-03-biogripper-grammar-design.md` (spec),
`docs/plans/2026-10-03-biogripper-grammar-plan.md` with `docs/plans/README.md` (plan),
`agents/README.md`, `CLAUDE.md` and the decision log. Nothing here changes the spec; items that
need a decision are collected in the last section for Francis.

Settled on 2026-10-14 by Raman Talwar: see
`docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md`. The tables below describe the repo
as it stood before that revision.

Legend for the status column: **match** (same intent), **partial** (overlaps, details differ),
**gap** (in the new document, absent from the repo), **conflict** (the two cannot both hold),
**repo only** (in the repo, absent from the new document).

## 1. Operational spec against the repo

### 1.1 Agents and model tiers

| Topic | Ops spec | Repo | Status |
|---|---|---|---|
| Top agent | Fable "orchestrator" is the main research agent and runs the project | Fable plans with Francis in the main session and "never runs inside a loop" (spec section 8, `CLAUDE.md`) | conflict |
| Delegation chain | Fable spawns Opus bots; Opus bots spawn Qwen bots | Fable dispatches Opus agents; Qwen jobs are started by skills and CLI commands (`biogripper scout run`, `swarm propose`), not by Opus agents directly | partial |
| Qwen access | `qwen-task` tool and `qwen` skill (Qwen 3.8 Flash Next, local) | `biogripper/agents/qwen.py` client for Qwen3.8-27B on vLLM; the `qwen` skill exists in the session but is not part of the plan | partial (two Qwen paths, possibly two models) |
| Web search | Delegated by Fable to Opus, which manages Qwen searchers | Scouting: Opus brick-curator writes the brief, Qwen scout workers search OpenAlex, S2, Crossref, arXiv, a script verifies, curator promotes (plan Task 16) | match |
| Investigator agent | Answers humans about project state in the `investigate` channel | Not in the plan | gap |
| Reporter agent | Writes a daily report at 18:00 via cron, posts to `reports` | Not in the plan; the closest is `experiments/usage.csv` and gate reviews | gap |
| Named Opus roles | Not specified | Seven Opus agents (design-lead, brick-curator, cad-engineer, sim-engineer, experiment-registrar, reviewer, writer) and the Clairo panel | repo only |
| Escalation rules | Not specified | Qwen schema failure twice goes to Opus; fewer than half valid proposals moves the next round to Opus | repo only |
| Token logging | Not specified | Every dispatch and job logs to `experiments/usage.csv` | repo only |

### 1.2 Communication

| Topic | Ops spec | Repo | Status |
|---|---|---|---|
| Channel | Slack, five channels: general, request, investigate, reports, show-and-tell | No Slack anywhere; humans are reached through the main session and files (`experiments/shortlist-approved.md`, `docs/decisions/`) | gap |
| Requests to humans | All decisions and permissions through `request` | Approvals are files Francis writes (shortlist approval, gate decisions via `/gate-review`) | partial |
| Posting results | Orchestrator posts images, videos, plots to `show-and-tell` | "Nothing leaves the machine except pushes to the git remote and the trial videos, photos and raw logs copied to the AIRO OneDrive" (`CLAUDE.md`, spec section 11) | conflict |

### 1.3 Documentation and task management

| Topic | Ops spec | Repo | Status |
|---|---|---|---|
| Living plan | A "Research Plan" markdown kept current by the orchestrator | Spec (binding, revised in place) plus the 30-task plan and the decision log | partial (exists, but in two files and with a "binding" status, not a living document) |
| Task tracking | An Excel file, layout chosen by the orchestrator | Checkbox steps in the plan markdown and the table in `docs/plans/README.md` | gap |
| Location | `~/documentation` (currently empty) | `docs/` inside the repo, versioned in git | conflict on location |

### 1.4 GPU use

| Topic | Ops spec | Repo | Status |
|---|---|---|---|
| Owner of the GPUs | Almost exclusively Qwen | Qwen3.8-27B served at tensor parallel 2 over both RTX 6000 cards (spec section 2, plan Task 4) | match |
| Killing Qwen | Only a human may stop Qwen, on request in `request` with a VRAM estimate | No rule | gap |
| Scheduling | Large GPU jobs at night | No rule; the Genesis spike (plan Task 5, `gs.gpu` backend) and any batched simulation are scheduled by task, not by time of day | gap |
| Effect on agents | Stopping Qwen stops Qwen agents | Not considered; scouting batches and design rounds assume Qwen is up | gap |

### 1.5 Printing

| Topic | Ops spec | Repo | Status |
|---|---|---|---|
| Tooling | Existing skill and tools in `~/tools/{bambu,bambu-agent,bambustudio}` | Own wrapper `biogripper print` on `bambulabs_api` plus Bambu Studio CLI (plan Task 13) | partial (duplicate tooling) |
| Printers | "Bambu Lab printers" (plural); the `bambu` skill lists H2D, X1, P1, A1 | One Bambu H2S on the lab LAN | partial (check which printers exist) |
| Camera monitoring | Use the printer camera to watch prints and detect failures | Not in the plan | gap |
| Human confirmation | Every printed part confirmed successful by a human via Slack `request` | Trial prints need `experiments/shortlist-approved.md`, `readiness: pass` and a finger proof; calibration and finger-proof prints pass `--calibration` and have no per-part confirmation step | partial |
| Removal notice | Notify humans on Slack when a print is ready to remove | Not in the plan | gap |

## 2. Project brief against the repo

### 2.1 Goal and scope

| Topic | Brief | Repo | Status |
|---|---|---|---|
| Goal | Modular bio-inspired blocks for grippers and wrist-grippers, cleaning in difficult-to-reach spots | Composable brick grammar for fingers, grippers and a compliant wrist, cleaning tasks in three families: surfaces, instruments, media (spec section 6.1) | partial: "difficult-to-reach" is covered only by the inside corner (S4) and the concave bowl (S2); no confined or occluded spaces |
| Primary output | A diverse library of composable blocks; "do not focus on a single optimal solution" | Paper first (agentic design loop, IROS 2027), library and kit second (spec section 1) | conflict in priority |
| Paper, baselines, pre-registration | Not mentioned | IROS 2027, three commercial baselines, 720 trials, `prereg-v1`, five gates | repo only |
| Assets path | `~/projects/biogripper-grammer/assets` | `~/projects/biogripper_grammar/assets` (Nijs P1 to P5, task procurement) | typo in the brief; same folder |

### 2.2 Pipeline stages

| Brief stage | Repo counterpart | Status |
|---|---|---|
| 1. Broad literature search (robotics, biology, soft robotics, origami, prosthetics, compliant mechanisms) | Qwen scouting into level-1 bio-block cards, two batches, verified references (plan Task 16); mechanism classes steered by the curator's brief toward cleaning (scraping, bristles, conforming skins, stiffness switching) | match; origami and prosthetics are not named seed classes |
| 2. Abstraction and modelling (what to keep, simplify, actuate, interface, print) | Level-2 parametric bricks with sources, ports and interfaces (`pin2`, `m3insert`, `iso50`, ...), build123d templates, print profiles (spec 4, 5) | match |
| 3. Simulate and optimise individual blocks, with quality-diversity (MAP-Elites), own descriptors and fitness per block | Per-brick work is a calibration campaign of printed coupons fitted to MuJoCo parameters (spec 7, Task 18); no per-brick search or optimisation | gap |
| 4. 3D printing with orientation, material and settings choice, camera monitoring | Compiler picks orientation per part, material profiles, slicer metrics, DfM and readiness critics (Tasks 11 to 13, 22) | partial: camera monitoring missing (see 1.5) |
| 5. Physical inspection, dimensional accuracy, defects | Coupons measured on the UR and hanging scale; fit-class clearances measured; finger proof logs curl and mass | partial: no dimensional check of each printed part against CAD |
| 6. Composition search with quality-diversity | Agent arm (Opus lead, Qwen swarm), blind and evolutionary arms over the same grammar, one composite score with frozen weights; novelty filter and a diversity requirement in the directive; Pareto fronts reported | partial: diversity is a filter and a reporting device, not the objective; no archive or behaviour descriptors |
| 7. Simulate complete morphologies on the robot platform | MuJoCo with the mount following the raster under admittance; no arm model in the scene | partial (see 2.4) |
| Iterate: compare physical with sim, refine designs | One cycle: calibration before search, H3 correlation after trials; refinement is "cycle 2" | partial |

### 2.3 Quality-diversity in detail

The brief asks twice (stages 3 and 6) for quality-diversity search with chosen design
variables, descriptors, fitness and constraints. The repo has:
- design variables and constraints: yes (brick parameter ranges, validators, readiness rules);
- fitness: one composite score (success 0.50, quality 0.15, damage 0.15, cost 0.10, effort
  0.10), frozen at G1;
- behaviour descriptors and an elite archive: none;
- the only MAP-Elites reference is the AIRO track-record brief citing earlier brittle-star
  work (`docs/research/2026-10-03-airo-track-record-brief.md`, line 14).

Adding a MAP-Elites arm would be a fourth or fifth search arm under RQ2 and needs a
pre-registration choice before G1 (2026-11-30): descriptors (for example finger count,
compliance, wrist on or off, task family best served), archive size and the equal simulation
budget of 100 candidates.

### 2.4 Actuation and robot platform

| Topic | Brief | Repo | Status |
|---|---|---|---|
| Actuation | Tendons, integrated Dynamixel motors, or both | Tendon via Dynamixel spool is the default brick; passive bricks driven by the host jaw allowed; no brick with a servo inside the joint | partial: integrated (joint-embedded) Dynamixel bricks missing |
| Arm | UR5 or Kinova | UR (UR5e in calibration, `iso50` mount) and Realman RM75 for the hand baseline; no Kinova mount or model | partial |
| Platform | Beam or square platform moving vertically, arm on top | Fixed tables; no vertical platform in hardware, sim or trials | gap |
| Whole-system simulation | Gripper on the arm on the platform, representative tasks | Gripper scenes without the arm (floating mount); trials on the real arm | gap |
| Simulator | Free choice among Isaac Sim, MuJoCo, Genesis, by contact, tendons, compliance, speed, QD fit | MuJoCo 3.15.x pinned; three-day Genesis spike with a pass rule; Isaac judged suited to policy training in the prior-art scout and not evaluated | match in reasoning; Isaac not spiked |

## 3. Points that need a decision

1. **Who leads.** The ops spec makes Fable an autonomous orchestrator; the spec keeps Fable out
   of loops and makes Francis the approver at every gate. Pick one, or define which decisions
   the orchestrator may take alone.
2. **Slack and the confidentiality rule.** Posting images, videos and plots to Slack sends
   content off the machine, which `CLAUDE.md` forbids beyond git pushes and OneDrive. Needs an
   amendment that allows Slack.
3. **Library first or paper first.** The brief puts a diverse library ahead of a single best
   design; the spec puts the IROS paper first with a three-design shortlist.
4. **Quality-diversity.** Add per-brick QD (stage 3) and a MAP-Elites arm (stage 6), or record
   why the composite score with novelty filtering stands. Must be settled before `prereg-v1`.
5. **Platform and arm.** Add the vertical platform and Kinova to hardware, sim scenes and the
   mount family, or record that the cycle uses fixed UR and RM75 tables.
6. **"Difficult-to-reach" tasks.** Decide whether the twelve task-target pairs need confined
   or occluded targets (gaps, behind obstacles, inside narrow containers).
7. **Integrated Dynamixel bricks.** Add a joint-actuated brick family or keep tendon-only.
8. **GPU rules.** Write the night-only GPU rule and the human-only Qwen stop into `CLAUDE.md`
   and into Tasks 5, 14 and 20; check that the Genesis spike and batched simulation fit.
9. **Print workflow.** Use the existing `~/tools/bambu*` skill instead of, or under,
   `biogripper print`; add camera monitoring, a removal notice and a per-print human
   confirmation; confirm which printers are available (H2S only or more).
10. **Documentation home and task tracker.** `~/documentation` with an Excel tracker against
    `docs/` in git with markdown task tables; and which Qwen model and client the agents use
    (`qwen-task` against `biogripper/agents/qwen.py`).
11. **Investigator and reporter.** Add both to `agents/README.md` with what they may read and
    post.
