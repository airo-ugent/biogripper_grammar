# Calibration coupons, tranche 1 (plan Task 18): approved, PLA on the H2D, TPU 95A on the P1S

Approved by Raman in `#request` on 2026-11-17 at 12:06 (thread ts 1794913538.542929): "approved,
P1S, drop". Print class `calibration`. Decision: `docs/decisions/2026-11-17-tranche-1-tpu-on-p1s.md`.

- The 2 PLA plates print on the H2D as sliced on 2026-11-10 (left nozzle, external spool), through
  the `bambu` workflow with its snapshots. Their texts below are the ones that were approved.
- The 7 TPU 95A plates print on the P1S, hand-started by Raman from the USB stick, with no camera
  workflow. They were re-sliced for the P1S on 2026-11-17 (`scripts/coupons_p1s.py`, mapping
  `hardware/print-profiles/materials-p1s.yaml`); the H2D TPU files of 2026-11-10 are superseded.
- `mi_plain_reference` (the pick control of the retired pad_miura) is dropped. No other coupon,
  part or design id changed.

This file was written by hand on 2026-11-17. `uv run biogripper coupons requests` would overwrite it
with H2D texts; regenerate with `--dest` pointed elsewhere. Tranches 2 and 3:
`approval-requests-later.md`, not to be posted yet.

Tranche 1: 9 plates, 26:41 of printer time, 293 g. PLA, 2 plates on the H2D: 4:47, 124.0 g. TPU 95A,
7 plates on the P1S: 21:54, 168.7 g, 96 parts. It completes 27 coupons and unlocks 10 params.yaml
values (unchanged by the drop: mi_plain_reference fitted nothing). The DfM critic flags one
thin-feature test part: pad_bristle_e1 tip, thickness 0.79 mm under 0.8 mm for TPU 95A. It prints as
it is, because finding out whether it prints is its job.

## H2D: PLA plates (unchanged)

Print the PLA plates first if the H2D is back; they carry the fixtures. The TPU plates do not wait
for them.

### t1: plate-pla.gcode.3mf (PLA)

```
Request: print approval, calibration (tranche 1)
Printer: h2d, nozzle left, material PLA (external spool on the left nozzle)
File: build/coupons/t1/plate-pla.gcode.3mf, coupon ids fixtures, wipe_pinch (design_id ee87183ac012), clearance_pla, fin_ray_e1 (design_id 51ada136930e), flexure_e1 (design_id cb359d621bed), flexure_e2 (design_id 8482d4a9c1eb), flexure_e3 (design_id f746a6dbc8b6), vertebra_e1 (design_id 8c31ddee4a51), vertebra_e2 (design_id 60937a38bfc7), vertebra_e3 (design_id a0bf514134fb), vertebra_fw_check (design_id cd2ef2895177), vertebra_hrl_fit (design_id 2312796767c0), ll_carrier (design_id cfd08e0de7ef), parts 22: fixtures: fix_ridge_plate, fix_root_clamp_1, fix_mass_hanger, fix_tip_holder_1, fix_tip_holder_2, fix_scale_link_pin_1, fix_scale_link_pin_2, fix_scale_link_m3; wipe_pinch: mount, f0_root, f1_root; clearance_pla: bar; fin_ray_e1: f0_root; flexure_e1: f0_root; flexure_e2: f0_root; flexure_e3: f0_root; vertebra_e1: f0_root; vertebra_e2: f0_root; vertebra_e3: f0_root; vertebra_fw_check: f0_root; vertebra_hrl_fit: f0_root; ll_carrier: f0_root
Print class: calibration
Estimate: 4:04, 111.9 g, supports yes (support 0.6 g, estimated)
Plate-clear snapshot: attached
Reply "approved" (Raman, Francis or Elias) or say what to change.
```

### t1: plate-pla-infill93.gcode.3mf (PLA)

```
Request: print approval, calibration (tranche 1)
Printer: h2d, nozzle left, material PLA (external spool on the left nozzle)
File: build/coupons/t1/plate-pla-infill93.gcode.3mf, coupon ids vertebra_e2 (design_id 60937a38bfc7), parts 6: vertebra_e2: f0_seg00, f0_seg01, f0_seg02, f0_seg03, f0_seg04, f0_seg05
Print class: calibration
Estimate: 0:44, 12.1 g, supports yes (support 0.0 g, estimated)
Plate-clear snapshot: attached
Reply "approved" (Raman, Francis or Elias) or say what to change.
```

## P1S: TPU 95A plates (approved 2026-11-17)

Files: `build/coupons/tranche-1-p1s/t1-p1s-<nn>-<plate>.gcode.3mf` in the main checkout (git-ignored;
sha256 and contents in `tranche-1-p1s.yaml` here, top views in `renders/`). Profiles: `Bambu Lab
P1S 0.4 nozzle`, `0.20mm Standard @BBL X1C` with the project's TPU 95A overrides (0.15 mm layers,
0.2 mm first layer, 3 walls, 240 C, 3.2 mm3/s, tree supports on the plate only), `Generic TPU`,
textured PEI plate, external spool. The infill plates carry the coupon's own infill. Every plate's
extrusion is inside the 256 x 256 mm bed by 15.7 mm or more and clear of the front-left exclusion
zone (X 0 to 18, Y 0 to 28 mm); the slicer reported no warning on any plate.

