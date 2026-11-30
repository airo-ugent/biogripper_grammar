---
id: blk_constant_loop_rolling_contact_wire
name: Constant-loop rolling-contact wire finger
organism: Homo sapiens (finger MCP, PIP, DIP naming used throughout by the source;
  no animal data reported)
structure: A four-joint-output finger in which the MCP is driven by two coordinated
  rigid-link transmission sets while the PIP and the DIP are each driven by a closed-loop
  wire that runs around circular rolling-contact joints. The transmission radius at
  the PIP is made larger than the one at the DIP.
function: Every joint gets its own independent input, so the finger can press with
  the tip while holding the middle joint, or bend one joint and keep the other stiff.
  The source reports mean peak fingertip forces of 21.28 N, 9.22 N and 5.75 N under
  isolated MCP, PIP and DIP actuation, and shows the resulting postures on objects
  of different geometry and size.
mechanism: Routing the wire around rolling contacts keeps the total loop length constant
  as the joint rotates, so a differential pair of loops needs no slack take-up and
  the two wires stay decoupled through the stroke. The DIP routing is arranged so
  that PIP motion does not disturb the DIP's differential actuation at a fixed MCP,
  which is what makes per-joint force figures meaningful instead of a whole-hand number.
  Distal wire transmission, MCP linkage and fingertip kinematics are all modelled
  analytically, and the transmission behaviour is measured from ball-screw displacements
  tracked with ArUco markers.
bio_scale_mm:
- 20.0
- 78.0
print_scale_mm:
- 55.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- other
parameters:
- name: finger_dof
  min: 4
  max: 4
  unit: null
  note: 'Source-reported: a fully actuated 4-DOF finger, i.e. no joint coupling tendon,
    unlike the Faive layout.'
- name: mcp_transmission_sets
  min: 2
  max: 2
  unit: null
  note: The MCP uses two coordinated rigid-link sets rather than a wire loop; the
    paper keeps the proximal joint rigid and the distal joints rolling-contact wires.
- name: pip_to_dip_radius_ratio
  min: 1.2
  max: 2.0
  unit: ratio
  note: The source states only that the PIP transmission radius is larger than the
    DIP one; no value is given, so the band is my proposed template span.
- name: isolated_joint_peak_fingertip_force_N
  min: 5.75
  max: 21.28
  unit: N
  note: 'Source-reported means under isolated actuation: DIP 5.75 N, PIP 9.22 N, MCP
    21.28 N. The ratio between them is the torque budget a printed transmission must
    reproduce.'
- name: wire_loop_length_change_during_rotation
  min: 0
  max: 0
  unit: mm
  note: 'The design target, stated qualitatively: the circular rolling-contact geometry
    maintains the total wire-loop length during joint rotation, so an ideal brick
    adds no length. Any printed deviation is slack that has to be taken up.'
- name: cross_joint_independence
  min: null
  max: null
  unit: null
  note: DIP actuation is designed to be insensitive to PIP motion at a fixed MCP;
    the paper validates the intended mechanical decoupling by driving joints in isolation.
- name: rolling_contact_joint_shape
  min: null
  max: null
  unit: null
  note: Circular rolling-contact joints in the wire path specifically - constant radius
    is what holds the loop length, at the price of a fixed-axis rotation, unlike the
    Faive and knee variants.
- name: transmission_measurement
  min: null
  max: null
  unit: null
  note: Ball-screw displacement read out by ArUco-marker tracking; 'other' in the
    actuation list is this motor-driven linear stage, which is a test rig rather than
    a proposed drive.
