---
id: blk_rolling_shear_engage_peel_release_toe
name: Rolling shear-engage peel-release toe pad
organism: Gekko spp. (gecko), whole toe and its peeling detachment stroke
structure: In the animal the toe is hyperextended at the end of a step so the lamellae
  unzip from the tip backwards, while the loading half of the step drives the setal
  shafts down onto the surface. The robotic copy is a pair of soft wedge-faced adhesive
  modules on a four-bar rolling linkage, with resistive strain gauges embedded in
  each module reading bending, contact and release state.
function: 'It gives on-off dry attachment: strong hold while the animal presses and
  drags, near-zero force once the pad is peeled, in a step lasting only tens of milliseconds.
  The gripper built on this principle held 6.3 N on a flat surface and 23 N on a convex
  surface of 18 per m curvature, and released below 3 N, below 0.8 N on the flat.'
mechanism: 'Adhesion is set by peel angle rather than by area alone: forward rolling
  tilts the asperity faces toward 0 deg peel and multiplies pull-off force, while
  reverse rolling drives the peel angle past the detachment threshold (about 30 deg
  for a seta shaft, near or above 90 deg for a pad) so the contact unzips from one
  edge. Because the four-bar converts jaw closure directly into that shear-then-peel
  history, the same grip stroke both attaches and releases.'
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- servo
- host_jaw
parameters:
- name: engage_peel_angle_deg
  min: 0
  max: 30
  unit: deg
  note: peel angle during gripping; maximum adhesion reported near 30 deg (Zhou 2013)
- name: release_peel_angle_deg
  min: 30
  max: 90
  unit: deg
  note: a single seta lets go once its shaft subtends 30 deg; pad release is modelled
    at or beyond 90 deg (Zhou 2013)
- name: object_curvature_1_per_m
  min: 0
  max: 18
  unit: 1/m
  note: convex-to-flat range demonstrated; 18 per m is a 55 mm radius, the curved
    case where adhesion peaked (Wang 2025)
- name: toe_contact_area_cm2
  min: 2
  max: 2
  unit: cm2
  note: apparent contact of one gecko toe, about 200 mm2 (Zhou 2013); size a printed
    toe to 2-6 cm2
- name: shear_stroke_pct_of_pad_length
  min: 15
  max: 40
  unit: '%'
  note: not reported by the source; proposed from the engage-to-peel geometry so the
    roll travels far enough to reach release angle
- name: linkage_type
  min: null
  max: null
  unit: none
  note: four-bar rolling module (Wang 2025); print it as a PETG linkage with TPU 95A
    flexure hinges
references:
- doi: 10.1002/aisy.202400864
  arxiv: null
  title: Gecko-Inspired Adhesive Grasping from Convex to Flat Surfaces with Contact
    Sensing
  year: 2025
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
tags:
- adhere
- conform
- grasp
- capture
- wrap
confidence: 0.45
status: verified
restricted: false
notes: 'Measured values. Wang 2025 (abstract seen in the hits file; no text_file supplied):
  adhesion up to 6.3 N on a flat surface and 23 N on an 18 per m curved surface; release
  force below 3 N and below 0.8 N on the flat; the bio-toes are pneumatically driven
  soft hierarchical adhesive modules, the rolling module is a four-bar linkage, and
  embedded resistive strain gauges report bending, adhesion or release and adhesive
  contact rate to the controller. Zhou 2013 (full text read): gecko step interval
  of tens of milliseconds; peel angle controls pull-off (about one order of magnitude
  swing, best adhesion at 30 deg); a seta releases spontaneously at a 30 deg shaft
  angle; normal and lateral force of a single seta change by more than three orders
  of magnitude between toe-gripping and toe-releasing; Kendall tape-peeling estimate
  w = F/gamma with F = 10 nN and gamma = 50 mJ/m2 giving w = 200 nm; single toe 4.3
  N over about 200 mm2; setal array 0.37 N over about 1.0 mm2. The Y-shaped gait,
  with two diagonally opposite feet loaded in tension, is the load path that keeps
  the peel angle low during stance. Process caution: Wang says only that the bio-toe
  is manufactured using soft materials, so no print process is claimed and both evidence
  lists stay empty; the rolling brick itself is ordinary printable geometry, which
  is why confidence is higher than for the microstructure cards. print_scale_mm 40-90
  mm chosen to match a two-opposing-toe cobot fingertip span that can roll over objects
  down to about 55 mm radius, the curvature the source demonstrated. Overlap: no existing
  brick carries shear-engage/peel-release actuation; it borrows its face from pad_tread
  and pad_scales and its hinges from flexure, and it complements pad_pocket if the
  strain-gauge sensing is wanted as a header pocket. Doubt: the holding forces depend
  on the adhesive skin, not the linkage, so a printed version must be paired with
  card 1 or card 3 to hold anything smooth.'
