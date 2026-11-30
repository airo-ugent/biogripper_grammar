# Assembly guide: first finger, design cfd08e0de7ef (bench version, no palm)

Written by the orchestrator on 2026-10-16 for Raman, from `build/first-finger-v2/cfd08e0de7ef/`
(`compile.json`, `channels.json`, `assembly-guide.md` from the Qwen job, checked against the
templates in `biogripper/compiler/cad/`). Prints: `hardware/prints/2026-10-15-a.yaml` (PLA root
and spool) and `2026-10-16-a.yaml` (TPU chain, tip, return strip), both confirmed by Raman.
The design has a three-finger palm that is not printed, so this guide mounts one finger on a
bench plate for the curl test. Every step that does not fit the real parts is a finding: note it
and the template gets fixed (cad-engineer, decision entry).

## Parts and material

| Item | Qty | Note |
|---|---|---|
| f0_root (PLA, 4.6 g) | 1 | two 6 mm counterbores in the distal face for low-head M3 screws that run through the root |
| f0_seg00 to f0_seg10 (TPU 95A) | 11 | widths 20, 18.5, 17, 15.5, 14, 12.5, 11.2, 10, 9, 8, 7 mm; pitches 13.6 to 5 mm; large to small |
| f0_tip (TPU 95A, pad_plain) | 1 | one 2 mm pin hole, blind 1.5 mm tendon hole |
| f0_return (TPU 95A, 3.5 mm thick) | 1 | return strip, 6 mm wide, 1.8 mm holes 3 mm from each end |
| f0_spool0 (PLA, r 10 mm) | 1 | 4.5 mm centre hole, four 2.4 mm holes on the 8 mm horn circle, 1.2 mm tendon hole |
| XL330-M288-T | 1 | with its horn and four M2 horn screws, cable, U2D2 or OpenRB and 5 V |
| 2 mm pins | 18 | steel (dowel or cut rod); they protrude past the side faces to carry the loops, lengths from the kit rule (`docs/decisions/2026-10-16-chain-joint-links.md`): root 27; seg00 24, 24; seg01 24, 22.5; seg02 22.5, 21; seg03 21, 19.5; seg04 19.5, 18; seg05 21; seg06 21; seg07 18; seg08 18; seg09 16; seg10 16; tip 14 mm (one pin per hole, the first number is the proximal hole) |
| nylon monofilament 0.7 mm | 40 cm | fishing line; the channel is 1.5 mm |
| M3 heat-set inserts | 2 | into the bench plate (in the design they sit in the palm, not in the root) |
| M3 x 20 low-head screws (DIN 7984) | 2 | through the root into the plate inserts |
| bench plate | 1 | any PLA block, plywood or aluminium plate with two inserts 10 mm apart and a 3 mm tendon hole under the root; the XL330 bolted next to it |
| tools | | soldering iron with insert tip, side cutters and pliers for the tree supports, 2.0 mm drill bit (to ream TPU pin holes), callipers, cyanoacrylate glue, lighter |

## Steps

1. Clean the parts. Cut the tree supports off the vertebrae, the tip and the return strip with
   side cutters, then pliers. Check the flexion faces (the side with the tendon channel) are
   smooth; strings of TPU come off with a lighter flash.
2. Measure before assembling (callipers, into `hardware/prints/2026-10-16-a.yaml` inspection):
   one pin hole of seg00 (nominal 2.0 mm; TPU holes print small, 1.8 is typical), the width of
   seg00 (20.0), the channel mouth (1.5), the spool centre hole (4.5) and one root counterbore
   (6.0). If a pin hole is under 1.9 mm, ream it with the 2.0 mm drill by hand.
3. Order the chain on the bench: root, seg00 (widest) to seg10 (narrowest), tip. The flexion
   face of every segment carries the tendon channel 1.95 mm under the surface; all flexion
   faces go on the same side (the palm side of the finger). The boss of each segment sits in
   the recess of the next; the pin holes are on the opposite (dorsal) side, one at each end.
