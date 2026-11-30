# biogripper_grammar

A bio-inspired grammar of 3D-printed building blocks for robot gripper fingers, complete
grippers and compliant wrists. A team of local Qwen workers scouts the literature into a
catalogue of biological mechanisms; an Opus curator promotes them into abstract parametric
bricks, each explored with a per-brick MAP-Elites archive; a Qwen designer swarm under an
Opus lead fills a MAP-Elites archive of gripper and wrist-gripper morphologies; a compiler
turns each design into CAD, a print plan and a MuJoCo scene with a UR5e on a static base;
critics score printability, print readiness and task performance on cleaning tasks in
difficult-to-reach spots; the shortlist is printed on a Bambu Lab H2D and tested on the lab's
cobots against commercial grippers under one scripted policy. A Fable orchestrator runs the
project and talks to the team on Slack. IDLab-AIRO, Ghent University.

Status: planned 2026-10-03 with Francis wyffels, revised 2026-10-05 after the team brainstorm
(cleaning tasks, two-level library with scouting, Qwen team under an Opus lead, MuJoCo with a
Genesis spike, print readiness, wrist in the search), revised 2026-10-14 after the ops spec
and the project brief (Fable orchestrator on Slack, quality-diversity at brick and composition
level, UR5e on a static base in simulation, Dynamixel bricks, bambu and qwen-task tooling).
Execution starts mid-October 2026 on
the Mammoet workstation. Target: IROS 2027, deadline 2027-03-01.

- Research Plan (living, current state): `docs/research-plan.md`; task tracker: `docs/tasks.xlsx`
- Spec: `docs/specs/2026-10-03-biogripper-grammar-design.md`; ops spec:
  `docs/specs/2026-10-14-ops-spec.md`; brief: `docs/specs/2026-10-14-project-brief.md`
- Plan: `docs/plans/2026-10-03-biogripper-grammar-plan.md` (five gates)
- Overview tables: `docs/plans/README.md` (tasks, gates, who executes) and `agents/README.md` (team by tier)
- Research briefs: `docs/research/`
- Rules for the agent team: `CLAUDE.md`
- Decisions: `docs/decisions/`

Open items before G0 (spec section 14): confirm the 2026-10-05 proposals (task set, primitives,
weights, readiness rules, wrist, optional arm); the
fixtures and consumables; the DG-2F fingertip drawing; the servo inventory; Mammoet's vLLM
serving flags for the Qwen models (flash-next or 27B, whichever runs); Remko's brief; the platform's availability and height; whether
a Kinova Gen3 is on hand.

Private repository; see `CLAUDE.md`.