provenance:
  query: 3D printed gecko-inspired adhesive
  seed: g006
  source: openalex
  worker: g006
  batch: 4
---

# Rolling shear-engage peel-release toe pad

Organism: Gekko spp. (gecko), whole toe and its peeling detachment stroke.

Structure. In the animal the toe is hyperextended at the end of a step so the lamellae unzip from the tip backwards, while the loading half of the step drives the setal shafts down onto the surface. The robotic copy is a pair of soft wedge-faced adhesive modules on a four-bar rolling linkage, with resistive strain gauges embedded in each module reading bending, contact and release state.

Function. It gives on-off dry attachment: strong hold while the animal presses and drags, near-zero force once the pad is peeled, in a step lasting only tens of milliseconds. The gripper built on this principle held 6.3 N on a flat surface and 23 N on a convex surface of 18 per m curvature, and released below 3 N, below 0.8 N on the flat.

Mechanism. Adhesion is set by peel angle rather than by area alone: forward rolling tilts the asperity faces toward 0 deg peel and multiplies pull-off force, while reverse rolling drives the peel angle past the detachment threshold (about 30 deg for a seta shaft, near or above 90 deg for a pad) so the contact unzips from one edge. Because the four-bar converts jaw closure directly into that shear-then-peel history, the same grip stroke both attaches and releases.

Scale: organism 10 to 25 mm; proposed brick 40 to 90 mm.

References:
- Gecko-Inspired Adhesive Grasping from Convex to Flat Surfaces with Contact Sensing (2025), doi:10.1002/aisy.202400864
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5

Notes. Measured values. Wang 2025 (abstract seen in the hits file; no text_file supplied): adhesion up to 6.3 N on a flat surface and 23 N on an 18 per m curved surface; release force below 3 N and below 0.8 N on the flat; the bio-toes are pneumatically driven soft hierarchical adhesive modules, the rolling module is a four-bar linkage, and embedded resistive strain gauges report bending, adhesion or release and adhesive contact rate to the controller. Zhou 2013 (full text read): gecko step interval of tens of milliseconds; peel angle controls pull-off (about one order of magnitude swing, best adhesion at 30 deg); a seta releases spontaneously at a 30 deg shaft angle; normal and lateral force of a single seta change by more than three orders of magnitude between toe-gripping and toe-releasing; Kendall tape-peeling estimate w = F/gamma with F = 10 nN and gamma = 50 mJ/m2 giving w = 200 nm; single toe 4.3 N over about 200 mm2; setal array 0.37 N over about 1.0 mm2. The Y-shaped gait, with two diagonally opposite feet loaded in tension, is the load path that keeps the peel angle low during stance. Process caution: Wang says only that the bio-toe is manufactured using soft materials, so no print process is claimed and both evidence lists stay empty; the rolling brick itself is ordinary printable geometry, which is why confidence is higher than for the microstructure cards. print_scale_mm 40-90 mm chosen to match a two-opposing-toe cobot fingertip span that can roll over objects down to about 55 mm radius, the curvature the source demonstrated. Overlap: no existing brick carries shear-engage/peel-release actuation; it borrows its face from pad_tread and pad_scales and its hinges from flexure, and it complements pad_pocket if the strain-gauge sensing is wanted as a header pocket. Doubt: the holding forces depend on the adhesive skin, not the linkage, so a printed version must be paired with card 1 or card 3 to hold anything smooth.
