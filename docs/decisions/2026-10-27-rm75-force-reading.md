# 2026-10-27: question 23 answered, the RM75 reads force on its own end-effector F/T sensor

Answered by Raman Talwar in `#request` (thread ts 1793089943.750339, reply ts 1793092195.308409,
2026-10-27): "the realman we have in the lab has an internal FT sensor in the EEF wrist". That settles
the variant question of `docs/decisions/2026-10-27-registrar-pass-2.md` (Q23): the lab's RM75 is
the force-sensing variant, and option (a) of the registrar's text applies as recommended.
Recorded by the Fable orchestrator at 2026-10-27 10:10; no Qwen.

## Decision

- The 20 N surface force limit (item 12), the per-trial safety stop and the 5 N wipe admittance
  of the Realman hand's trials are read on the RM75's own wrist F/T sensor, through its SDK, as
  the UR5e's trials are read on the UR5e wrist F/T. No external force plate, no joint-current
  estimate.
- Before the trials, the reading is checked on the wiping coupon test at 3, 5 and 8 N with the
  same 20 % acceptance as the UR5e (`hardware/calibration/coupon-plates/README.md`, test
  `wipe`), once on each arm. The check goes into the calibration report (Task 18) and the
  fixtures README.
- The registrar carries the answer into `experiments/prereg/prereg-v1-draft.md` section 16 item
  23 (marked decided here) and section 8 (real block) at the next pass; the sensor model and
  its resolution go into `hardware/` when Remko or Raman names them (open item, hardware brief).

## Still open

- Question 22 (force band) and question 30 (b2 reads the built section): silence rule
  2026-10-30.
- The RM75 sensor's model, range and resolution are not on record; the hardware brief gets a
  line for them.
- `scripts/trials/primitives.py wipe --force`, named by the coupon-plates README, does not exist
  yet (Task 26).

## Files

- `experiments/prereg/prereg-v1-draft.md` section 16 item 23 (edited at this tick)
- `docs/decisions/2026-10-27-registrar-pass-2.md` (the question as posted)
- `docs/research/2026-10-03-prior-art-scout.md` section C (the 6F variant's 200 N / 7 Nm sensor)
