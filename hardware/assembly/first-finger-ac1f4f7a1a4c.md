# Assembly guide: first finger v3, designs 13b4990c960c and aa1cd0703174 (bench version, AX-12A without horn)

Written by the orchestrator on 2026-11-04 for Raman, from the compiled build
(`build/first-finger-v3/ac1f4f7a1a4c/`, git-ignored; the design is
`tests/cad/data/first_finger_v3_ac1f4f7a1a4c.json`), the generated guide steps
(`biogripper/critics/readiness.guide_template`) and the decision
`docs/decisions/2026-11-03-vertebra-chain-integrity.md`. It replaces the v2 guide
(`first-finger-cfd08e0de7ef.md`), whose chain came apart on assembly on 2026-10-30. Not printed
yet: the prints wait for approval in `#request` and the printer. Every step that does not fit the
real parts is a finding: note it, and the template gets fixed with a decision entry.

Update 2026-11-09 (cad-engineer, `docs/decisions/2026-11-09-spool-shaft-mount-ax12a.md`): the
lab's AX-12A has no horn, so the spool now sits on the bare splined shaft with one centre screw,
as Raman's orange pulley does. The design is 13b4990c960c (ac1f4f7a1a4c with `mount: shaft` on
the spool; `tests/cad/data/first_finger_v3_13b4990c960c.json`, build
`build/first-finger-v3/13b4990c960c/`). The root, the chain and the return strip are the same
parts (byte-identical STLs): the TPU plate printed on the P1S from ac1f4f7a1a4c on 2026-11-09 is
used as is. Only the spool changed. The file name keeps the old id.

Update 2026-11-11 (cad-engineer, `docs/decisions/2026-11-11-tip-through-channel.md`), after the
bench build of 2026-11-10 (`experiments/calibration/first-finger-v3-bench-curl-2026-11-10/README.md`)
and its fit (`docs/decisions/2026-11-11-first-finger-bench-curl-fit.md`): the next build is design
**aa1cd0703174** (13b4990c960c with `tendon_exit: through` on the tip;
`tests/cad/data/first_finger_v3_aa1cd0703174.json`, build `build/first-finger-v3/aa1cd0703174/`).
Its tip's channel runs through to the distal face and ends in a bead seat; root, return strip and
spool are the parent's parts (byte-identical STLs), only `f0_chain00` differs. Every part printed so
far has the blind tip channel (the chain plate of 2026-11-09, printed from ac1f4f7a1a4c, is the
13b4990c960c chain): step 6 keeps the drill-through for it. The tendon
line is now the braid in use; spool, pretension and curl-test steps follow the fit's
recommendations.

## What is different from v2

- The eleven vertebrae and the tip are one printed TPU part, `f0_chain00`, joined at each joint by
  two thin side bridges at the bending axis. Nothing to glue, band, nail or loop.
- The spool sits on the AX-12A's bare output shaft, held by one centre screw (no horn), not on
  the XL330's horn.
- 4 printed parts and 2 pins instead of 16 parts and 18 pins.

## Parts and material