4. Pins and loops (corrected 2026-10-16 15:05 after the assembled render): the joints are not
   pinned hinges. Each part has its own pin holes about 2.2 mm from its own end face, 18 holes
   in all (root 1, seg00 to seg04 two each, seg05 to seg10 one each, tip 1), so one pin cannot
   join two neighbours. This is the Nijs P5 construction (thesis p. 62): a pin in every hole,
   and small TPU loops linking the pins of neighbouring vertebrae across each joint, like the
   brittle star's ligaments; the tendon and the return strip hold the chain in compression.
   The templates have the holes but no loops yet (cad-engineer, decision entry pending). Bench
   version: press a 2 mm pin into every hole (lengths in the parts table; they stick out on both sides), then link each
   pair of neighbouring pins with a small elastic loop on each side of the finger: 3 mm
   orthodontic elastics, or a loop of the 0.7 mm nylon tied snug. Caution (cad-engineer,
   2026-10-16 15:40): the pins sit 9 to 15 mm below the joint's bending axis, so neighbouring
   pins move apart as the joint bends (5 mm straight, up to 18 mm at full closure on the first
   joint); a taut loop acts as a stiff extensor and fights the tendon. Use soft elastics with
   slack, or no loops at all and let the tendon plus the glued strip hold the chain; note which
   you did. Decided by Francis 2026-10-17: no elastics (too small to handle) and no loops for
   this bench build. The chain is held by the tendon under pretension and the return strip
   glued at both ends, as the brittle star's ligaments hold its ossicles; pins are optional
   (they only matter once loops exist). The printed loop sheet (`f0_loops`, 24 loops in 7
   sizes) waits for the coupon and Seppe Nijs's answer. Every joint must swing freely through
   about 20 degrees; if it binds, the lock clearance (0.3 mm) is the finding.
5. Set the tip on seg10, channel side aligned (no pin in the bench build; if pins are used, the tip pin is 14 mm).
6. Fit the return strip along the back (dorsal side, the side with the pin holes). Its end
   holes do not meet the pins on this design (they sit about 4 mm outside the vertebra, and
   the strip is as long as the chain, so it ends at the tip joint): lay it along the back,
   fix the root end with a drop of cyanoacrylate or a small screw into the root, the distal
   end to seg10 or the tip with cyanoacrylate. Template finding, logged for the cad-engineer.
7. Thread the tendon. Push the 0.7 mm nylon through the root's tendon hole and the channels of
   seg00 to seg10 to the tip. The tip has a blind hole, so the anchor is at the tip: pull
   about 2 cm through the last segment, melt a small ball on the nylon end with the lighter,
   pull it back so the ball seats in the tip's channel mouth, and fix it with a drop of
   cyanoacrylate (findings: if the ball will not hold, a through-hole and a knot pocket in the
   tip template is the fix).
8. Mount the root on the bench plate: two M3 inserts in the plate 10 mm apart, the root over
   them, the two low-head M3 screws from the counterbores in the root's distal face through
   the root into the inserts. The tendon passes down through the 3 mm hole in the plate.
9. Spool on the servo: four M2 screws through the spool's holes into the XL330 horn (the 4.5 mm
   centre hole clears the horn screw head). Mount the XL330 under the plate (plate on two legs
   or a block), spool axis horizontal and across the finger's plane of flexion, placed so the
   tendon leaves the spool rim straight up through the plate hole under the root's tendon
   hole, which lies 1.95 mm under the flexion face (render: `scratchpad/render/
   assembled_cfd08e0de7ef_side.png`, `scripts/assembled_render.py`). On top of the plate the
   tendon would need a pulley. Pass the tendon through the spool's 1.2 mm hole, knot it, and wind two turns in
   the direction that pulls the tendon toward the spool when the servo turns positive.
10. Pretension: with the servo at its rest position, take the slack out until the finger is
    straight and the return strip is just taut (the design assumes about 15 N return
    pretension at full curl; at rest just taut is right).
11. Curl test: XL330 in position mode at 5 V, move the spool in 10 % steps of 13.0 degrees
    (148 ticks each; full travel 130 degrees = 22.7 mm of tendon on the 10 mm spool), hold each
    step a second, film from the side with a ruler in frame. Reference to read the video
    against: `experiments/calibration/first-finger-sim-curl.md` (sim-engineer, 2026-10-19),
    which gives two predictions. If the glued strip behaves as a tension member (the kit's
    anchoring), only the root joint bends, 21 to 30 degrees, and the servo stalls at step 4 or 5
    (52 N tendon). If the strip bends rather than stretches, the finger curls along its length
    to about 210 degrees at step 10 with 37 N of tendon, over the servo's comfortable limit, so
    a stall near the end is expected. Which of the two you see is the finding. Do not hold a
    stalled servo for more than a few seconds. (The 190 degrees of the earlier scratchpad video
    is a different configuration, finger hanging in current mode; do not use it.)
12. Report in `#request`: the measurements, every finding from steps 4, 6, 7 and 11, and the
    video. I put the video next to the simulated curl in `#show-and-tell` and log the findings.

## Open points the assembly will answer

- Whether the TPU pin holes print to size on the H2D with the Nijs settings (first TPU print).
- Joint links and the return strip's end holes: found on the assembled render 2026-10-16, fixed in the kit the same day (`link_loop` part, strip with yoke ends on the root and tip pins, `docs/decisions/2026-10-16-chain-joint-links.md`); the printed parts of plate 2 did not change, so the new strip and the loop sheet fit this chain once printed. Open: whether taut loops over dorsal pins are the P5 way or stiffen the joints (question posted in `#request`).
- Whether a melted-ball anchor holds in the tip's blind channel, or the tip needs a knot pocket.
- The real stall point of the XL330 against the readiness estimate.
