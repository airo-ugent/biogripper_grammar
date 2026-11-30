---
id: blk_carpal_tunnel_sheath_across_a_moving
name: Carpal-tunnel sheath across a moving wrist
organism: 'Homo sapiens (human carpus: flexor retinaculum roofed over the carpal tunnel)'
structure: A tough non-stretchy band roofs a bony canal on the palmar side of the
  wrist, and all the digital flexor tendons pass through that canal on their way from
  forearm muscle to fingertip. The printed counterpart is a bore through a two-axis
  wrist joint holding a liner tube that is clamped at both ends of the rotating segment.
function: In the hand it keeps the tendons hugging the joint centres instead of bowstringing
  away from them, and lets the wrist turn without lengthening or taking up the finger
  cords. The printed version decouples finger and wrist actuation, so the wrist can
  reorient the grasp without opening or closing the fingers and without dragging the
  motors along with it.
mechanism: Because the liner is constrained at both ends, the tendon's working length
  is measured between the liner exits rather than between servo and fingertip, so
  the joint can bend the liner without changing its length and without changing tendon
  tension. A low-friction liner keeps the sliding loss small enough for a servo to
  feel it. The cords then run out to servos parked proximally, which keeps the distal
  structure light and compact.
bio_scale_mm:
- 159.0
- 205.0
print_scale_mm:
- 41.0
- 70.0
fdm_evidence:
- wrist block, palm and finger phalanges in PLA on a standard FDM printer, with the
  sheath bore in the wrist, Merritt et al. 2026
other_print_evidence:
- small pegged phalanx covers in resin on an SLA printer (pegs snapped when FDM-printed),
  Merritt et al. 2026
- PTFE tubing used as the tendon liner through the bore (not printed), Merritt et
  al. 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: offset between the two wrist rotation axes
  min: 34
  max: 34
  unit: mm
  note: DH offset of the ulnar/radial joint; unit stripped in the extracted text,
    mm inferred from the human-scale drawing
- name: offset from wrist flexion axis to palm centre
  min: 48
  max: 48
  unit: mm
  note: keeps the finger cords clear of the axis they cross
- name: wrist envelope
  min: 41
  max: 69.3
  unit: mm
  note: depth 41, height 54.5, width 69.3 as printed
- name: joint bearing size
  min: 8
  max: 16
  unit: mm
  note: 8 mm bore / 16 mm OD bearings on 8 mm aluminium axles, one joint per axis
- name: liner bore over tendon
  min: null
  max: null
  unit: mm
  note: source names PTFE tubing but no diameters; sweep bore against nylon thread
    diameter, this is the loss budget of the brick
- name: cam radius to spool radius ratio
  min: 1
  max: 1
  unit: ratio
  note: both constant-radius, which is what makes servo angle map linearly onto joint
    angle
- name: servo torque at supply voltage
  min: 19.5
  max: 19.5
  unit: null
  note: 19.5 at 7.4 V from a daisy-chained Feetech STS3215 bus servo; the torque unit
    string was lost in extraction
- name: cords sharing one spool
  min: 5
  max: 5
  unit: count
  note: all flexor cords on one spool and all extensor cords on another, so 2 servos
    drive 15 finger DoFs
references:
- doi: 10.1109/icra57385.2026.11697200
  arxiv: '2604.00738'
  title: 'SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand
    with Integrated Wrist and Carpal Tunnel'
  year: 2026
  resolved: true