| Item | Qty | Note |
|---|---|---|
| f0_chain00 (TPU 95A, 15.0 g) | 1 | eleven vertebrae and the tip as one part, printed on its side with tree supports (about 1.4 g) |
| f0_root (PLA, 4.4 g) | 1 | two M3 insert bores in the proximal face, 10 mm apart; one 2 mm pin hole for the strip anchor |
| f0_return (TPU 95A, 3.0 g) | 1 | return strip with a yoke end at each end (cheeks with 2 mm holes) |
| f0_spool0 (PLA, 3.2 g) | 1 | drum radius 11.5 mm, 27 mm flanges, 14.9 mm high; servo side: a 9.3 mm hub ring with the 6.22 mm shaft bore, 4.08 mm deep; a 1.71 mm floor with a keyhole (2.55 mm hole and a 1.75 mm slot); far side: a 5.6 mm recess for the screw head down to the floor. Printed far face down |
| AX-12A | 1 | no horn (the bare splined shaft), with its cable and a controller (U2D2 or similar) at 12 V |
| centre screw | 1 | spool to the shaft: the screw that holds the orange pulley today (same 1.71 mm floor, same 2.55 mm hole); size not recorded |
| 2 mm steel pins | 2 | cut to 22.0 mm (root anchor) and 11.0 mm (tip anchor) |
| tendon line: Cormoran Corastrong braid 0.14 mm | 40 cm | the line in use on the bench (7.4 kg, about 72 N breaking load, 2.8 times the 26 N servo cap). A thin braid cutting into the 1.5 mm TPU channel at the joint edges was one candidate for the series compliance in the fit (`docs/decisions/2026-11-11-first-finger-bench-curl-fit.md`), a guess from the fit and not observed: Raman reported on 2026-11-14 that the tendon did not cut the TPU; 0.7 mm nylon monofilament, or a liner in the channel, is the recommended alternative for the next build |
| M3 heat-set inserts | 2 | into the root's proximal bores |
| M3 screws | 2 | root to the bench plate |
| bench plate | 1 | Raman's white root block or any plate, with a hole under the root's tendon exit |
| tools | | soldering iron with insert tip, side cutters and pliers for the supports, callipers, 2.0 mm drill bit (to ream TPU pin holes), 1.5 mm drill bit (only for a 13b4990c960c chain, step 6), lighter |

## Steps

1. *Inserts.* Press the two M3 heat-set inserts into the root's proximal bores.
2. *Clean and check the chain.* Cut the tree supports off `f0_chain00` with side cutters, then
   pliers. Flex every joint by hand: each should open and close on its two side bridges, with no
   strand of filament across the 0.5 mm gap between neighbouring segments. A joint that will not
   bend, or a bridge that cracks, is a finding.
