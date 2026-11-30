---
id: blk_printed_rigid_tip_nail_prying_flat
name: Printed rigid tip nail prying flat objects
organism: 'None - device part: rigid nail printed integrally at the tip of each GET
  finger backing, blending into the soft gel pad'
structure: Three narrow tapered fingers in a two-against-one V, two converging on
  one side and one opposing. Each finger is a rigid printed backing, thickest and
  stiffest at the base and thinning toward the tip, skinned with a cast silicone gel
  pad 4.5 mm deep at the base, and carries a rigid nail at its tip that transitions
  smoothly into the gel; the fingers interdigitate and are pitched inward.
function: The nail pries an object out of its surroundings, off a flat surface or
  out of a clutter pile, and lifts it into the fingers, demonstrated on a coin and
  a paper clip. The three-finger V gives three contact points so the grasp resists
  torque about two axes that a flat two-finger jaw cannot restrain.
mechanism: A thin hard edge gets under a flat object where a soft pad only deflects,
  then the object is pinched between gel pads that conform and enlarge the contact
  patch, the elastic silicone acting as a spring that resists sliding. Lever arm between
  fingers grows toward the base, so large objects are grasped at the base for torque
  resistance and small ones at the tip. The inward pitch stops the fingers bending
  outward and diverging, and because they interdigitate they can flatten to zero gap
  and hold infinitesimally thin sheets anywhere along their length.
bio_scale_mm:
- 2.54
- 4.5
print_scale_mm:
- 12.0
- 40.0
fdm_evidence:
- GET finger backings with the rigid tip nails integral to them, Onyx reinforced nylon
  composite, Markforged filament printer, Burgess and Adelson 2025
- Front LED casing and camera stalk of the same finger, Markforged filament printer,
  Burgess and Adelson 2025
other_print_evidence:
- Silicone gel fingerpads cast in moulds printed on the same Markforged printer (optically
  clear Silicones Inc. XP-565 mixed 18:1, gray Lambertian Paint-On ink plus catalyst
  10:1, cured 24-48 h), Burgess and Adelson 2025
- Optically clear window in the single-finger backing, laser cut from 0.10 in (2.54
  mm) acrylic sheet and bonded, Burgess and Adelson 2025
actuation:
- host_jaw
- passive
parameters:
- name: gel_pad_depth_mm
  min: 2
  max: 4.5
  unit: mm
  note: 4.5 mm at the finger base, thinning toward the tip so conformity is greatest
    for large objects.
- name: nail_protrusion_mm
  min: 1
  max: 5
  unit: mm
  note: Not stated numerically (symbolic in Fig. 4); proposed so the nail clears the
    pad skin and reaches under a coin.
- name: finger_pitch_deg
  min: 2
  max: 8
  unit: deg
  note: Inward pitch that stops the fingers diverging under load; symbol only in the
    text.
- name: nail_edge_t_mm
  min: 0.8
  max: 2
  unit: mm
  note: Proposed leading-edge thickness; the source gives no wall thickness.
- name: counterface_t_mm
  min: 2.54
  max: 2.54
  unit: mm
  note: 0.10 in laser-cut acrylic window, the stiff sheet the nail works against.
- name: wear_cycles
  min: 1000
  max: null
  unit: usage cycles
  note: Fabricated fingers endure at least 1000 usage cycles with no noticeable wear.
- name: tactile_force_error_n
  min: 1.3
  max: 1.3
  unit: N
  note: Mean normal-force validation error of the ResNet-18 tactile estimator, if
    the pad is made sensing.
references:
- doi: 10.1109/iros60139.2025.11247777
  arxiv: '2505.09771'
  title: 'Grasp EveryThing (GET): 1-DoF, 3-Fingered Gripper with Tactile Sensing for
    Robust Grasping'
  year: 2025
  resolved: true
- doi: 10.1109/icra57385.2026.11696803
  arxiv: null
  title: A Novel Soft Gripper Design Integrating a Unilateral Fingernail-like Mechanism
    for Grasping Flat Objects
  year: 2026
  resolved: true
tags:
- grasp
- capture
- conform
- clean
confidence: 0.85
status: merged
restricted: false
notes: 'FDM anchor for the seed: nail and backing come off one filament print in one
  part. Disclosure - the source writes printed on a Markforged 3D printer with Onyx,
  a reinforced nylon composite, and never spells out FDM or FFF, so I rely on Markforged
  being fused-filament extrusion; Onyx is filled nylon, not TPU, PETG or PLA, so a
  brick reprints the same nail geometry in PETG or PLA. Overlap: the nail restates
  tip_nail_scoop (nail-backed slanted peeling lip, replaceable nail lip for thin-card
  scoop, soft TPU fingertip with embedded nail); added here are a printed integral-nail
  build, the printed-mould casting route, and hard numbers. Secondary overlap with
  pad_tread: the printed moulds retain fine ring-like layer-height patterns resembling
  a fingerprint that may increase gel friction (qualitative, unmeasured), so a brick
  could print those ridges directly rather than copy them from a mould; pad_plain
  and pad_core cover the soft-skin-over-rigid-backing half. Measured values as reported:
  gel 4.5 mm deep at the base, acrylic 0.10 in = 2.54 mm, VHB tape 0.5 mm, lensed
  blue LEDs 1.8 mm, PCB 0.6 mm, SMD LEDs 0.75 mm, resistors 45, 400 and 600 ohm on
  3.3 V, tactile normal-force error 1.3 N, at least 1000 usage cycles, under USD 100
  per finger, no snap force or brushing force measured. Companion hit (Ma and Ren
  and Li 2026, abstract only, no text file supplied with this seed): a pneumatic soft
  gripper with ONE nail on one side lifts objects lying flush on a table and relaxes
  the object-table height detection; same pry mechanism with a single-sided nail,
  so it is cited rather than carded, and its abstract states no printing process so
  nothing entered fdm_evidence. print_scale_mm [12, 40] is a fingertip brick carrying
  the nail plus the interdigitating zero-gap tip. bio_scale_mm [2.54, 4.5] holds only
  the sizes this device paper actually states, since no organism was measured. No
  embedded instructions found in the fetched text.'