tags:
- reach
- grasp
- clean
confidence: 0.8
status: merged
restricted: false
notes: 'Overlaps blk_carpal_tunnel_retinacular_restraint, blk_carpal_tunnel_tendon_guide,
  blk_carpal_tunnel_shared_flexor_tendon and blk_split_tendon_chiasma_with_shared_sheath;
  the additive part is the DECOUPLING function across an actively rotated joint (a
  Bowden liner fixed at both ends so joint motion does not load the finger cords),
  plus a fully PLA-FDM-printed two-axis wrist and the joint offsets above. Also a
  hard-data argument for proximal DoFs: with the wrist actuated, cube stacking and
  in-plane disc rotation took less time and less arm joint travel, and some pick-and-place
  became possible that was impossible without it. Tension against decision D7 (joint-level
  direct drive, see the dxl_joint brick): this card is the remote-actuation case,
  and blk_forearm_mounted_actuators_with_belt_routing already carries the belt variant,
  so the sheath-through-wrist geometry is the new bit, not the remote mounting. The
  source also replaced knotted cord ends with an M2 bolt plus two washers so cords
  on a shared spool can be tensioned equally - a plain printed tension clamp, already
  close to blk_ratcheting_tendon_tensioning_spool. Akyurek et al. 2014 built a mirror-symmetric
  ambidextrous 13-DoF hand (18 pneumatic muscles) so one printed part set serves left
  or right, but that hit carries no DOI or arXiv id so it is not cited here; worth
  a follow-up fetch if chirality-free bricks matter.'
provenance:
  query: low-cost anthropomorphic hand servo 3D printed
  seed: v046
  source: openalex
  worker: v046
  batch: 2
---

# Carpal-tunnel sheath across a moving wrist

Organism: Homo sapiens (human carpus: flexor retinaculum roofed over the carpal tunnel).

Structure. A tough non-stretchy band roofs a bony canal on the palmar side of the wrist, and all the digital flexor tendons pass through that canal on their way from forearm muscle to fingertip. The printed counterpart is a bore through a two-axis wrist joint holding a liner tube that is clamped at both ends of the rotating segment.

Function. In the hand it keeps the tendons hugging the joint centres instead of bowstringing away from them, and lets the wrist turn without lengthening or taking up the finger cords. The printed version decouples finger and wrist actuation, so the wrist can reorient the grasp without opening or closing the fingers and without dragging the motors along with it.

Mechanism. Because the liner is constrained at both ends, the tendon's working length is measured between the liner exits rather than between servo and fingertip, so the joint can bend the liner without changing its length and without changing tendon tension. A low-friction liner keeps the sliding loss small enough for a servo to feel it. The cords then run out to servos parked proximally, which keeps the distal structure light and compact.

Scale: organism 159 to 205 mm; proposed brick 41 to 70 mm.

FDM evidence:
- wrist block, palm and finger phalanges in PLA on a standard FDM printer, with the sheath bore in the wrist, Merritt et al. 2026

Other print evidence (not FDM):
- small pegged phalanx covers in resin on an SLA printer (pegs snapped when FDM-printed), Merritt et al. 2026
- PTFE tubing used as the tendon liner through the bore (not printed), Merritt et al. 2026

References:
- SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel (2026), doi:10.1109/icra57385.2026.11697200

Notes. Overlaps blk_carpal_tunnel_retinacular_restraint, blk_carpal_tunnel_tendon_guide, blk_carpal_tunnel_shared_flexor_tendon and blk_split_tendon_chiasma_with_shared_sheath; the additive part is the DECOUPLING function across an actively rotated joint (a Bowden liner fixed at both ends so joint motion does not load the finger cords), plus a fully PLA-FDM-printed two-axis wrist and the joint offsets above. Also a hard-data argument for proximal DoFs: with the wrist actuated, cube stacking and in-plane disc rotation took less time and less arm joint travel, and some pick-and-place became possible that was impossible without it. Tension against decision D7 (joint-level direct drive, see the dxl_joint brick): this card is the remote-actuation case, and blk_forearm_mounted_actuators_with_belt_routing already carries the belt variant, so the sheath-through-wrist geometry is the new bit, not the remote mounting. The source also replaced knotted cord ends with an M2 bolt plus two washers so cords on a shared spool can be tensioned equally - a plain printed tension clamp, already close to blk_ratcheting_tendon_tensioning_spool. Akyurek et al. 2014 built a mirror-symmetric ambidextrous 13-DoF hand (18 pneumatic muscles) so one printed part set serves left or right, but that hit carries no DOI or arXiv id so it is not cited here; worth a follow-up fetch if chirality-free bricks matter.
