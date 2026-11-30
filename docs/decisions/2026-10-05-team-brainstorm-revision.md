# Decisions of the team brainstorm, recorded 2026-10-05

Francis reported the team brainstorm's conclusions to Clairo on 2026-10-05 and asked for a
thorough revision of the spec and the plan before execution starts on Mammoet. Entries marked
"team" are the brainstorm's conclusions. Entries marked "proposed" are Clairo's concrete
readings of them; they stand unless Francis changes them, and the ones that touch the
protocol freeze at the latest in `prereg-v1` (G1). The spec and the plan are revised in
place; this file lists what changed and why.

## Task domain: cleaning behaviours replace wetlab handling (team)
- Decision: the task domain moves from wetlab labware handling to cleaning behaviours:
  cleaning of materials, of instruments and of environments. Compliance and shape diversity
  are what the grammar must buy. The policy stays simple: scripted primitives with force
  regulation over a light perception front end, the way SPILL's pouring and the group's
  folding work run, never a learned grasp policy.
- Why: compliant, shape-diverse fingers and wrists matter most where the robot conforms to a
  surface or holds a cleaning medium under contact disturbance. One fixed policy keeps the
  comparison between grippers clean.
- Consequences: spec sections 1, 2, 3, 6 and 9 rewritten. The object set becomes a task set
  of twelve (task, target) pairs in three families: surfaces (environments), instruments and
  media (materials). Labware stays as the instrument family. H1 to H3 are restated on the
  task set. The trial block stays 6 grippers x 12 pairs x 10 trials.
- Proposed: the twelve pairs, the force-regulated raster wipe, the brush station and the
  media pick as written in spec section 6; fixture poses pre-measured, no perception inside
  the trial block; a SPILL-style keypoint front end only in the demo video. The Trixxo
  cleaning-robot lead (Clairo `knowledge/people/trixxo.md`, bathrooms and kitchens) makes
  household surfaces the natural environment family.

## Two-level library: bio-blocks and abstract bricks (team)
- Decision: the library is built brick by brick, lego-wise. Level 1 is a catalogue of
  bio-blocks: concrete biological mechanisms with evidence, one card each. Level 2 is the
  set of abstract parametric bricks in the grammar, each citing the bio-blocks it
  generalises. The level-2 bricks are the assets the search composes into fingers, complete
  grippers and wrists.
- Starting blocks: the brittle-star blocks (vertebra, intervertebral lock, hub) come with the
  Nijs CAD handover that Francis adds later; every further block is found by the scouting team.
- Consequences: `grammar/blocks/` holds the level-1 cards and their index; every brick YAML
  gains `sources:` (card ids); a brick-curator agent (Opus) decides promotions; the
  cad-engineer implements promoted bricks; the library freezes at G1 for cycle 1.

## Brick scouting by a Qwen agent team (team)
- Decision: the in-depth online and academic search for further building blocks is done by
  an agentic team of local Qwen workers once the repo runs on Mammoet, not by humans and
  not by Opus.
- Why: the search is wide and cheap per query; Qwen's use is near unlimited; Opus judgment
  is kept for the promotion decisions.
- Consequences: plan Task 16 (`biogripper scout`). The Opus curator writes the scouting
  brief; Qwen workers query OpenAlex, Semantic Scholar, Crossref, arXiv and open-access
  full texts through tool calls and return strict-JSON cards; a deterministic reference
  check drops every card whose references do not resolve; a ranking script and the curator
  pick promotions. Batch 1 is G0 evidence; batch 2 closes before the G1 library freeze.
  Clairo's web check of 2026-10-05 found no published pipeline that mines literature for
  bio-inspired design primitives, so the scouting step is a claimable part of the paper.

## Search: a Qwen designer team steered by an Opus lead (team)
- Decision: the agent arm is a team. One Opus design-lead per round steers a swarm of Qwen
  designer workers that propose many candidates; evolutionary search stays the second arm,
  blind sampling the third.
- Why: near-unlimited Qwen use lets the proposing side be wide; the scarce resources are
  Opus judgment and simulation time.
- Consequences: the single Opus grammar-designer becomes `design-lead`; a Qwen job
  `designer-worker` proposes; a funnel (validate, dedupe, novelty, quick DfM) runs before
  the lead selects the K candidates that get simulated. The simulation budget per arm stays
  100 so RQ2 keeps equal budgets; proposals that never reach simulation are free in every
  arm. Proposed: an optional fourth arm (workers only, deterministic pick of the K) runs if
  the three arms finish by 2026-12-12.