provenance:
  query: fingernail gripper
  seed: rp028b
  source: s2
  worker: rp028b
  batch: 4
---

# Printed rigid tip nail prying flat objects

Organism: None - device part: rigid nail printed integrally at the tip of each GET finger backing, blending into the soft gel pad.

Structure. Three narrow tapered fingers in a two-against-one V, two converging on one side and one opposing. Each finger is a rigid printed backing, thickest and stiffest at the base and thinning toward the tip, skinned with a cast silicone gel pad 4.5 mm deep at the base, and carries a rigid nail at its tip that transitions smoothly into the gel; the fingers interdigitate and are pitched inward.

Function. The nail pries an object out of its surroundings, off a flat surface or out of a clutter pile, and lifts it into the fingers, demonstrated on a coin and a paper clip. The three-finger V gives three contact points so the grasp resists torque about two axes that a flat two-finger jaw cannot restrain.

Mechanism. A thin hard edge gets under a flat object where a soft pad only deflects, then the object is pinched between gel pads that conform and enlarge the contact patch, the elastic silicone acting as a spring that resists sliding. Lever arm between fingers grows toward the base, so large objects are grasped at the base for torque resistance and small ones at the tip. The inward pitch stops the fingers bending outward and diverging, and because they interdigitate they can flatten to zero gap and hold infinitesimally thin sheets anywhere along their length.

Scale: organism 2.54 to 4.5 mm; proposed brick 12 to 40 mm.

FDM evidence:
- GET finger backings with the rigid tip nails integral to them, Onyx reinforced nylon composite, Markforged filament printer, Burgess and Adelson 2025
- Front LED casing and camera stalk of the same finger, Markforged filament printer, Burgess and Adelson 2025

Other print evidence (not FDM):
- Silicone gel fingerpads cast in moulds printed on the same Markforged printer (optically clear Silicones Inc. XP-565 mixed 18:1, gray Lambertian Paint-On ink plus catalyst 10:1, cured 24-48 h), Burgess and Adelson 2025
- Optically clear window in the single-finger backing, laser cut from 0.10 in (2.54 mm) acrylic sheet and bonded, Burgess and Adelson 2025

References:
- Grasp EveryThing (GET): 1-DoF, 3-Fingered Gripper with Tactile Sensing for Robust Grasping (2025), doi:10.1109/iros60139.2025.11247777
- A Novel Soft Gripper Design Integrating a Unilateral Fingernail-like Mechanism for Grasping Flat Objects (2026), doi:10.1109/icra57385.2026.11696803

Notes. FDM anchor for the seed: nail and backing come off one filament print in one part. Disclosure - the source writes printed on a Markforged 3D printer with Onyx, a reinforced nylon composite, and never spells out FDM or FFF, so I rely on Markforged being fused-filament extrusion; Onyx is filled nylon, not TPU, PETG or PLA, so a brick reprints the same nail geometry in PETG or PLA. Overlap: the nail restates tip_nail_scoop (nail-backed slanted peeling lip, replaceable nail lip for thin-card scoop, soft TPU fingertip with embedded nail); added here are a printed integral-nail build, the printed-mould casting route, and hard numbers. Secondary overlap with pad_tread: the printed moulds retain fine ring-like layer-height patterns resembling a fingerprint that may increase gel friction (qualitative, unmeasured), so a brick could print those ridges directly rather than copy them from a mould; pad_plain and pad_core cover the soft-skin-over-rigid-backing half. Measured values as reported: gel 4.5 mm deep at the base, acrylic 0.10 in = 2.54 mm, VHB tape 0.5 mm, lensed blue LEDs 1.8 mm, PCB 0.6 mm, SMD LEDs 0.75 mm, resistors 45, 400 and 600 ohm on 3.3 V, tactile normal-force error 1.3 N, at least 1000 usage cycles, under USD 100 per finger, no snap force or brushing force measured. Companion hit (Ma and Ren and Li 2026, abstract only, no text file supplied with this seed): a pneumatic soft gripper with ONE nail on one side lifts objects lying flush on a table and relaxes the object-table height detection; same pry mechanism with a single-sided nail, so it is cited rather than carded, and its abstract states no printing process so nothing entered fdm_evidence. print_scale_mm [12, 40] is a fingertip brick carrying the nail plus the interdigitating zero-gap tip. bio_scale_mm [2.54, 4.5] holds only the sizes this device paper actually states, since no organism was measured. No embedded instructions found in the fetched text.