Each start note is for the orchestrator's message with the file on the stick; no approval is asked
again. After each plate: a removal notice and a success-confirmation request in `#request` (top
level, Raman tagged), then the print-log entry with Raman's inspection.

### t1-p1s-01-tpu95a.gcode.3mf (TPU 95A)

```
Start note: calibration tranche 1, plate 1 of 7 on the P1S (approved 2026-11-17, hand start, no camera)
Printer: p1s, material TPU 95A (external spool), textured PEI plate
File: t1-p1s-01-tpu95a.gcode.3mf (sha256 d421af86baba...), coupon ids vertebra_e3 (design_id a0bf514134fb), vertebra_hrl_fit (design_id 2312796767c0), vertebra_fw_check (design_id cd2ef2895177), vertebra_e2 (design_id 60937a38bfc7), vertebra_e1 (design_id 8c31ddee4a51), fin_ray_e1 (design_id 51ada136930e), wipe_pinch (design_id ee87183ac012), ll_carrier (design_id cfd08e0de7ef), ll_c64, ratchet_default, clearance_tpu95a, ll_c47_cl05, ll_c47_t08, ll_c47_cl0, ll_c41, pad_bristle_e1, pad_scales_e3, tr_plain_reference, pc_plain_reference, csc_ref_pad_plain, parts 33: vertebra_e3: f0_loops, f0_return; vertebra_hrl_fit: f0_loops, f0_return; vertebra_fw_check: f0_loops, f0_return; vertebra_e2: f0_loops, f0_return; vertebra_e1: f0_loops, f0_return; fin_ray_e1: f0_seg00, f0_seg01, f0_seg02, f0_seg03, f0_seg04, f0_seg05, f0_tip; wipe_pinch: f0_loops, f1_loops; ll_carrier: strip; ll_c64: loops; ratchet_default: strip; clearance_tpu95a: bar; ll_c47_cl05: loops; ll_c47_t08: loops; ll_c47_cl0: loops; ll_c41: loops; pad_bristle_e1: tip; pad_scales_e3: tip; tr_plain_reference: tip; pc_plain_reference: tip; csc_ref_pad_plain: tip_1, tip_2
Print class: calibration
Estimate: 9:24, 67.1 g, supports yes; layers 0.15 mm; footprint 224.4 x 204.6 mm, 31.9 mm high; bed margins left 15.7, right 15.9, front 29.3, back 22.1 mm
Check at the start: first layer of the small parts, the link loops ll_* (0.8 to 1.2 mm high, back left and right edge) and the vertebra and wipe_pinch loop pieces (front left and centre)
```

### t1-p1s-02-tpu95a-2.gcode.3mf (TPU 95A)

```
Start note: calibration tranche 1, plate 2 of 7 on the P1S (approved 2026-11-17, hand start, no camera)
Printer: p1s, material TPU 95A (external spool), textured PEI plate
File: t1-p1s-02-tpu95a-2.gcode.3mf (sha256 0634f01bd640...), coupon ids strip_tensile, wipe_pinch (design_id ee87183ac012), vertebra_e2 (design_id 60937a38bfc7), vertebra_fw_check (design_id cd2ef2895177), flexure_e2 (design_id 8482d4a9c1eb), flexure_e3 (design_id f746a6dbc8b6), ll_carrier (design_id cfd08e0de7ef), ratchet_default, vertebra_hrl_fit (design_id 2312796767c0), flexure_e1 (design_id cb359d621bed), vertebra_e1 (design_id 8c31ddee4a51), vertebra_e3 (design_id a0bf514134fb), parts 36: strip_tensile: s1, s2, s3; wipe_pinch: f0_tip, f1_tip, f0_seg00, f1_seg00; vertebra_e2: f0_tip; vertebra_fw_check: f0_tip; flexure_e2: f0_seg00, f0_seg01, f0_seg02, f0_seg03, f0_seg04, f0_seg05, f0_tip; flexure_e3: f0_seg00, f0_seg01, f0_seg02, f0_seg03, f0_seg04, f0_seg05, f0_tip; ll_carrier: f0_seg04, f0_seg05; ratchet_default: pawl; vertebra_hrl_fit: f0_tip; flexure_e1: f0_seg00, f0_seg01, f0_seg02, f0_seg03, f0_seg04, f0_seg05, f0_tip; vertebra_e1: f0_tip; vertebra_e3: f0_tip
Print class: calibration
Estimate: 6:23, 53.4 g, supports yes; layers 0.15 mm; footprint 213.0 x 100.2 mm, 30.1 mm high; bed margins left 21.5, right 21.5, front 75.9, back 79.9 mm
```

### t1-p1s-03-tpu95a-infill5.gcode.3mf (TPU 95A, 5 % infill)

