# 2026-10-20: Calibration coupons, measurement fixtures and the coupon fit skeleton (Task 18)

Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-20 01:00; open to
change by Francis, the sim-engineer (who owns the fits of `biogripper/sim/calibrate.py`) and
the brick-curator. Written by the cad-engineer, no Qwen code. No brick template, brick YAML or
parameter range changed; no brick was added or removed. Nothing was printed and no print job
was started: the plates wait for the approval requests in
`hardware/calibration/coupon-plates/approval-requests.md`.

## What was added

- `biogripper coupons build [--slice]` and `biogripper coupons list`
  (`biogripper/compiler/cad/coupons.py`, `coupons_cli.py`): expands
  `hardware/calibration/coupons.yaml` (version 0, unchanged) and the calibration elites of every
  `experiments/bricks/<family>/elites.yaml`, builds each coupon with the existing templates,
  adds the fixtures, writes one `compile.json` per plate group under `build/coupons/<group>/`,
  and with `--slice` runs the slicer wrapper and the DfM critic (no Qwen) per group. The
  committed manifest `hardware/calibration/coupon-plates/manifest.yaml` carries the coupon ids,
  tests, held-out flags, the params.yaml key each coupon fits and the values the current
  params.yaml predicts.
- Measurement fixtures (`biogripper/compiler/cad/fixtures.py`, PLA, not bricks: no YAML, no
  archive, never in a design): root clamp (two M3 inserts on the root pattern), tip holder
  (clevis with the tips' 2 mm pin), scale links, a mass hanger, a 100 mm wrist lever and a press
  plate on the hub pattern, rolling-contact levers and grips (one per band thickness, so the pin
  height matches), the strip tensile dog-bone, clearance bars, and a ridge plate (the tips
  bench's textured plane: 1 mm ridges on a 4 mm grid). `biogripper/cli.py` registers the
  `coupons` sub-app (one import, one line).
- `scripts/fit_coupons.py` and `hardware/calibration/measurements-template.yaml`.

## Choices

1. **Archive coupons are the bench builds.** A segment elite is `sim.bench.bench_design` (six
   segments, petg root, pad_plain tip, the vertebra's default return strip) compiled as finger 0
   without the spool: the measured part is the part the descriptor was computed on. Tips are the
   tip alone at the bench section (16 x 10 mm) in the tip holder; wrists are the wrist brick
   alone (hub diameter 74 mm).
2. **Held-out coupon per archive family:** the medoid of the three calibration elites in bin
   coordinates (Task 18 Step 1, "the middle one in descriptor space"); `tip_bistable` has two
   elites and none held out; `wrist` (tendon wrist) has one. The fixed entries keep their
   `held_out` from coupons.yaml.
3. **Extra pieces** the plan and spec section 7 list and coupons.yaml did not yet carry:
   flexure hinges at 0.4, 0.6 (held out) and 0.8 mm as six-segment TPU 95A cantilevers; a bead
   string of eight (one `jamming_string` segment at the defaults); a ratchet strip and pawl;
   the three vertebra elites again with an intervertebral lock after every joint (the lock
   replaces a `half_round_lock` band on those coupons); the strip tensile coupon (three
   6 x 3.5 mm dog-bones, 60 mm gauge, the sim-engineer's request in
   `experiments/calibration/first-finger-sim-curl.md`); the wiping coupon, which is the
   parallel-pinch control design ee87183ac012 (`experiments/sim/2026-10-16-wipe-slip/`) holding
   the microfibre cloth folded in eight (`tasks.PAD_FOLD`); clearance bars in PLA, PETG and TPU
   95A with pin holes 2.15 to 2.30 mm and insert bores 4.00 to 4.15 mm (fit classes 0.15 to
   0.30 mm). The spec's "cantilever beams at three infills" are covered by the vertebra elites
   (infill 23, 100 and 10 %).
4. **Link-loop coupon carrier:** f0_root, f0_seg04 and f0_seg05 of the first finger
   cfd08e0de7ef (compiled from `tests/fixtures/first_finger_cfd08e0de7ef.json`) and a 40 mm
   return strip with yoke_in 23.2 mm and rise 2.2 mm; two loops per coupon size.
5. **Press method by stiffness.** The UR5e wrist F/T resolves forces of a few newtons only, and
   the archives span tip stiffness from 3e-5 to 3 N/mm: of the 24 six-segment cantilevers
   (the three dxl_joint ones included), one expects
   more than 10 N at 20 mm of tip travel (vertebra_e2, 28.6 N), eight expect 0.05 to 10 N, and 15
   expect under 0.05 N (fin_ray_e2 0.6 mN, vertebra_e1 11 mN). `press_method`: `ur_press` at
   10 N or more; `thread_mass` from 0.05 to 10 N (coupon hanging tip down, a horizontal thread at
   the tip pin over a smooth 4 mm rod to the mass hanger, deflection from a photo); `tendon_curl`
   under 0.05 N, where the chain's own weight restores about as much as its joints, so the
   fitted measurement is the curl against tendon force on the hanging scale (newtons, angles),
   fitted in MuJoCo with gravity. This changes plan Task 18 Step 2 (UR press for every coupon);
   the sim-engineer's `simulate_press` and the fit of the soft families (most of flexure,
   fin_ray, jamming_string, log_spiral, rolling_contact and vertebra_e1) need the tendon-curl
   model. Choosing stiffer elites instead would leave the soft half of the archives unanchored.
6. **Plate row 255 mm instead of 300 mm.** A 298 x 284 mm PLA plate of 40 parts was refused by
   the slicer with code -50 while the same parts packed into 258 x 246 mm sliced; the coupon
   command packs to 255 mm (it wraps `slice_sh.layout_plates`; `slice_sh.py` is not changed).
   The 300 mm default of `biogripper slice` is likely to hit the same refusal on large design
   plates; flagged to its owner.
7. **Plate groups:** `main` and `hold`. The `dxl_joint` and `dxl_wrist` coupons are built and
   sliced but held: both bricks are `pending_drawing`, their servo pockets come from datasheet
   estimates (`hardware/servos.yaml`), and the inventory is open. Their plates are not in the
   approval requests.
8. **Fit skeleton.** `scripts/fit_coupons.py` scales each fitted params.yaml value by the
   geometric mean of measured / predicted over the coupons that are not held out and reports the
   held-out error (or, without a measured held-out coupon, the spread), writing `source:
   coupon-<date>` and `residual_pct` into the inline leaf with params.yaml's comments kept;
   `--dry-run` writes nothing. It does not replace the MJCF fits of Task 18 Step 5 (vertebra
   with a return strip, damping, servos, the waterbomb strains, the buckle ring's post-buckle
   ratio, the wiping contact).

## Open

- PETG plates need PETG on a nozzle: the AMS is off the printer (materials.yaml, 2026-10-15) and
  the right nozzle carries TPU 95A from an external spool. A spool swap or the AMS decides when
  they print (asked in the approval requests).
- `pad_microspine` coupons.yaml asked for a PETG holder; the shared PLA tip holder replaces it
  (same 16 x 10 mm section and pin), which keeps the holders on the PLA plate.
- The rolling-contact lever bears on the distal block's end face and measures flexion only; if
  the band ends foul the web, the web needs a relief (cad-engineer, after the first print).

## Addendum 2026-10-20: tranches

The orchestrator (after the merge, eb75ba2): 127 h of coupon printing cannot all go before G1, so
`biogripper coupons build` now packs four tranches of whole plates (`coupons.tranche_of`,
`build/coupons/<tranche>/`), and `biogripper coupons requests` writes tranche 1 alone into
`hardware/calibration/coupon-plates/approval-requests.md` and tranches 2 and 3 into
`approval-requests-later.md`. Choices:

- Tranche 1 (3 plates, 22:49, 297 g, PLA and TPU 95A only): vertebra, flexure, fin_ray and
  pad_plain elites, the link_loop coupons with their carrier, the strip tensile specimens, the
  wiping pinch, the PLA and TPU clearance bars, the three thin-feature test parts and their
  fixtures. Deferred to keep it under 24 h: fin_ray_e2 (42 g of TPU 95A, at about 8 g/h), the
  three fixed flexure hinges, the vertebra lock variants, and vertebra_e2 (PETG segments).
- Tranche 2: the other PLA and TPU coupons and the wrist and rolling-contact fixtures; tranche 3:
  every PETG part; held: the Dynamixel housings. A coupon with parts in two tranches is complete
  after the later one (`manifest.yaml` `spans`).
- The coupons' PETG finger roots and mounts print in PLA (`manifest.yaml`
  `material_overrides`): rigid anchors, a fixed body in the MJCF, no measured quantity depends on
  their material. Brick YAMLs and templates are unchanged.
- Consequence: tranche 1 checks `joint_stiffness_law.vertebra.factor` on its held-out coupon
  (vertebra_e3) but cannot refit it before vertebra_e2 prints in tranche 3.
