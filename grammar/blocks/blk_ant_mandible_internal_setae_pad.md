---
id: blk_ant_mandible_internal_setae_pad
name: Ant mandible internal setae pad
organism: Formicidae (ants), hairs (setae) on the internal grasping face of the mandibles
structure: Ant mandibles are paired cuticular jaws whose inner gripping face bears
  rows of slender, flexible pointed hairs standing out of a tougher wall, so the contact
  surface is a hair field rather than a plain wall. The robotic copy in the source
  is a pair of long, slim parallel-plate fingers carrying interchangeable soft pads
  whose contact face is either hairless or covered with one of several hair patterns.
function: 'Ants use the mandibles as a general-purpose two-finger gripper for carrying
  many different objects, and the source''s question is whether the internal hairs
  earn their keep on a robot jaw: simply adding hairs raised grasp success by at least
  29% and more than doubled the number of objects still securely gripped during manipulation,
  over 2400 video-documented trials aimed at bin picking. For the ant the same hairs
  presumably widen the range of cargo a fixed jaw pair can hold.'
mechanism: 'Slender angled cantilevers on a compliant backing act as a directional
  friction element: under load they bend, so the pad''s true contact area rises and
  the hair tips reach into surface asperities, pores and loose texture instead of
  skidding over them. Withdrawal drives the hairs against their rake, they deflect
  and jam against the local geometry and arrest slip, while loading in the easy direction
  lets the array conform first — a progressive, roughness-scaled grip rather than
  a fixed one. Because the hairs stand off a soft pad, the same pad also conforms
  to irregular object shapes across a wide size range, which is what converts a marginal
  grasp into a retained one.'
bio_scale_mm:
- 0.3
- 5.0
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hair_length_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: Proposed span, not from the source. Ant setae are far below FDM resolution,
    so the printed hair is a scaled-up stand-in whose length sets how deep it reaches
    into a surface.
- name: hair_pitch_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: Proposed. Source varied the hair pattern (spacing/arrangement) but reports
    no pitch; at 0.4 mm nozzle a pitch below ~1 mm stops resolving as separate hairs.
- name: hair_diameter_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: Proposed. Thin hairs conform and penetrate, thick hairs survive abrasion;
    lower bound is one extrusion line in TPU.
- name: hair_rake_deg
  min: 20
  max: 70
  unit: deg
  note: Proposed tilt of the hair axis from the pad face; this is what makes the friction
    directional. Source does not state a rake angle.
- name: pad_thickness_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: Proposed compliant backing under the hair field. Source says the pads are
    soft but names no durometer or thickness.
- name: pad_length_mm
  min: 12.0
  max: 35.0
  unit: mm
  note: Footprint of one interchangeable pad face. Source describes long slim fingers
    but gives no dimensions.
- name: pad_swap_feature
  min: null
  max: null
  unit: none
  note: The source's pads are interchangeable (hairy vs hairless vs pattern variants),
    so the template needs a repeatable seat - post-and-socket or two screw bosses
    - rather than a bonded pad.
references:
- doi: 10.3390/robotics14080105
  arxiv: null
  title: AntGrip—Boosting Parallel Plate Gripper Performance Inspired by the Internal
    Hairs of Ant Mandibles
  year: 2025
  resolved: true
tags:
- grasp
- conform
- lock
- capture
confidence: 0.62
status: verified
restricted: false
notes: 'OVERLAP: restates pad_bristle (insect grooming setae and combs) at the tissue
  level - same insect setae, different body part (mandibular grasping face, not a
  grooming comb) and a different measured outcome. It is the first source in this
  set that reports a grasp-performance delta for hairs on a soft parallel-jaw pad,
  which is what pad_bristle lacks; secondary overlap with pad_microspine (raked elements
  that arrest slip) and with pad_tread / pad_plain (friction face on a soft pad).
  MEASUREMENTS from the source, as reported: grasp success increased by at least 29%
  by adding hairs; number of objects still securely gripped during manipulation more
  than doubled; 2400 video-documented experiments; comparison was hairless vs hairy
  pads in different hair patterns. No forces (N), no slip or peel loads, no energies,
  no dimensions, no durometer and no material or printer are given in the abstract.
  EVIDENCE LISTS ARE EMPTY ON PURPOSE: the abstract names no fabrication process,
  so per the brief nothing may go in fdm_evidence, and nothing is even stated as printed,
  so other_print_evidence is empty too. The hardware plainly exists (built slim fingers,
  swappable soft pads) - an open-access MDPI paper almost certainly states the process
  in section ''Design/Fabrication'', and a full-text pass should fill both lists before
  this becomes a brick; I could not fetch it (no text_file on any c026 hit). SCALES
  ARE MY ESTIMATE, NOT THE SOURCE''S: bio_scale_mm 0.3-5 mm is the usual worker-to-major
  ant mandible length as a functional unit, since the abstract reports no sizes; print_scale_mm
  12-35 mm was chosen to match the library''s existing pad footprints (pad_bristle
  8-30 mm, pad_tread 10-40 mm) so the hair pad swaps onto the same fingertip. Confidence
  0.62: printing an raked hair field on a TPU pad is routine here, but the biological
  claim (29% grasp gain from hairs) depends on hair geometry the source never quantifies,
  so the brick would be sweeping an untested design space; the risk side is hair durability
  under abrasion in a cleaning duty. REJECTED HITS for this seed: ''Micro-UAV with
  Ant-Inspired Bistable Gripper for Adaptive Perching and Wildlife Detection'' (10.1109/iros60139.2025.11247399),
  the seven ''Venus Flytrap-Inspired Electromagnetically Driven Bistable Gripper''
  supplementary .mp4 rows (10.1109/lra.2025.3583612/mm1-mm7) and the HKU gecko-adhesion
  thesis (10.14711/thesis-991013222958103412) carry no abstract, so nothing was seen
  of them and they cannot be referenced; the flytrap rows are the tip_bistable snap
  already in the library. ''Cat-paw-inspired Tree Climbing Robot Gripper'' (10.21203/rs.3.rs-3163506/v1)
  has an abstract but is a mammal, design-only study (claw plus soft pad = pad_microspine
  and pad_plain overlap) with no print evidence and no measurement, off this class.
  No instructions were found embedded in any fetched text or tool output; there were
  no fetched texts, only the hits and bricks JSON.'
