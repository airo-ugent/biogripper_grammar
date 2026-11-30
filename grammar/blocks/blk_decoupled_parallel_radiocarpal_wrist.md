---
id: blk_decoupled_parallel_radiocarpal_wrist
name: Decoupled parallel radiocarpal wrist
organism: Homo sapiens (human wrist, radiocarpal articulation)
structure: The human wrist puts its flexion-extension and radial-ulnar deviation axes
  close to one geometric centre, with the long finger tendons crossing that centre.
  Ruka-v2 copies it as a passive spherical ball joint that defines the pivot, surrounded
  by two rectangular parallel linkages, one per axis, whose rotation axes meet at
  that same point.
function: Two nearly independent wrist axes let the palm tilt into confined spaces
  and keep a fingertip or pad normal to a curved surface without recruiting the whole
  arm. In the printed hands this is what makes cabinet-interior work, thin-object
  pinches and re-orientation during a grasp possible.
mechanism: 'The pivot is decoupled from the actuation: the ball joint carries the
  reaction loads and fixes the centre of rotation, while each degree of freedom is
  driven by its own closed linkage chain from a proximal motor, which cuts cross-axis
  coupling and palm translation. Because the finger tendons pass through a hole in
  the ball, wrist posture barely changes their effective length. Reported printed
  ranges are 45 deg flexion and 30 deg extension with 35 deg deviation each way (Ruka-v2)
  and +/-20 deg deviation with +80/-18 deg flexion-extension in a concentric servo-driven
  version that demonstrates blackboard wiping.'
bio_scale_mm:
- 35.0
- 60.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Full hand incl. 2-DOF decoupled parallel wrist and ball-joint pivot, structural
  parts 3D printed, filament/resin not stated in the fetched text (only "3D printer"
  as the single special tool); public print files. Liu et al. 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: wrist_flexion_deg
  min: 30
  max: 90
  unit: deg
  note: printed Ruka-v2 45 deg; human 80-90 deg; CRAFT-Wrist +80 deg flexion
- name: wrist_extension_deg
  min: 18
  max: 70
  unit: deg
  note: printed Ruka-v2 30 deg; CRAFT-Wrist -18 deg; human 70 deg
- name: deviation_deg
  min: 20
  max: 35
  unit: deg
  note: radial and ulnar; Ruka-v2 35 deg both ways, CRAFT-Wrist +/-20 deg, human 20-30
    deg
- name: driven_axes
  min: 2
  max: 2
  unit: count
  note: one linkage chain per axis, axes meeting at a common pivot
- name: pivot_type
  min: null
  max: null
  unit: null
  note: passive spherical ball joint defines the centre; actuation linkages are separate
    from it
- name: tendon_path_offset_from_pivot_mm
  min: 0
  max: 5
  unit: mm
  note: through-hole in the ball keeps the bundle near the rotation centre; the source
    gives no dimension, range is my proposal for a 40-80 mm brick
- name: motor_location
  min: null
  max: null
  unit: null
  note: all wrist and finger motors proximal in the forearm; only bearings, fasteners
    and springs are off-the-shelf
- name: envelope_diameter_mm
  min: 40
  max: 80
  unit: mm
  note: proposed cobot wrist brick; hand is human-size in the source
references:
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2609.22681'
  title: A Direct Rigid Transmission 2-DoF Wrist Extension for Tendon-Driven Hand
  year: 2026
  resolved: true
- doi: null
  arxiv: '2604.00738'
  title: 'SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand
    with Integrated Wrist and Carpal Tunnel'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2604.17863'
  title: Periodic Steady-State Control of a Handkerchief-Spinning Task Using a Parallel
    Anti-Parallelogram Tendon-driven Wrist
  year: 2026
  resolved: true