3. *Measure* (callipers, into the print log's `inspection`): the chain's width at seg00 (nominal
   20.0 mm), one bridge's thickness, the tendon channel mouth (1.5 mm), on an aa1cd0703174 chain
   the bead seat in the tip's distal face (3.0 mm wide, 2.5 mm deep), the root pin hole (2.0 mm),
   and the spool's shaft bore (6.22 mm, 4.08 mm deep) and head recess (5.6 mm). If a TPU pin hole
   is under 1.9 mm, ream it by hand with the 2.0 mm drill.
4. *Cut the pins:* 22.0 mm for the root, 11.0 mm for the tip.
5. *Return strip.* Lay `f0_return` along the back of the finger (the dorsal side, opposite the
   tendon channel), contact face on the dorsal faces, its yoke ends straddling the root and the tip.
   Push the 22 mm pin through cheek, root and cheek, then the 11 mm pin through the tip the same way.
6. *Tendon.* Which tip you have decides the first half of this step.
   - *13b4990c960c chain* (every chain printed so far, the P1S print of 2026-11-09): the tip's
     channel is blind; it stops about 9 mm into the tip, with about 9 mm of TPU beyond it. Drill
     it through the tip's distal end with a 1.5 mm bit (1.2 to 1.6 mm), slowly and along the
     channel; it runs near the flexion face and does not cross the strip pin hole.
   - *aa1cd0703174 chain* (the next build): the channel already runs through the tip and ends in a
     3.0 mm seat, 2.5 mm deep, in the distal face. Nothing to drill.

   Then, either way: thread the line in at the tip end through every segment and out at the root.
   Melt a bead of 2 to 3 mm on the tip end with the lighter, then pull from the root so the bead
   seats on the tip: on the distal face (old tip) or down in the seat, flush or below the surface
   (new tip). The bead is the anchor; it held through the three curl runs of 2026-11-10. If it
   slips into the channel, make it larger or add a drop of cyanoacrylate, and note it.
7. *Root on the plate.* Bolt `f0_root` to the plate with the two M3 screws into its inserts. The
   tendon leaves the root's proximal face 1.95 mm below the flexion face, on the finger's mid-plane.
8. *Spool and servo.* Pass the tendon through the spool's tendon hole into the head recess and
   tie it there with a clinch knot (6 to 7 turns) or a palomar knot, above where the screw head
   will sit (the hole is 3 mm above the floor). Trim the line to the knot; no spare line on the
   drum (on 2026-11-10 a whole bobbin of braid in many layers sat on it). Push
   the spool's hub ring side onto the AX-12A's bare shaft until the shaft is in the 6.22 mm bore,
   drop the centre screw into the 5.6 mm recess and tighten it through the keyhole into the shaft,
   as on the orange pulley. The spool should turn with the shaft without play and without rubbing
   on the case; if the shaft does not go into the bore, that is a finding (the bore is the orange
   pulley's printed size). Stand the
   servo with its output axis across the finger (parallel to the pins), placed so the tendon runs off
   the drum straight into the root's exit: drum axis 11.85 mm off the exit line, and at least
   30 mm behind the root face so the tendon does not rub on the exit edge. Wind 2 to 3 turns side
   by side, one layer, no turn over another, in the direction that pulls the tendon in when the
   servo turns positive.
9. *Pretension at P0.* Set the servo to its start position P0 (99 on the 2026-11-10 bench), then
   take out the slack until the finger is straight, the strip just taut and the line taut from the
   spool to the root exit. Note P0. A slack line at P0 shows up as a dead band in the curl
   (2.2 to 8.6 mm of take-up in the 2026-11-10 runs, growing from run to run).
10. *Curl test.* Set the AX-12A's torque limit to 205 of 1023 (about 26 N of tendon pull). Move the
    spool in ten equal steps of about 33 position units from P0, holding each for a second, and
    film from the side with the spool angle visible. Log the servo's Present Load at the end of
    each hold (one row per step: goal, present position, load), beside the positions; before the
    run, hang a known weight on the line once and note the load reading it gives. Three runs.
    Compare with the first bench result (2026-11-10, same protocol, braid, many drum layers):
    chord angle to the tip pin at step 10 of 13.9, 10.3 and 9.6 deg in runs 1 to 3, almost no curl
    in the first 2 to 5 steps, load 0 except -64 at steps 8 to 10 of run 1. The fit needs a dead
    band (slack) per run plus a series compliance in the tendon path; the curve alone does not
    separate that compliance from the joints' stiffness, which is what the load log is for
    (`docs/decisions/2026-11-11-first-finger-bench-curl-fit.md`; the old simulated 110 deg at
    step 5 and 215 deg at step 10 are off by 83 deg RMSE). Do not hold a stalled servo for more
    than a few seconds.
11. *Report* in `#request` or the finger thread in `#general`: the measurements, every finding,
    and the video.

## Open points the assembly will answer

- Whether the side bridges survive support removal and repeated bending (no bridge coupon yet).
- Whether the chain slides sideways on the root; if so, a locating tongue on `finger_root` is next.
- Whether the strip behaves as a spring or a tight band (the two simulated cases): on the
  2026-11-10 bench neither; the strip bowed at step 10 and the curl followed the tendon path's
  slack and compliance (fit decision above). A static pull test off the servo is the next check.
- Whether the knot fits on the screw head in the recess (3 mm of room above the floor, for a
  head up to 2.5 mm high).
- Whether a sustained stall trips the AX-12A's overload shutdown.

## Measured 2026-11-09

The horn checks of 2026-11-03 (bolt circle, centre screw head) no longer apply: the lab's AX-12A
has no horn (Raman, `#general` thread 1794223785.014919). Raman measured the orange pulley that
fits the bare shaft, with callipers, 17:32 to 17:44; the spool copies its interface
(`hardware/servo-mounts.yaml` `mounts.ax12a.shaft_mount`):

| Feature | Orange pulley | f0_spool0 |
|---|---|---|
| shaft bore, servo face | 6.22 mm, 4.08 mm deep | same |
| hub ring round the bore | 9.28 mm outer, height not measured | 9.28 mm, 3.39 mm high |
| floor | about 1.7 mm (15.94 - 10.15 - 4.08) | 1.71 mm |
| keyhole through the floor | 2.55 mm hole and a 1.75 mm slot to the bore circle, one side, about 4.4 mm long | same |
| screw-head recess, far face | 5.6 mm, 10.15 mm deep (down to the floor) | 5.6 mm, 9.10 mm deep (down to the floor) |
| height | 15.94 mm | 14.89 mm |

Still to record when the spool is fitted: the centre screw's thread, length and head height.
