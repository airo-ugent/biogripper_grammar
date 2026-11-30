---
id: blk_print_pause_hinged_microspine_array
name: Print-pause hinged microspine array
organism: Lepidoptera larvae (caterpillar) and Blattodea (cockroach) - spines on the
  legs
structure: A soft carrier holding a row of rigid spines, each spine pivoting on an
  exposed compliant hinge built into the carrier. Half of the carrier is perforated
  with holes that get buried in the cast limb and anchored; the exposed half carries
  the spine in a centre channel. Two such rows sit stacked at different heights.
function: In the animals these spines give traction on vertical and broken ground;
  on the robot they let a soft limb push, hold and step on concrete, brick, compact
  sand and tree roots instead of slipping in place.
mechanism: Each spine finds and hooks a surface asperity on its own, so only the spines
  that meet topography carry load and the rest stay free; the spines grip the jagged
  micro-edges rather than penetrating the surface. The whole array is pressed on by
  the single actuator that moves the limb, so there is no per-spine actuation. The
  stacked rows put the upper row to work on steep or irregular ground while the lower
  row keeps working on flat ground.
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Compliant microspine carrier with the spine trapped in a centre channel, TPU Shore
  95A on an FDM 3D printer with a mid-print pause, Ervin, Bezawada & Vikas 2025
other_print_evidence:
- Soft limb cast in DragonSkin silicone rubber in a custom mould whose modified tip
  carries the microspine array; mould process not stated, Ervin, Bezawada & Vikas
  2025
actuation:
- passive
- tendon
parameters:
- name: spines_per_array
  min: 10
  max: 20
  unit: count
  note: 10 per limb tip; 20 over two limbs in the two-array robot
- name: row_split
  min: 4
  max: 6
  unit: spines per row
  note: four in the upper row, six in the lower, stacked
- name: carrier_hardness
  min: 95
  max: 95
  unit: Shore A
  note: TPU 95A printed body and hinge
- name: spine_contact_angle
  min: null
  max: null
  unit: deg
  note: fixed for all field tests; the number is lost in the extracted text
- name: anchor_hole_fraction
  min: 0.5
  max: 0.5
  unit: fraction of carrier
  note: one half carries the anchoring holes into the silicone, the exposed half carries
    the spine
- name: spine_insert_channel
  min: null
  max: null
  unit: null
  note: pause the print, drop the spine in, resume - the channel sets the spine topology
    and lets its angle be changed later
- name: displacement_gain
  min: 8
  max: 15
  unit: x
  note: mean planar displacement over the spine-free baseline; abstract says 15 and
    8 times for the two configurations, the introduction says 10 times
- name: limbs_with_arrays
  min: 1
  max: 2
  unit: count
  note: one or two of three limbs fitted, on a motor-tendon soft robot
references:
- doi: null
  arxiv: '2502.12347'
  title: Improving Grip Stability Using Passive Compliant Microspine Arrays for Soft
    Robots in Unstructured Terrain
  year: 2025
  resolved: true
tags:
- grasp
- conform
- lock
- adhere
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: pad_microspine brick, blk_hinged_microspine_array_in_soft_pad (promoted),
  blk_hinged_microspine_carrier_array, blk_dual_track_rotary_microspine_grasper, blk_ground_beetle_tarsal_spine_array,
  blk_squirrel_claw_asperity_hook_lock, blk_independently_sprung_hook_cassette. What
  it adds: the only explicit FDM evidence in this seed (TPU 95A, stated process),
  plus two build rules worth templating - pause-the-print trapping of a rigid spine
  in a printed hinge, and the holed half that mechanically anchors a hard printed
  part into a soft cast or moulded body (the stiffness-mismatch problem the paper
  names). Also a stacked two-row geometry rather than one plane. The spine material
  itself is not given in the text I could read, so treat the spine as a separate purchasable
  element (nail, pin, printed PETG hook). bio_scale_mm is my estimate; the source
  gives no insect measurements. Report as a grip/traction brick for a fingertip that
  must hold rough or wet-curved objects (branch, stone, rim), not a wiping brick.'
provenance:
  query: insect gripper
  seed: b012
  source: arxiv
  worker: b012
  batch: 3
---

# Print-pause hinged microspine array

Organism: Lepidoptera larvae (caterpillar) and Blattodea (cockroach) - spines on the legs.

Structure. A soft carrier holding a row of rigid spines, each spine pivoting on an exposed compliant hinge built into the carrier. Half of the carrier is perforated with holes that get buried in the cast limb and anchored; the exposed half carries the spine in a centre channel. Two such rows sit stacked at different heights.

Function. In the animals these spines give traction on vertical and broken ground; on the robot they let a soft limb push, hold and step on concrete, brick, compact sand and tree roots instead of slipping in place.

Mechanism. Each spine finds and hooks a surface asperity on its own, so only the spines that meet topography carry load and the rest stay free; the spines grip the jagged micro-edges rather than penetrating the surface. The whole array is pressed on by the single actuator that moves the limb, so there is no per-spine actuation. The stacked rows put the upper row to work on steep or irregular ground while the lower row keeps working on flat ground.

Scale: organism 1 to 5 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Compliant microspine carrier with the spine trapped in a centre channel, TPU Shore 95A on an FDM 3D printer with a mid-print pause, Ervin, Bezawada & Vikas 2025

Other print evidence (not FDM):
- Soft limb cast in DragonSkin silicone rubber in a custom mould whose modified tip carries the microspine array; mould process not stated, Ervin, Bezawada & Vikas 2025

References:
- Improving Grip Stability Using Passive Compliant Microspine Arrays for Soft Robots in Unstructured Terrain (2025), arXiv:2502.12347

Notes. Overlap: pad_microspine brick, blk_hinged_microspine_array_in_soft_pad (promoted), blk_hinged_microspine_carrier_array, blk_dual_track_rotary_microspine_grasper, blk_ground_beetle_tarsal_spine_array, blk_squirrel_claw_asperity_hook_lock, blk_independently_sprung_hook_cassette. What it adds: the only explicit FDM evidence in this seed (TPU 95A, stated process), plus two build rules worth templating - pause-the-print trapping of a rigid spine in a printed hinge, and the holed half that mechanically anchors a hard printed part into a soft cast or moulded body (the stiffness-mismatch problem the paper names). Also a stacked two-row geometry rather than one plane. The spine material itself is not given in the text I could read, so treat the spine as a separate purchasable element (nail, pin, printed PETG hook). bio_scale_mm is my estimate; the source gives no insect measurements. Report as a grip/traction brick for a fingertip that must hold rough or wet-curved objects (branch, stone, rim), not a wiping brick.