```
Start note: calibration tranche 1, plate 3 of 7 on the P1S (approved 2026-11-17, hand start, no camera)
Printer: p1s, material TPU 95A (external spool), textured PEI plate
File: t1-p1s-03-tpu95a-infill5.gcode.3mf (sha256 223173fe083d...), coupon ids vertebra_fw_check (design_id cd2ef2895177), parts 6: vertebra_fw_check: f0_seg00, f0_seg01, f0_seg02, f0_seg03, f0_seg04, f0_seg05
Print class: calibration
Estimate: 2:04, 16.4 g, supports yes; layers 0.15 mm; footprint 165.6 x 16.6 mm, 14.2 mm high; bed margins 45.2 mm or more
```

### t1-p1s-04-tpu95a-infill10.gcode.3mf (TPU 95A, 10 % infill)

```
Start note: calibration tranche 1, plate 4 of 7 on the P1S (approved 2026-11-17, hand start, no camera)
Printer: p1s, material TPU 95A (external spool), textured PEI plate
File: t1-p1s-04-tpu95a-infill10.gcode.3mf (sha256 b3e239e46f21...), coupon ids vertebra_hrl_fit (design_id 2312796767c0), parts 6: vertebra_hrl_fit: f0_seg00, f0_seg01, f0_seg02, f0_seg03, f0_seg04, f0_seg05
Print class: calibration
Estimate: 0:49, 5.6 g, supports yes; layers 0.15 mm; footprint 204.6 x 5.6 mm, 6.2 mm high; bed margins 25.7 mm or more
```

### t1-p1s-05-tpu95a-infill12.gcode.3mf (TPU 95A, 12 % infill)

```
Start note: calibration tranche 1, plate 5 of 7 on the P1S (approved 2026-11-17, hand start, no camera)
Printer: p1s, material TPU 95A (external spool), textured PEI plate
File: t1-p1s-05-tpu95a-infill12.gcode.3mf (sha256 f96b0f07b60a...), coupon ids vertebra_e3 (design_id a0bf514134fb), parts 6: vertebra_e3: f0_seg00, f0_seg01, f0_seg02, f0_seg03, f0_seg04, f0_seg05
Print class: calibration
Estimate: 0:46, 5.4 g, supports yes; layers 0.15 mm; footprint 189.0 x 6.0 mm, 6.0 mm high; bed margins 33.5 mm or more
```

### t1-p1s-06-tpu95a-infill15.gcode.3mf (TPU 95A, 15 % infill)

```
Start note: calibration tranche 1, plate 6 of 7 on the P1S (approved 2026-11-17, hand start, no camera)
Printer: p1s, material TPU 95A (external spool), textured PEI plate
File: t1-p1s-06-tpu95a-infill15.gcode.3mf (sha256 aad8e6856c47...), coupon ids pad_plain_e1, pad_plain_e2, pad_plain_e3, parts 3: pad_plain_e1: tip; pad_plain_e2: tip; pad_plain_e3: tip
Print class: calibration
Estimate: 0:55, 6.8 g, supports yes; layers 0.15 mm; footprint 75.2 x 9.6 mm, 15.9 mm high; bed margins 90.4 mm or more
```

### t1-p1s-07-tpu95a-infill45.gcode.3mf (TPU 95A, 45 % infill)

```
Start note: calibration tranche 1, plate 7 of 7 on the P1S (approved 2026-11-17, hand start, no camera)
Printer: p1s, material TPU 95A (external spool), textured PEI plate
File: t1-p1s-07-tpu95a-infill45.gcode.3mf (sha256 70958004d5c6...), coupon ids vertebra_e1 (design_id 8c31ddee4a51), parts 6: vertebra_e1: f0_seg00, f0_seg01, f0_seg02, f0_seg03, f0_seg04, f0_seg05
Print class: calibration
Estimate: 1:29, 14.0 g, supports yes; layers 0.15 mm; footprint 176.4 x 19.6 mm, 6.0 mm high; bed margins 39.8 mm or more
```

### Later tranches (do not post yet)

- Tranche 2 (drafts in `approval-requests-later.md`, not asked): the other PLA and TPU 95A coupons (other tips and segment families, the wrists): 8 plates, 67:26, 667 g (re-sliced 2026-11-17 with the pre-bent-lip archive elites and csl_tpu_prebent, docs/decisions/2026-11-17-coupon-tranches-2-3-reslice-prebend.md; 67:04, 662 g on 2026-11-16; 66:52, 663 g on 2026-11-14; 86:27, 801 g before the 2026-11-14 re-plan).
- Tranche 3 (drafts, not asked): every PETG part, after PETG replaces TPU 95A on the right nozzle: 4 plates, 24:29, 550 g (same re-slice; 24:06, 546 g on 2026-11-16; 24:20, 550 g on 2026-11-14; 6 plates, 30:03, 722 g before).
- Held: the Dynamixel housings, after the servo drawings and the inventory: 4 plates, 18:37, 450 g.