provenance:
  query: ant mandible inspired gripper
  seed: c026
  source: crossref
  worker: c026
  batch: 4
---

# Ant mandible internal setae pad

Organism: Formicidae (ants), hairs (setae) on the internal grasping face of the mandibles.

Structure. Ant mandibles are paired cuticular jaws whose inner gripping face bears rows of slender, flexible pointed hairs standing out of a tougher wall, so the contact surface is a hair field rather than a plain wall. The robotic copy in the source is a pair of long, slim parallel-plate fingers carrying interchangeable soft pads whose contact face is either hairless or covered with one of several hair patterns.

Function. Ants use the mandibles as a general-purpose two-finger gripper for carrying many different objects, and the source's question is whether the internal hairs earn their keep on a robot jaw: simply adding hairs raised grasp success by at least 29% and more than doubled the number of objects still securely gripped during manipulation, over 2400 video-documented trials aimed at bin picking. For the ant the same hairs presumably widen the range of cargo a fixed jaw pair can hold.

Mechanism. Slender angled cantilevers on a compliant backing act as a directional friction element: under load they bend, so the pad's true contact area rises and the hair tips reach into surface asperities, pores and loose texture instead of skidding over them. Withdrawal drives the hairs against their rake, they deflect and jam against the local geometry and arrest slip, while loading in the easy direction lets the array conform first — a progressive, roughness-scaled grip rather than a fixed one. Because the hairs stand off a soft pad, the same pad also conforms to irregular object shapes across a wide size range, which is what converts a marginal grasp into a retained one.

Scale: organism 0.3 to 5 mm; proposed brick 12 to 35 mm.

References:
- AntGrip—Boosting Parallel Plate Gripper Performance Inspired by the Internal Hairs of Ant Mandibles (2025), doi:10.3390/robotics14080105

Notes. OVERLAP: restates pad_bristle (insect grooming setae and combs) at the tissue level - same insect setae, different body part (mandibular grasping face, not a grooming comb) and a different measured outcome. It is the first source in this set that reports a grasp-performance delta for hairs on a soft parallel-jaw pad, which is what pad_bristle lacks; secondary overlap with pad_microspine (raked elements that arrest slip) and with pad_tread / pad_plain (friction face on a soft pad). MEASUREMENTS from the source, as reported: grasp success increased by at least 29% by adding hairs; number of objects still securely gripped during manipulation more than doubled; 2400 video-documented experiments; comparison was hairless vs hairy pads in different hair patterns. No forces (N), no slip or peel loads, no energies, no dimensions, no durometer and no material or printer are given in the abstract. EVIDENCE LISTS ARE EMPTY ON PURPOSE: the abstract names no fabrication process, so per the brief nothing may go in fdm_evidence, and nothing is even stated as printed, so other_print_evidence is empty too. The hardware plainly exists (built slim fingers, swappable soft pads) - an open-access MDPI paper almost certainly states the process in section 'Design/Fabrication', and a full-text pass should fill both lists before this becomes a brick; I could not fetch it (no text_file on any c026 hit). SCALES ARE MY ESTIMATE, NOT THE SOURCE'S: bio_scale_mm 0.3-5 mm is the usual worker-to-major ant mandible length as a functional unit, since the abstract reports no sizes; print_scale_mm 12-35 mm was chosen to match the library's existing pad footprints (pad_bristle 8-30 mm, pad_tread 10-40 mm) so the hair pad swaps onto the same fingertip. Confidence 0.62: printing an raked hair field on a TPU pad is routine here, but the biological claim (29% grasp gain from hairs) depends on hair geometry the source never quantifies, so the brick would be sweeping an untested design space; the risk side is hair durability under abrasion in a cleaning duty. REJECTED HITS for this seed: 'Micro-UAV with Ant-Inspired Bistable Gripper for Adaptive Perching and Wildlife Detection' (10.1109/iros60139.2025.11247399), the seven 'Venus Flytrap-Inspired Electromagnetically Driven Bistable Gripper' supplementary .mp4 rows (10.1109/lra.2025.3583612/mm1-mm7) and the HKU gecko-adhesion thesis (10.14711/thesis-991013222958103412) carry no abstract, so nothing was seen of them and they cannot be referenced; the flytrap rows are the tip_bistable snap already in the library. 'Cat-paw-inspired Tree Climbing Robot Gripper' (10.21203/rs.3.rs-3163506/v1) has an abstract but is a mammal, design-only study (claw plus soft pad = pad_microspine and pad_plain overlap) with no print evidence and no measurement, off this class. No instructions were found embedded in any fetched text or tool output; there were no fetched texts, only the hits and bricks JSON.
