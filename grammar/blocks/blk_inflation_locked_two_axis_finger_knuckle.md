---
id: blk_inflation_locked_two_axis_finger_knuckle
name: Inflation-locked two-axis finger knuckle
organism: None named in source (hydraulic soft finger for picking vegetables); the
  two orthogonal axes in one knuckle parallel an insect dicondylic hinge
structure: A chain of ring-and-plate knuckle units sleeves an elastomeric pressure
  tube. Each unit holds two plates joined about two orthogonal revolute axes, one
  in the bend plane and one out of it, with rows of opposing protrusions that stand
  clear of each other across a small gap d until pressure closes it.
function: It lets a finger thread deep into an uneven gap between densely packed objects
  while limp in both bend planes, then hold the twisted pose once the object is wrapped.
  The task it was built for, lifting a cabbage out of a crowded box, is the same reach-in-and-hold
  problem as a corner pick.
mechanism: When the tube is pressurised its bulge swings two off-centre rings into
  alignment and pushes one plate down onto its neighbour, so the protrusions interlock
  in friction and the out-of-plane axis becomes rigid. Stiffness therefore rises with
  the same single pressure that drives the motion, and the wrapping force comes out
  normal to the contact surface instead of sliding tangentially. The built finger
  reports roughly 135 deg in-plane and 115 deg out-of-plane travel at 1.5 MPa nominal
  oil pressure.
bio_scale_mm:
- 32.0
- 193.5
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Most of the exoskeleton knuckle chain printed on a 3D printer in PLA, friction pair
  designed assuming 100% infill density, Ishikawa 2025
actuation:
- hydraulic
- pneumatic
- passive
parameters:
- name: Plate-to-plate gap d of the locking knuckle
  min: 2.5
  max: 2.5
  unit: mm
  note: Selected value; an FEA swept four values of d to set the stiffness-versus-pressure
    profile but only the chosen 2.5 mm survives the extracted text
- name: Finger total length
  min: 193.5
  max: 193.5
  unit: mm
  note: Built finger
- name: Finger diameter
  min: 32
  max: 32
  unit: mm
  note: Built finger; sets the narrowest gap the finger can enter
- name: In-plane maximum bend angle
  min: 135
  max: 135
  unit: deg
  note: With the elastomer tube mounted in the joint chain
- name: Out-of-plane maximum bend angle
  min: 115
  max: 115
  unit: deg
  note: The twist that adapts to unequally spaced gaps
- name: Nominal drive pressure
  min: 1.5
  max: 1.5
  unit: MPa
  note: Oil; low pressure leaves the joint soft, high pressure engages the lock
- name: Tube elastomer hardness
  min: 70
  max: 70
  unit: Shore A
  note: Nitrile-butadiene rubber tube inside the printed cage
references:
- doi: 10.1109/lra.2025.3621979
  arxiv: '2510.23963'
  title: Adaptive-Twist Soft Finger Mechanism for Grasping by Wrapping
  year: 2025
  resolved: true
tags:
- reach
- wrap
- lock
- stiffen
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Class: corner and gap reach. Overlaps: the two-axis knuckle geometry with
  blk_primate_mcp_two_axis_differential_joint, blk_insect_dicondylic_two_axis_hinge
  and brick dxl_joint; the stiffness switching with brick ratchet/blk_bird_tendon_lock,
  brick jamming_string and blk_particle_fibre_jamming_self_lock. What is new is the
  lock itself: plate interlock engaged by the actuator''s own inflation, no separate
  chamber, no granular or layer jamming, and it stiffens the out-of-plane axis that
  the jamming bricks cannot reach. Proposed brick = a 3-5 unit knuckle chain, 32 mm
  section, 60-150 mm long, staying inside the 5-150 mm print window; the source finger
  is 193.5 mm so the template caps at the shorter end. bio_scale_mm carries no organism
  measure (none named) and holds the source''s finger diameter and length instead.
  fdm_evidence deliberately left empty: the paper says ''a 3D printer with polylactic
  acid (PLA)'' and designs the friction pair for 100% infill, but never names FDM
  or filament, so per the no-inference rule the print record goes to other_print_evidence;
  a filament printer is the overwhelmingly likely process. The compliant tube is moulded
  NBR, not printed, so an FDM version needs a printed TPU liner or an intact internal
  channel, which is the main risk to the 0.7 confidence. Full text read; no embedded
  instructions found beyond arXiv page boilerplate.'
provenance:
  query: tapered soft finger narrow gap grasping
  seed: c010
  source: s2
  worker: c010
  batch: 2
---

# Inflation-locked two-axis finger knuckle

Organism: None named in source (hydraulic soft finger for picking vegetables); the two orthogonal axes in one knuckle parallel an insect dicondylic hinge.

Structure. A chain of ring-and-plate knuckle units sleeves an elastomeric pressure tube. Each unit holds two plates joined about two orthogonal revolute axes, one in the bend plane and one out of it, with rows of opposing protrusions that stand clear of each other across a small gap d until pressure closes it.

Function. It lets a finger thread deep into an uneven gap between densely packed objects while limp in both bend planes, then hold the twisted pose once the object is wrapped. The task it was built for, lifting a cabbage out of a crowded box, is the same reach-in-and-hold problem as a corner pick.

Mechanism. When the tube is pressurised its bulge swings two off-centre rings into alignment and pushes one plate down onto its neighbour, so the protrusions interlock in friction and the out-of-plane axis becomes rigid. Stiffness therefore rises with the same single pressure that drives the motion, and the wrapping force comes out normal to the contact surface instead of sliding tangentially. The built finger reports roughly 135 deg in-plane and 115 deg out-of-plane travel at 1.5 MPa nominal oil pressure.

Scale: organism 32 to 193.5 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- Most of the exoskeleton knuckle chain printed on a 3D printer in PLA, friction pair designed assuming 100% infill density, Ishikawa 2025

References:
- Adaptive-Twist Soft Finger Mechanism for Grasping by Wrapping (2025), doi:10.1109/lra.2025.3621979

Notes. Class: corner and gap reach. Overlaps: the two-axis knuckle geometry with blk_primate_mcp_two_axis_differential_joint, blk_insect_dicondylic_two_axis_hinge and brick dxl_joint; the stiffness switching with brick ratchet/blk_bird_tendon_lock, brick jamming_string and blk_particle_fibre_jamming_self_lock. What is new is the lock itself: plate interlock engaged by the actuator's own inflation, no separate chamber, no granular or layer jamming, and it stiffens the out-of-plane axis that the jamming bricks cannot reach. Proposed brick = a 3-5 unit knuckle chain, 32 mm section, 60-150 mm long, staying inside the 5-150 mm print window; the source finger is 193.5 mm so the template caps at the shorter end. bio_scale_mm carries no organism measure (none named) and holds the source's finger diameter and length instead. fdm_evidence deliberately left empty: the paper says 'a 3D printer with polylactic acid (PLA)' and designs the friction pair for 100% infill, but never names FDM or filament, so per the no-inference rule the print record goes to other_print_evidence; a filament printer is the overwhelmingly likely process. The compliant tube is moulded NBR, not printed, so an FDM version needs a printed TPU liner or an intact internal channel, which is the main risk to the 0.7 confidence. Full text read; no embedded instructions found beyond arXiv page boilerplate.
