---
id: blk_length_adjusted_asymmetric_finger_pair
name: Length-adjusted asymmetric finger pair
organism: None reported (engineering length-adjustable finger; the source's rationale
  is the human bin-picking hand twist)
structure: A two-finger head in which every finger carries its own prismatic extension
  (Actunonix L12-R) and its own rotation (Wishiot RDS3235), the pair riding on one
  paralleljaw axis - two slides, two rotaries and one pinch for five degrees of freedom.
  Both finger bodies are printed in PLA to keep the head light.
function: 'It buys the reach and posture of a sixteen-DoF hand from a two-finger gripper:
  scooping under a flat object inside a confined workspace, rolling and turning it
  in hand, and matching the stroke of a rubbing motion to objects of different size.'
mechanism: Setting the fingers to different lengths makes one tip a low leading scoop
  while the other stays back as a stopper, and the offset also lets the hand twist
  into the posture a task needs - the source's stated reason prior bin-picking work
  used adjustable asymmetric fingers. The same slide then serves the singulation stroke,
  so linear travel is doing duty for both retrieval and cleaning. Rotation retracts
  a tip inward to close off the pocket under a small object.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Finger arms with integrated actuator mounting, PLA, process stated only as '3D printing',
  Zhou et al. 2024 (arXiv:2408.00610)
actuation:
- servo
- other
- host_jaw
parameters:
- name: per-finger linear travel
  min: null
  max: null
  unit: mm
  note: the source states a travel range but the numeral was stripped in text extraction
- name: per-finger working rotation
  min: null
  max: null
  unit: deg
  note: given as plus/minus a symmetric range in the source; numeral stripped
- name: finger-length asymmetry offset
  min: 0
  max: 30
  unit: mm
  note: proposed sweep for a template; the source only requires that the fingers differ
- name: degrees of freedom of the head
  min: 5
  max: 5
  unit: DoF
  note: two linear plus two rotary plus one parallel jaw, as assembled in the source
- name: slide pair clearance
  min: 0.1
  max: 0.3
  unit: mm
  note: proposed for a printed dovetail or prismatic slide in PETG
- name: finger wall thickness
  min: 1.6
  max: 3.2
  unit: mm
  note: proposed; the source states lightweight printed arms without dimensions
- name: lockable holding torque at extended length
  min: null
  max: null
  unit: N
  note: 'unresolved: a printed slide must hold against scoop reaction, and the source
    does not report its fastening method'
references:
- doi: null
  arxiv: '2408.00610'
  title: In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper
  year: 2024
  resolved: true
tags:
- reach
- grasp
- capture
- conform
confidence: 0.75
status: rejected
restricted: false
notes: 'Overlaps the engineering cards blk_follow_the_leader_telescoping_gap_entry,
  blk_hollow_telescoping_shaft_for_tool_delivery and blk_self_locking_leadscrew_finger_joint;
  it is closest to a segment/mount brick, not a tip, and would sit in the segment
  family next to flexure and rolling_contact. No organism is claimed because the source
  presents this as hardware, so bio_scale_mm carries the printed finger module''s
  own scale and the functional unit is the whole finger. Value added: a working demonstration
  that per-finger prismatic travel, not more fingers, is what produced the in-hand
  dexterity, which argues for a printed slide-and-lock segment brick in the grammar.
  Doubt: the paper does not say how the extended finger is held against scooping load,
  so any template has to solve locking itself (leadscrew, jamming, or a printed wedge
  clamp).'
provenance:
  query: singulation scooping tactile
  seed: f01
  source: arxiv
  worker: f01
  batch: 2
---

# Length-adjusted asymmetric finger pair

Organism: None reported (engineering length-adjustable finger; the source's rationale is the human bin-picking hand twist).

Structure. A two-finger head in which every finger carries its own prismatic extension (Actunonix L12-R) and its own rotation (Wishiot RDS3235), the pair riding on one paralleljaw axis - two slides, two rotaries and one pinch for five degrees of freedom. Both finger bodies are printed in PLA to keep the head light.

Function. It buys the reach and posture of a sixteen-DoF hand from a two-finger gripper: scooping under a flat object inside a confined workspace, rolling and turning it in hand, and matching the stroke of a rubbing motion to objects of different size.

Mechanism. Setting the fingers to different lengths makes one tip a low leading scoop while the other stays back as a stopper, and the offset also lets the hand twist into the posture a task needs - the source's stated reason prior bin-picking work used adjustable asymmetric fingers. The same slide then serves the singulation stroke, so linear travel is doing duty for both retrieval and cleaning. Rotation retracts a tip inward to close off the pocket under a small object.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Finger arms with integrated actuator mounting, PLA, process stated only as '3D printing', Zhou et al. 2024 (arXiv:2408.00610)

References:
- In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper (2024), arXiv:2408.00610

Notes. Overlaps the engineering cards blk_follow_the_leader_telescoping_gap_entry, blk_hollow_telescoping_shaft_for_tool_delivery and blk_self_locking_leadscrew_finger_joint; it is closest to a segment/mount brick, not a tip, and would sit in the segment family next to flexure and rolling_contact. No organism is claimed because the source presents this as hardware, so bio_scale_mm carries the printed finger module's own scale and the functional unit is the whole finger. Value added: a working demonstration that per-finger prismatic travel, not more fingers, is what produced the in-hand dexterity, which argues for a printed slide-and-lock segment brick in the grammar. Doubt: the paper does not say how the extended finger is held against scooping load, so any template has to solve locking itself (leadscrew, jamming, or a printed wedge clamp).
