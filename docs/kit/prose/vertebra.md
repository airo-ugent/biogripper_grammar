# `vertebra` prose

Hand-written prose for `docs/kit/catalogue/vertebra.md`. `scripts/make_catalogue.py` inserts
each section under the matching place on the generated page. Seeded on 2026-10-22 from facts in
the repository, each with its file; the writer pass at G1 edits it. Sections allowed: Purpose,
Biological source notes, Assembly notes, Known failure modes, Worked example notes.

## Purpose

One rigid-in-bending segment of a tendon-driven finger, printed as a separate part per
vertebra, with 2 mm pin holes (`pin2` ports) whose pins link to the neighbours through loops
(see the assembly notes). Neighbours abut on their end
faces below the joint axis, the apex of a V notch on the flexion side, and the notch closes at
`wedge_deg` of flexion, which caps the curl of each joint. A chain of them tapering toward the tip
curls the finger around an object
(`docs/decisions/2026-10-14-vertebra-template.md`, changes 1 and 2).

## Biological source notes

The brick follows the Nijs P1 to P5 lineage of brittle-star fingers (card
`blk_brittle_star_ossicle`, `assets/nijs/README.md`). The P5 finger has a proximal section
printed as one TPU solid with dorsal living hinges and separate pinned distal vertebrae 6 to 11.
The template builds every vertebra as a separate pinned segment, as the P5 distal vertebrae are
made; a monolithic living-hinge section would be a different brick. The joint types trace the
lineage: `round` and `half_round_lock` (thesis p. 61, fig. 46C), `rectangular` (p. 52),
`full_width` (P4, p. 55). The `pitch_mm` maximum is 20 mm so that the grammar can express the
measured P5 hinge pitches of 20.0, 19.3, 17.7 and 16.0 mm
(`docs/decisions/2026-10-14-vertebra-template.md`, changes 1, 5 and 7).

## Assembly notes

- Each vertebra carries its own 2 mm pin holes 2.2 mm from its own end faces, so one pin cannot
  join two neighbours. The P5 construction (thesis p. 62) puts a pin in every hole and links the
  pins of neighbouring vertebrae with TPU loops (kit part `link_loop`); the tendon and the return
  strip hold the chain in compression (`docs/decisions/2026-10-16-chain-joint-links.md`).
- Bench build without loops: Francis decided on 2026-10-17 that the first finger is built with no
  elastics and no loops. The tendon under pretension and the return strip glued at both ends hold
  the chain; pins are optional until loops exist
  (`hardware/assembly/first-finger-cfd08e0de7ef.md`, step 4).
- All flexion faces (the side with the tendon channel) go on the same side, and the boss of each
  segment sits in the recess of the next (`hardware/assembly/first-finger-cfd08e0de7ef.md`,
  step 3).
- TPU pin holes print small: 1.8 mm is typical for the nominal 2.0 mm. Ream a hole under 1.9 mm
  with a 2.0 mm drill by hand (`hardware/assembly/first-finger-cfd08e0de7ef.md`, step 2;
  `docs/decisions/2026-10-16-chain-joint-links.md`, "What stays open").

## Known failure modes

- No flexion moment arm. A parameter set can build with the tendon channel at or below the joint
  axis: a short pitch with a wide wedge, or a low height with a thick wall and a wide channel.
  `VertebraCAD.check` rejects it. In the template sweep, 30 of 76 parameter sets lacked the
  moment arm (`docs/decisions/2026-10-14-vertebra-template.md`, known limits). It is the most
  frequent bench rejection in the archive (table above).
- Hub collision. In simulation the first finger's tip hits the hub above 50 % of the XL330 pull
  (`docs/research-plan.md`, the current-mode case of
  `experiments/calibration/first-finger-sim-curl.md`). On the bench the root must sit at the
  plate edge with its flexion side facing over the edge, or the tip lands on the plate at about
  step 7 of 10 (`experiments/calibration/first-finger-sim-curl.md`, "Mounting").
- Taut loops fight the tendon. The pins sit 9 to 15 mm below the joint axis on seg00 to seg04,
  so neighbouring pins move apart as a joint flexes, by 12.7 mm at full closure on joint 1. A
  taut loop acts as a stiff extensor and will likely stall the proximal curl
  (`docs/decisions/2026-10-16-chain-joint-links.md`, "What stays open").
- Lock and relief clearance. Every joint must swing freely through about 20 degrees; if one
  binds, the lock clearance is the finding (`hardware/assembly/first-finger-cfd08e0de7ef.md`,
  step 4). The template gives the recess +0.2 mm over the boss and 0.4 mm of relief outside the
  contact band (`docs/decisions/2026-10-14-vertebra-template.md`, changes 5 and 6). The fit
  classes are Task 18 work.
- A glued return strip may act as a tension member. In that model only the root joint bends and
  the servo stalls at 40 to 50 % of the travel
  (`experiments/calibration/first-finger-sim-curl.md`, model (b)).

## Worked example notes

The first finger, design `cfd08e0de7ef`, has eleven vertebrae, widths 20 to 7 mm and pitches
13.6 to 5 mm, printed in TPU 95A and confirmed by Raman (`hardware/prints/2026-10-16-a.yaml`;
parts table in `hardware/assembly/first-finger-cfd08e0de7ef.md`). The bench curl is read against
the simulated reference at equal spool angle in position mode
(`experiments/calibration/first-finger-sim-curl.md`). With the strip as a bending spring the
reference gives 96 degrees at 50 % and 211 degrees at 100 % of the travel. With the strip as a
tension member it gives about 30 degrees at the root joint only. The bench result is not on
record in the repository yet.
