---
id: blk_ball_and_socket_chameleon_climbing_wrist
name: Ball-and-socket chameleon climbing wrist
organism: Chamaeleonidae (chameleons), wrist and ankle (mesopodial skeleton); compared
  across 8 of the 12 extant genera
structure: The many small carpals and tarsals of a generalised lizard are reduced
  to a few enlarged elements that articulate with the forearm as a ball-and-socket;
  phylogenetically derived chameleons carry about twice the recognised element count
  of the basal ones, and the clade has no astragalus-calcaneum complex.
function: It turns and bends the gripping clamp independently of the limb, so the
  foot can be laid square onto an oblique or twisting perch without breaking contact.
mechanism: Fewer and larger bones give one strong spherical condyle that can be loaded
  in any direction while the animal hangs on it, instead of a stack of small joints
  that would each carry a bending moment. Each additional element in the derived condition
  adds its own small arc of flexion, so total wrist rotation is assembled segment
  by segment, which is why element count tracks climbing ability rather than body
  plan tidiness.
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: mesopodial element count
  min: 1
  max: 8
  unit: count
  note: derived chameleons show about twice the count of basal ones (Diaz and Trainor
    2015); printed either as one ball or as a short chain of discs
- name: ball diameter
  min: 6
  max: 25
  unit: mm
  note: proposed, scaled to the finger root it carries
- name: socket coverage angle
  min: 120
  max: 240
  unit: deg
  note: proposed; above 180 deg the socket form-closes against pull-out under body
    mass
- name: free rotation about the perch axis
  min: 30
  max: 180
  unit: deg
  note: functional target from the source statement that the joint allows greater
    rotation of the wrist and ankle while climbing
- name: socket wall thickness
  min: 1
  max: 4
  unit: mm
  note: proposed for TPU or PETG
- name: disc thickness in a segmented build-up
  min: 2
  max: 6
  unit: mm
  note: proposed
references:
- doi: 10.1186/s12862-015-0464-4
  arxiv: null
  title: Hand/foot splitting and the 're-evolution' of mesopodial skeletal elements
    during the evolution and radiation of chameleons
  year: 2015
  resolved: true
tags:
- grasp
- conform
- lock
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: the dxl_wrist and wrist families already hold blk_narrow_corridor_ball_and_socket_tendon_wrist
  (an engineering spherical joint, no organism) and blk_ball_and_socket_digit_root_for_borehole
  (Daubentonia madagascariensis), plus blk_carpal_tunnel_sheath_across_a_moving. The
  distinct content of this card is zoological grounding for a spherical joint placed
  at the autopodium/forearm boundary, and one design rule the engineering bricks do
  not carry: total flexion arc is bought by adding small elements in series, at the
  cost of load path strength, so the template should sweep element count as a real
  parameter. Element counts are not given as absolute numbers in the text I read,
  only the doubling, so the 1 to 8 span is a proposal. Sizes estimated; no print in
  the seed.'
provenance:
  query: chameleon foot grasping
  seed: b027
  source: openalex
  worker: b027
  batch: 3
---

# Ball-and-socket chameleon climbing wrist

Organism: Chamaeleonidae (chameleons), wrist and ankle (mesopodial skeleton); compared across 8 of the 12 extant genera.

Structure. The many small carpals and tarsals of a generalised lizard are reduced to a few enlarged elements that articulate with the forearm as a ball-and-socket; phylogenetically derived chameleons carry about twice the recognised element count of the basal ones, and the clade has no astragalus-calcaneum complex.

Function. It turns and bends the gripping clamp independently of the limb, so the foot can be laid square onto an oblique or twisting perch without breaking contact.

Mechanism. Fewer and larger bones give one strong spherical condyle that can be loaded in any direction while the animal hangs on it, instead of a stack of small joints that would each carry a bending moment. Each additional element in the derived condition adds its own small arc of flexion, so total wrist rotation is assembled segment by segment, which is why element count tracks climbing ability rather than body plan tidiness.

Scale: organism 2 to 10 mm; proposed brick 15 to 45 mm.

References:
- Hand/foot splitting and the 're-evolution' of mesopodial skeletal elements during the evolution and radiation of chameleons (2015), doi:10.1186/s12862-015-0464-4

Notes. OVERLAP: the dxl_wrist and wrist families already hold blk_narrow_corridor_ball_and_socket_tendon_wrist (an engineering spherical joint, no organism) and blk_ball_and_socket_digit_root_for_borehole (Daubentonia madagascariensis), plus blk_carpal_tunnel_sheath_across_a_moving. The distinct content of this card is zoological grounding for a spherical joint placed at the autopodium/forearm boundary, and one design rule the engineering bricks do not carry: total flexion arc is bought by adding small elements in series, at the cost of load path strength, so the template should sweep element count as a real parameter. Element counts are not given as absolute numbers in the text I read, only the doubling, so the 1 to 8 span is a proposal. Sizes estimated; no print in the seed.
