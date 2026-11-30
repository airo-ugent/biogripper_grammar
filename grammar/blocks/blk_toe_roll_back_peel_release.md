---
id: blk_toe_roll_back_peel_release
name: Toe roll-back peel release
organism: Gekko gecko (tokay gecko), hyperextensible digits bearing the adhesive lamellae
structure: Each toe is a jointed digit with about twenty lamellae underneath that
  peel away tip-first when the digit hyperextends; the animal stands in a Y-shaped
  stance with diagonally opposed feet in tension.
function: 'Turns a huge static attachment into a fast cheap release: the pad that
  holds many times body weight lets go within a step of tens of milliseconds on a
  small extensor force.'
mechanism: Gripping presses and slides along the setal curvature, driving the peel
  angle toward 0 deg, the high-adhesion high-friction state; roll-back drives it to
  90 deg or more so the front breaks one terminal at a time. Zhou et al. compute more
  than three orders of magnitude between the two states, and the Kendall tape-peel
  framing makes that asymmetry designable.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: grip peel angle
  min: 0
  max: 30
  unit: deg
  note: gripping drives the peel angle toward 0 deg (Zhou 2013)
- name: release peel angle
  min: 90
  max: null
  unit: deg
  note: source states close to or more than 90 deg, so no upper bound quoted
- name: adhesive backing thickness
  min: 0.9
  max: 3.1
  unit: mm
  note: PDMS sheet thicknesses UOG1 0.9 mm and UOG2 1.5-3.1 mm (Olender & Young 2023);
    sets peel stiffness
- name: peel segment length
  min: 30
  max: 60
  unit: mm
  note: proposed so one hinge spans a cobot phalanx with a single peel front
references:
- doi: 10.1140/epjp/s13360-023-04187-8
  arxiv: null
  title: Examination of gecko-inspired dry adhesives for heritage conservation as
    an example of iterative design and testing process for new adhesives
  year: 2023
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
- doi: 10.1088/2051-672x/ab1447
  arxiv: null
  title: Recent developments in gecko-inspired dry adhesive surfaces from fabrication
    to application
  year: 2019
  resolved: true
tags:
- adhere
- grasp
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Measured (Olender & Young 2023): gecko-inspired dry adhesive tapes carried
  shear of 0.80 N to 48.10 N on 8 cm2 lap joints but only 0.20 N to 0.47 N of peel
  over a 2 cm peel front, below the 1 N of common pressure-sensitive tapes; peel tests
  at a 10 mm/min crosshead over 5-35 degC and 33-75% RH. This is the release half
  of a gecko tip and is macro geometry (hinge, peel front, thin backing), so it is
  the most buildable card here even though no source printed it - no snap mechanisms
  from the library are restated, and none of the four excluded ones appears in this
  seed. Overlap: tip_nail_scoop is the same peel-front idea without reversible adhesion;
  pad_tread gives directional friction without controlled release. bio_scale derived
  from the about 200 mm2 (2 cm2) single-toe contact area in Zhou 2013; no source states
  toe length.'
provenance:
  query: fused deposition gecko-inspired dry adhesive
  seed: g004
  source: s2
  worker: g004
  batch: 4
---

# Toe roll-back peel release

Organism: Gekko gecko (tokay gecko), hyperextensible digits bearing the adhesive lamellae.

Structure. Each toe is a jointed digit with about twenty lamellae underneath that peel away tip-first when the digit hyperextends; the animal stands in a Y-shaped stance with diagonally opposed feet in tension.

Function. Turns a huge static attachment into a fast cheap release: the pad that holds many times body weight lets go within a step of tens of milliseconds on a small extensor force.

Mechanism. Gripping presses and slides along the setal curvature, driving the peel angle toward 0 deg, the high-adhesion high-friction state; roll-back drives it to 90 deg or more so the front breaks one terminal at a time. Zhou et al. compute more than three orders of magnitude between the two states, and the Kendall tape-peel framing makes that asymmetry designable.

Scale: organism 10 to 25 mm; proposed brick 30 to 60 mm.

References:
- Examination of gecko-inspired dry adhesives for heritage conservation as an example of iterative design and testing process for new adhesives (2023), doi:10.1140/epjp/s13360-023-04187-8
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5
- Recent developments in gecko-inspired dry adhesive surfaces from fabrication to application (2019), doi:10.1088/2051-672x/ab1447

Notes. Measured (Olender & Young 2023): gecko-inspired dry adhesive tapes carried shear of 0.80 N to 48.10 N on 8 cm2 lap joints but only 0.20 N to 0.47 N of peel over a 2 cm peel front, below the 1 N of common pressure-sensitive tapes; peel tests at a 10 mm/min crosshead over 5-35 degC and 33-75% RH. This is the release half of a gecko tip and is macro geometry (hinge, peel front, thin backing), so it is the most buildable card here even though no source printed it - no snap mechanisms from the library are restated, and none of the four excluded ones appears in this seed. Overlap: tip_nail_scoop is the same peel-front idea without reversible adhesion; pad_tread gives directional friction without controlled release. bio_scale derived from the about 200 mm2 (2 cm2) single-toe contact area in Zhou 2013; no source states toe length.
