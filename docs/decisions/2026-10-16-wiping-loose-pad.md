# Wiping in simulation: the gripper picks up a loose pad and wipes with it (request 10)

Date: 2026-10-16. Decided by: Raman Talwar, `#request` thread of request 10 (14:15):
"C is what we ideally want, investigate why it is not working. what is the issue? this should
be the goal." The request had been asked of Francis, who can overrule in the same thread.
Recorded by the orchestrator.

## Decided

The pre-registration keeps the loose-pad rule (option (c) of request 10): on the surface pairs
the gripper first grasps a loose 20 x 20 x 5 mm wiping pad and then wipes with it. The pad is
not made part of the morphology (option (a)) and no pad-holder brick is added (option (b)).
The zero wipe score found in Task 20 (`docs/decisions/2026-10-14-task-20-protocol.md`: the P5
fixture squeezes the pad out downward, a flexure jaw ejects it sideways, a 40 mm pad changes
nothing) is a defect to diagnose and fix, in the simulation and in the policy, not a reason to
change the rule.

## Follow-up (dispatched 2026-10-16 14:20)

sim-engineer (Opus): diagnose why the pad leaves the grasp, each candidate cause in isolation
with numbers: the pad's contact model (friction, softness, geometry), the grasp policy (approach
height, closing force, where the fingertips meet the pad, the lift), the fingertip geometry;
then the fix, a run that holds the pad through the wipe, and a report in `docs/research/`.
The fix lands in the protocol before `prereg-v1`; the pre-registration text (Task 23) cites this
entry.

## Result (2026-10-16 15:13)

Diagnosed and fixed in the protocol (`docs/research/2026-10-16-wipe-slip-diagnosis.md`, merged
1aa2f6c): the pad's contacts were averaged with the gripper geoms' default contact model, so the
fingertips sank 2 to 4 mm into the 2 g pad and the squeeze ejected it along the tool axis. Fix
behind parameters for `prereg-v1`: `tasks.PAD_CONTACT_PRIORITY = 1`, `tasks.PAD_START = "tray"`
(the gripper picks the loose pad up, option (c)), `protocol.K_YIELD`. A parallel-pinch control
design keeps the pad through the wipe in 15 of 20 trials (0 of 20 before); the fixture
a460bbd39fbb still loses it in the carry or to the raster drag, now as a property of that design.
Open: sponge and cloth media get the same contact treatment; no wipe render yet; the
experiment-registrar carries the parameters into the pre-registration draft.

## Addendum 2026-10-17 (Francis, `#request` 12:35)

The pad stands for the spec's 20 x 20 cm microfibre cloth folded in four (about 100 x 100 x
3 mm), not the 20 x 20 x 5 mm block of the Task 5 spike (Raman's question in `#show-and-tell`,
2026-10-17 12:08). The sim-engineer makes the size a protocol parameter at that scale and
re-runs the surface pairs (`docs/research/2026-10-17-pad-size.md`).

## Open 2026-10-17 13:57 (Raman, `#show-and-tell`)

The pad is a compliant block (3D flex, 5 x 5 x 3 nodes), not a cloth: it does not drape or
wrinkle. Proposal posted: block in the design rounds (8 s per trial), MuJoCo's 2D cloth sheet
(144 s per trial, `docs/research/2026-10-17-pad-size.md`) for the shortlist evaluation, videos
and paper, with a rank-agreement check on the surface pairs as part of the G1 wiping coupon;
pad videos captioned "compliant block, not a cloth" meanwhile. Also open: the fold (four does
not fit any gripper; eight passes S1 and S2 for the control), asked of Francis.

## Addendum 2026-10-17 14:38 (Francis, `#request` 14:34)

Fold in eight (`tasks.PAD_FOLD = "eight"`, 50 x 100 x 5.6 mm) is the protocol default: folded in
four no gripper in hand can pick the pad up (`docs/research/2026-10-17-pad-size.md`), folded in
eight the control pinch passes S1 and S2 with the block. Francis: cloth dynamics are to be taken
into account; a deformable cloth pressed by a gripper can usually be picked up. So the draping
sheet (`PAD_MODEL = "sheet"`, `docs/research/2026-10-17-cloth-sheet.md`) is the model to converge
on; the block stands in only where runtime forces it, and prereg-v1 says so. G1 list: mesh
convergence for the sheet, bending stiffness from the wiping coupon, a press-then-pick grasp rule.

## Result 2026-10-20 03:24: the draping sheet does not converge with the mesh

`docs/research/2026-10-20-sheet-convergence.md` (375 trials): no pair of successive vertex
spacings (12.5 to 6.25 mm folded in eight, 10 to 5 mm folded in four) agrees per pose on pass or
fail and coverage within 0.1 (0 to 4 of 10 poses); halving the timestep flips as many; a repeat
run is identical, so it is discretisation sensitivity, not randomness. The pick itself is stable
folded in eight; the flips happen in the raster, on whether the cloth or the jaw tips meet the
tile. Two protocol rules carried their own grid dependence (the held-vertex rule, the 0.05 N
per-contact coverage threshold); a weight-share held rule and a pressure threshold are now
options. Bending stiffness (no sourced value; swept 1e-4 to 1e-2 N m) removes the rope-like
collapse at 1e-4 but halves the lifts; CG diverges; press-then-pick gains nothing. Proposal for
the registrar and Francis (prereg question 7): sheet at 10 mm with Newton at 1 ms, the
weight-share held rule and the pressure threshold, no bending until the wiping coupon measures
the cloth's bending length; the sheet separates designs only beyond about 0.1 of coverage, at
9 min for a shortlist of 6 and 2.5 h per 100 candidates on 12 processes (block: 3.4 min, 1 h).
Defaults unchanged.
