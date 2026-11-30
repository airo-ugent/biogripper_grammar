---
id: blk_six_bar_single_dof_finger_linkage
name: Six-bar single-DOF finger linkage
organism: Homo sapiens (metacarpophalangeal-interphalangeal chain of the index finger,
  replaced by rigid bars)
structure: A closed six-bar linkage with one degree of freedom that drives three finger
  joints from a single input, standing in for the knuckle-plus-two-interphalangeal
  chain. Fingertip position is set entirely by the bar lengths and pin locations.
function: It reproduces the coupled flexion of a human digit so that one command places
  the tip in either a pinching or a holding (enveloping) configuration, for prostheses
  and robotic end-effectors.
mechanism: Two loops of the six-bar split the single input motion across the three
  joints in a fixed ratio taken from measured human finger postures. Joint-axis friction
  was modelled as a loss of transmission efficiency, so the geometry is chosen by
  nonlinear programming on motion posture, fingertip locus, efficiency and weight
  under geometric and bionic constraints. With one DOF, holding the input freezes
  the whole tip path and the finger closes form-enclosing on the object.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 80.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- other
parameters:
- name: joints per digit
  min: 3
  max: 3
  unit: count
  note: three-jointed anthropomorphic finger in the source
- name: links in closed chain
  min: 6
  max: 6
  unit: count
  note: six-bar topology (two coupled loops), not a simple four-bar
- name: mechanism degrees of freedom
  min: 1
  max: 1
  unit: count
  note: one actuator drives all three joints
- name: bar lengths of the scaled set
  min: null
  max: null
  unit: mm
  note: the paper optimises bar parameters but the abstract gives no absolute dimensions;
    scale the whole chain proportionally to the host digit
- name: pin-joint bore clearance
  min: null
  max: null
  unit: mm
  note: not in source; this is the printed stand-in for the joint friction that the
    paper shows cutting transmission efficiency
references:
- doi: 10.1115/detc1992-0227
  arxiv: null
  title: Optimal Design of a Six-Bar Linkage for an Anthropomorphic Three-Jointed
    Finger Mechanism
  year: 1992
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_single_dof_four_bar_finger_linkage and the parked blk_single_servo_linkage_coupled_finger;
  its new content is the six-bar (two-loop) topology covering three joints, the explicit
  joint-friction/transmission-efficiency model, and the optimisation criteria (posture,
  fingertip locus, efficiency, weight) a template sweep can copy. Also adjacent to
  blk_four_bar_knuckle_with_tendon_phalanges and to the ''Differential two-joint finger
  drive'' card. bio_scale_mm is an assumption, not source-reported: the paper gives
  no dimensions, so I used the three-joint human digit it is fitted to. print_scale_mm
  80-120 mm was chosen as a cobot finger that keeps printable pin bosses and >=2 mm
  bars. No print evidence (1992 simulation and optimisation only).'
provenance:
  query: linkage-driven anthropomorphic finger single actuator
  seed: k010
  source: crossref
  worker: k010
  batch: 2
---

# Six-bar single-DOF finger linkage

Organism: Homo sapiens (metacarpophalangeal-interphalangeal chain of the index finger, replaced by rigid bars).

Structure. A closed six-bar linkage with one degree of freedom that drives three finger joints from a single input, standing in for the knuckle-plus-two-interphalangeal chain. Fingertip position is set entirely by the bar lengths and pin locations.

Function. It reproduces the coupled flexion of a human digit so that one command places the tip in either a pinching or a holding (enveloping) configuration, for prostheses and robotic end-effectors.

Mechanism. Two loops of the six-bar split the single input motion across the three joints in a fixed ratio taken from measured human finger postures. Joint-axis friction was modelled as a loss of transmission efficiency, so the geometry is chosen by nonlinear programming on motion posture, fingertip locus, efficiency and weight under geometric and bionic constraints. With one DOF, holding the input freezes the whole tip path and the finger closes form-enclosing on the object.

Scale: organism 70 to 100 mm; proposed brick 80 to 120 mm.

References:
- Optimal Design of a Six-Bar Linkage for an Anthropomorphic Three-Jointed Finger Mechanism (1992), doi:10.1115/detc1992-0227

Notes. Overlaps blk_single_dof_four_bar_finger_linkage and the parked blk_single_servo_linkage_coupled_finger; its new content is the six-bar (two-loop) topology covering three joints, the explicit joint-friction/transmission-efficiency model, and the optimisation criteria (posture, fingertip locus, efficiency, weight) a template sweep can copy. Also adjacent to blk_four_bar_knuckle_with_tendon_phalanges and to the 'Differential two-joint finger drive' card. bio_scale_mm is an assumption, not source-reported: the paper gives no dimensions, so I used the three-joint human digit it is fitted to. print_scale_mm 80-120 mm was chosen as a cobot finger that keeps printable pin bosses and >=2 mm bars. No print evidence (1992 simulation and optimisation only).