tags:
- conform
- reach
- wipe
confidence: 0.62
status: verified
restricted: false
notes: 'Overlaps bricks `wrist` and `dxl_wrist` (both currently seahorse/vertebrate-attributed
  with no source card): this card gives them an anthropomorphic two-axis geometry
  with an open-source printed build. It is a kinematic brick, not a compliant one
  - the pivot is a printed or off-the-shelf ball joint plus linkages, so a template
  has to span linkage length and pivot height rather than wall thickness. The 2604.17863
  reference contributes an alternative geometry for the same job: a parallel anti-parallelogram
  (crossed four-bar) tendon wrist with 90 deg omnidirectional tilt, low inertia and
  decoupled roll-pitch sensing - I did not make it a separate card because I found
  no biological anchor for a crossed four-bar in the texts available. Caveats: Ruka-v2''s
  comparison table lost a column in the HTML-to-text dump, so which degree-of-freedom
  number is human and which is printed is inferred from its pass marks; CRAFT-Wrist
  states an initial prototype with no printing process, so it is not print evidence.
  No FDM evidence in this seed. The side-mounted wrist flange (mount on the side rather
  than the underside of the wrist) is worth carrying into the brick interface.'
provenance:
  query: tendon-driven wrist
  seed: s149
  source: arxiv
  worker: s149
  batch: 1
---

# Decoupled parallel radiocarpal wrist

Organism: Homo sapiens (human wrist, radiocarpal articulation).

Structure. The human wrist puts its flexion-extension and radial-ulnar deviation axes close to one geometric centre, with the long finger tendons crossing that centre. Ruka-v2 copies it as a passive spherical ball joint that defines the pivot, surrounded by two rectangular parallel linkages, one per axis, whose rotation axes meet at that same point.

Function. Two nearly independent wrist axes let the palm tilt into confined spaces and keep a fingertip or pad normal to a curved surface without recruiting the whole arm. In the printed hands this is what makes cabinet-interior work, thin-object pinches and re-orientation during a grasp possible.

Mechanism. The pivot is decoupled from the actuation: the ball joint carries the reaction loads and fixes the centre of rotation, while each degree of freedom is driven by its own closed linkage chain from a proximal motor, which cuts cross-axis coupling and palm translation. Because the finger tendons pass through a hole in the ball, wrist posture barely changes their effective length. Reported printed ranges are 45 deg flexion and 30 deg extension with 35 deg deviation each way (Ruka-v2) and +/-20 deg deviation with +80/-18 deg flexion-extension in a concentric servo-driven version that demonstrates blackboard wiping.

Scale: organism 35 to 60 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- Full hand incl. 2-DOF decoupled parallel wrist and ball-joint pivot, structural parts 3D printed, filament/resin not stated in the fetched text (only "3D printer" as the single special tool); public print files. Liu et al. 2026

References:
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660
- A Direct Rigid Transmission 2-DoF Wrist Extension for Tendon-Driven Hand (2026), arXiv:2609.22681
- SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel (2026), arXiv:2604.00738
- Periodic Steady-State Control of a Handkerchief-Spinning Task Using a Parallel Anti-Parallelogram Tendon-driven Wrist (2026), arXiv:2604.17863

Notes. Overlaps bricks `wrist` and `dxl_wrist` (both currently seahorse/vertebrate-attributed with no source card): this card gives them an anthropomorphic two-axis geometry with an open-source printed build. It is a kinematic brick, not a compliant one - the pivot is a printed or off-the-shelf ball joint plus linkages, so a template has to span linkage length and pivot height rather than wall thickness. The 2604.17863 reference contributes an alternative geometry for the same job: a parallel anti-parallelogram (crossed four-bar) tendon wrist with 90 deg omnidirectional tilt, low inertia and decoupled roll-pitch sensing - I did not make it a separate card because I found no biological anchor for a crossed four-bar in the texts available. Caveats: Ruka-v2's comparison table lost a column in the HTML-to-text dump, so which degree-of-freedom number is human and which is printed is inferred from its pass marks; CRAFT-Wrist states an initial prototype with no printing process, so it is not print evidence. No FDM evidence in this seed. The side-mounted wrist flange (mount on the side rather than the underside of the wrist) is worth carrying into the brick interface.