## Simulation: MuJoCo stays, Genesis gets a bounded spike (team asked; rule proposed)
- Decision: explore Genesis, as a lab member suggested.
- Facts (Clairo web check, 2026-10-05): Genesis 1.4.3 (30 September 2026, Apache 2.0) has
  no tendon support (issue 374 open since 2024-12-28; MJCF tendons are approximated by joint
  actuators, issue 3177, August 2026); it has PBD cloth, MPM and FEM with documented
  rigid-PBD coupling and batched GPU environments. MuJoCo 3.15.0 (5 October 2026) has
  spatial tendons with wrapping as a core feature; flex changed in most 2026 releases
  (IPC contact in 3.14, Neo-Hookean 3D flex in 3.15), so its version is pinned for the
  cycle.
- Proposed rule: MuJoCo is the inner loop. A three-day spike (plan Task 5) runs Genesis on
  three scenes (torque-emulated tendon chain, pad wiping a plane under force regulation,
  finger holding a PBD cloth sheet) and measures throughput. Genesis replaces or complements
  MuJoCo only if it passes all three and is at least three times faster per candidate on
  Mammoet. The simulation back end sits behind one interface (`biogripper/sim/backend.py`)
  so the choice costs one module. Decision logged at G0.

## Printability: the humans only receive what can be built (team)
- Decision: printability is evaluated so that the humans only get designs that can really
  be evaluated in the real world.
- Consequences (proposed): a brick status `printed_ok` (coupon printed and measured on the
  H2S) is required for every brick in the search library from the G1 freeze; a
  print-readiness check (`biogripper readiness`, plan Task 22) with hard rules on slicing,
  support volume, tendon-route continuity, fit classes, part and insert counts, print-time
  budget and servo torque margin runs on every simulated candidate and gates the shortlist;
  one finger of each of the top five designs is printed and assembled before the panel trio
  sees the shortlist (the "finger proof"); the shortlist lists the readiness evidence per
  design.

## Wrist: in scope, with a G1 exit (proposed)
- The brainstorm names "grippers/wrist" as the design targets. The wrist chain brick moves
  from a stretch goal that enters the search only if G1 passes on time to a brick in the
  search by default; the G1 decision becomes an exit: drop it if the calibration shows a
  two-segment wrist cannot carry the gripper and a 5 N wiping force. Why: a compliant wrist
  is what conforms a tool to a curved surface in the surface family. To confirm with Francis.

## Model allocation: Fable plans, Opus judges, Qwen works (team)
- Decision: three tiers. Fable (most capable, most limited): the main session with Francis:
  spec and plan revisions, gate reviews, reading what the agents bring back, the arbitration
  of promotions and shortlists. Opus (smarter, limited): every role that needs judgment
  inside a loop and runs a bounded number of times: design-lead, brick-curator,
  cad-engineer, sim-engineer, experiment-registrar, reviewer, writer, and the implementation
  of the package itself. Qwen3.8-27B (local, near-unlimited): every high-volume or
  mechanical role: scouting workers, designer workers, reference resolution, DfM phrasing,
  tables, sheets, guides, catalogue tables, glue scripts, log parsing. Never Haiku.
- Rules: Qwen proposes, Opus selects, simulation scores, Francis approves prints. A Qwen job
  that fails its schema twice escalates that call to Opus. A round in which fewer than half
  of the worker candidates validate escalates the next round's proposing to Opus and is
  logged. Every dispatch and job logs its tokens by model into `experiments/usage.csv`.
- Serving facts (Clairo lab-infrastructure page; web check 2026-10-05): Qwen3.8-27B is the
  model named in the group's ICRA 2027 submission (dense 27B, 262,144-token context); vLLM
  serving of the Qwen 3.x line needs the reasoning parser and the tool-call parser flags
  (`--reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`,
  verified on the Qwen3.6-27B card) for the OpenAI tools API; single-stream decode of about
  155 tokens per second was reported on two RTX PRO 6000 at tensor parallel 2; aggregate
  throughput under batching is measured in plan Task 4.

## Calendar: dates unchanged, more content per gate
- G0 to G4 dates stand. G0 adds the simulation decision and scouting batch 1; G1 adds the
  task fixtures, the library freeze and the readiness tool; G2 adds the finger proofs. The
  added work in Phases 1 and 2 is absorbed by running scouting on Qwen in parallel and, if
  the calendar slips, by cutting in this order: the optional fourth arm, scouting batch 2,
  the wrist. Logged in spec section 12.

Decided by: Francis wyffels with the AIRO team (brainstorm before 2026-10-05); recorded, with
the proposals, by Clairo (Fable 5.1), 2026-10-05.