references:
- doi: null
  arxiv: '2610.10180'
  title: Design of a Fully Actuated 4-DOF Robotic Finger With Joint-Specific Hybrid
    Remote Actuation
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.62
status: verified
restricted: false
notes: 'OVERLAP: closest to blk_differential_two_joint_finger_drive (differential
  drive of two finger joints) and to blk_four_bar_moment_arm_tendon_joint; also answers
  a weakness in blk_tendon_routed_through_joint_centres, where a fixed routing gives
  a constant moment arm but no loop-length invariance. The new content is the specific
  claim that a rolling-contact routing keeps the total wire-loop length constant during
  rotation, which removes the slack take-up that an antagonistic wire finger normally
  needs, and the per-joint force split 21.28/9.22/5.75 N as a printed-transmission
  design target. Only the abstract was available for this hit (no text_file), so everything
  above is abstract-level: no dimensions, no materials, no fabrication statement,
  hence empty evidence lists. The arXiv id 2610.10180 is dated 2026 and the paper
  gives no DOI in our hit record, so the id is copied verbatim from the tool result.
  bio_scale_mm [20, 78] is my estimate of the human finger the anatomy naming refers
  to, not a source measurement. print_scale_mm [55, 100] is my proposal: a four-joint
  finger brick long enough to reach into a gap with an MCP-to-tip chain, keeping the
  whole transmission inside a cobot-finger envelope. Confidence 0.62: circular rolling
  cams and a wire loop are ordinary FDM geometry in PETG, but the decoupling depends
  on routing tolerances of well under a millimetre, which is where a printed joint
  will drift, and no source here printed one.'
provenance:
  query: rolling contact joint
  seed: t003
  source: arxiv
  worker: t003
  batch: 2
---

# Constant-loop rolling-contact wire finger

Organism: Homo sapiens (finger MCP, PIP, DIP naming used throughout by the source; no animal data reported).

Structure. A four-joint-output finger in which the MCP is driven by two coordinated rigid-link transmission sets while the PIP and the DIP are each driven by a closed-loop wire that runs around circular rolling-contact joints. The transmission radius at the PIP is made larger than the one at the DIP.

Function. Every joint gets its own independent input, so the finger can press with the tip while holding the middle joint, or bend one joint and keep the other stiff. The source reports mean peak fingertip forces of 21.28 N, 9.22 N and 5.75 N under isolated MCP, PIP and DIP actuation, and shows the resulting postures on objects of different geometry and size.

Mechanism. Routing the wire around rolling contacts keeps the total loop length constant as the joint rotates, so a differential pair of loops needs no slack take-up and the two wires stay decoupled through the stroke. The DIP routing is arranged so that PIP motion does not disturb the DIP's differential actuation at a fixed MCP, which is what makes per-joint force figures meaningful instead of a whole-hand number. Distal wire transmission, MCP linkage and fingertip kinematics are all modelled analytically, and the transmission behaviour is measured from ball-screw displacements tracked with ArUco markers.

Scale: organism 20 to 78 mm; proposed brick 55 to 100 mm.

References:
- Design of a Fully Actuated 4-DOF Robotic Finger With Joint-Specific Hybrid Remote Actuation (2026), arXiv:2610.10180

Notes. OVERLAP: closest to blk_differential_two_joint_finger_drive (differential drive of two finger joints) and to blk_four_bar_moment_arm_tendon_joint; also answers a weakness in blk_tendon_routed_through_joint_centres, where a fixed routing gives a constant moment arm but no loop-length invariance. The new content is the specific claim that a rolling-contact routing keeps the total wire-loop length constant during rotation, which removes the slack take-up that an antagonistic wire finger normally needs, and the per-joint force split 21.28/9.22/5.75 N as a printed-transmission design target. Only the abstract was available for this hit (no text_file), so everything above is abstract-level: no dimensions, no materials, no fabrication statement, hence empty evidence lists. The arXiv id 2610.10180 is dated 2026 and the paper gives no DOI in our hit record, so the id is copied verbatim from the tool result. bio_scale_mm [20, 78] is my estimate of the human finger the anatomy naming refers to, not a source measurement. print_scale_mm [55, 100] is my proposal: a four-joint finger brick long enough to reach into a gap with an MCP-to-tip chain, keeping the whole transmission inside a cobot-finger envelope. Confidence 0.62: circular rolling cams and a wire loop are ordinary FDM geometry in PETG, but the decoupling depends on routing tolerances of well under a millimetre, which is where a printed joint will drift, and no source here printed one.
