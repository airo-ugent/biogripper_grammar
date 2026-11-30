---
id: blk_constrictor_loop_against_high_friction
name: Constrictor loop against high-friction pad
organism: Boidae (constrictor snakes)
structure: 'A constrictor lays several coils around prey and tightens them against
  its own ventral side, which carries high-friction oriented scales, so the prey is
  squeezed between a tensioned band and a soft, grippy body surface. Olukayode et
  al. build exactly this pairing: a PET strip loop that winds around the object and
  presses it into a high-density EVA foam pad on a 3D printed soft-rigid palm.'
function: Constriction immobilises prey with a broad, evenly distributed pressure
  instead of a point pinch, so it works on irregular bodies. The printed gripper grasped
  objects of various shapes, sizes, weights and textures by wrapping the loop and
  pulling it into tension against the padded palm.
mechanism: Gripping force is set by loop tension (R = 2T sin(theta)) and the payload
  the hold carries is set by the interface friction coefficient, so a grippier pad
  lets the same actuator hold more with less squeeze. A wide strip rather than a string
  turns the contact into plane-on-plane, spreading stress over a larger area so soft
  or fragile objects are not cut, and the geared spool back-drives so the hold survives
  power loss.
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- Gripper body, rigid palm, spool and pod printed from PETG filament (stated 1.5 mm)
  on a Creality Ender 3 Pro at 100% infill, Olukayode 2026
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: palm pad thickness
  min: 10
  max: 10
  unit: mm
  note: cut from high-density EVA foam sheet
- name: pad foam density
  min: 180
  max: 180
  unit: kg/m3
  note: high-density EVA chosen for cushioning plus high friction
- name: loop strip thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: PET sheet; inelastic but flexible, and stiff enough to hold an open loop for
    positioning
- name: wrap angle theta
  min: 0
  max: 90
  unit: deg
  note: angle between loop and palm surface; required tension falls as theta approaches
    90 deg, i.e. when the load spans the palm width
- name: loop tensile force
  min: null
  max: 7.37
  unit: N
  note: maximum measured in the prototype
- name: gripping force
  min: null
  max: 8.7
  unit: N
  note: maximum measured normal force on the object
- name: body infill
  min: 100
  max: 100
  unit: '%'
  note: rigid structural parts printed solid and glued at the joints
- name: spool gearbox ratio
  min: null
  max: 210
  unit: :1
  note: N20 geared DC motor, 0.5 kg.cm rated and 1.5 kg.cm stall torque; high ratio
    gives the power-loss hold
references:
- doi: 10.5937/fme2601174o
  arxiv: null
  title: Design of a PET plastic-loop robotic gripper with a soft-rigid palm for adaptive
    and enveloping grasping
  year: 2026
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: parked
restricted: false
notes: 'The source explicitly calls its own design non-biomimetic; the constriction
  framing is ours, from standard snake biology, and the review only supports the oriented-scale
  friction half. Recorded openly because the card''s mechanical claims (tension, friction,
  plane-on-plane contact, self-holding) are all in the paper. Overlaps log_spiral
  / blk_log_spiral for enveloping wrap and pad_plain for the palm pad, but adds the
  one thing the library lacks for heavy or irregular cleaning objects: a wrap that
  holds with a wide low-stress contact, plus the only real FDM evidence in this seed.
  bio_scale_mm [30,120] is our estimate of coil span around typical prey; print_scale_mm
  [40,90] is a palm pad a cobot jaw closes against (device dimensions in Table 1 were
  outside the retrieved text). Pad was cut foam, not printed; a printed TPU lattice
  pad is the proposed brick, untested by any source here.'
provenance:
  query: printed soft skin anisotropic friction gripper
  seed: s064
  source: s2
  worker: s064
  batch: 1
---

# Constrictor loop against high-friction pad

Organism: Boidae (constrictor snakes).

Structure. A constrictor lays several coils around prey and tightens them against its own ventral side, which carries high-friction oriented scales, so the prey is squeezed between a tensioned band and a soft, grippy body surface. Olukayode et al. build exactly this pairing: a PET strip loop that winds around the object and presses it into a high-density EVA foam pad on a 3D printed soft-rigid palm.

Function. Constriction immobilises prey with a broad, evenly distributed pressure instead of a point pinch, so it works on irregular bodies. The printed gripper grasped objects of various shapes, sizes, weights and textures by wrapping the loop and pulling it into tension against the padded palm.

Mechanism. Gripping force is set by loop tension (R = 2T sin(theta)) and the payload the hold carries is set by the interface friction coefficient, so a grippier pad lets the same actuator hold more with less squeeze. A wide strip rather than a string turns the contact into plane-on-plane, spreading stress over a larger area so soft or fragile objects are not cut, and the geared spool back-drives so the hold survives power loss.

Scale: organism 30 to 120 mm; proposed brick 40 to 90 mm.

FDM evidence:
- Gripper body, rigid palm, spool and pod printed from PETG filament (stated 1.5 mm) on a Creality Ender 3 Pro at 100% infill, Olukayode 2026

References:
- Design of a PET plastic-loop robotic gripper with a soft-rigid palm for adaptive and enveloping grasping (2026), doi:10.5937/fme2601174o
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. The source explicitly calls its own design non-biomimetic; the constriction framing is ours, from standard snake biology, and the review only supports the oriented-scale friction half. Recorded openly because the card's mechanical claims (tension, friction, plane-on-plane contact, self-holding) are all in the paper. Overlaps log_spiral / blk_log_spiral for enveloping wrap and pad_plain for the palm pad, but adds the one thing the library lacks for heavy or irregular cleaning objects: a wrap that holds with a wide low-stress contact, plus the only real FDM evidence in this seed. bio_scale_mm [30,120] is our estimate of coil span around typical prey; print_scale_mm [40,90] is a palm pad a cobot jaw closes against (device dimensions in Table 1 were outside the retrieved text). Pad was cut foam, not printed; a printed TPU lattice pad is the proposed brick, untested by any source here.
