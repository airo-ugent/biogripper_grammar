---
id: blk_beetle_tarsus_ball_and_socket_chain
name: Beetle tarsus ball-and-socket chain
organism: Mecynorhina torquata (groove-headed flower beetle, Scarabaeidae), foreleg
  tarsus of five tarsomeres
structure: Five hollow, cylinder-like tarsomeres in a row, each seating on the next
  as a ball in a socket, with stiff dorsal cuticle and a stretchable elastic membrane
  along the underside. One thin tendon runs the length of the chain from the tibia,
  and the articulations are arranged so the unloaded chain curls downwards.
function: 'It lets the beetle walk on compliant or deeply perforated ground such as
  mesh: the chain bends so the claws can dip into a depression and be dragged back
  out without blocking the swing phase. When the animal pulls its single tendon the
  same chain bends inward and stiffens so the claws can push and hook against the
  substrate.'
mechanism: 'Tension in the single tendon closes the pre-angled ball-and-socket joints,
  so one input both curls the chain inward and pre-compresses it into a rigid column.
  The ventral membrane stretches during that pull and recoils passively to straighten
  the chain again for swing phase. Both states are needed: cutting the socket and
  membrane under one tarsomere stopped the claws attaching securely to the mesh, while
  wrapping the whole tarsus in heat-shrink tubing left the beetle struggling to draw
  its claws out of the same mesh.'
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Five-segment tarsal chain with ball-and-socket joints, string tendon and steel compression
  springs, printed in ABS on an ANYCUBIC Photon Mono (resin MSLA) printer and cable-driven
  by an AX12A servo, Tran-Ngoc 2022
actuation:
- tendon
- passive
- servo
parameters:
- name: tarsomere_count
  min: 5
  max: 5
  unit: count
  note: foreleg tarsus of M. torquata has five tarsomeres; the printed chain copies
    them one-to-one
- name: chain_bend_deg
  min: 27.7
  max: 55.7
  unit: deg
  note: 'claw-to-tibia bending angle during walking: 27.7 +/- 5.4 deg on a solid Styrofoam
    board vs 55.7 +/- 4.4 deg on 2 mm mesh (p = 9.04E-06, n = 5, df = 8)'
- name: step_cycle_ms
  min: 406.6
  max: 446.1
  unit: ms
  note: 'grip release, swing and touchdown: 406.6 +/- 67.8 ms on solid ground vs 446.1
    +/- 50.5 ms on mesh, about 10 percent longer but not significant (p = 0.1631)'
- name: ventral_spring_rate
  min: 0.54
  max: 0.54
  unit: N/mm
  note: steel alloy compression spring used as the elastic ventral membrane analogue
- name: ventral_spring_od
  min: 4.5
  max: 4.5
  unit: mm
  note: outer diameter of those return springs (robot scale)
- name: joint_preangle_deg
  min: null
  max: null
  unit: deg
  note: articulations are arranged so the chain bends downwards; the numeric pre-angle
    is not given
- name: scale_up_factor
  min: 8
  max: 8
  unit: x
  note: beetle tibia-tarsus walking trajectory scaled up eight times to fit the robot
    leg
- name: substrate_gap_mm
  min: 2
  max: 25
  unit: mm
  note: 2 mm hexagonal polyester mesh for the beetle, 25 mm nylon square mesh for
    the printed tarsus; sets the depression the chain must flex into
references:
- doi: 10.1088/1748-3190/ac78b5
  arxiv: '2203.10918'
  title: A robotic leg inspired from an insect leg
  year: 2022
  resolved: true
tags:
- grasp
- conform
- stiffen
- lock
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Overlaps the flexure brick (blk_insect_tarsus_pad_finger_chain, blk_print_in_place_notched_tarsal_chain)
  and the tension-stiffening idea in jamming_string. What this source adds is the
  measured trade-off and its lesion evidence: bending 55.7 +/- 4.4 deg on mesh vs
  27.7 +/- 5.4 deg on solid ground; release-swing-touchdown cycle 446.1 +/- 50.5 ms
  vs 406.6 +/- 67.8 ms; return spring 0.54 N/mm, 4.5 mm outer diameter; 5 tarsomeres;
  chain scaled x8. Cutting one joint''s socket plus membrane abolished secure attachment,
  and a 2 mm heat-shrink tube (shrunk with a ~150 C iron over ~20 s, shrink temperature
  ~90 C) that rigidified the tarsus made claw withdrawal hard, so a printed template
  must span both a soft and a tension-stiffened state, not one. bio_scale_mm is partly
  inferred: the source reports no tarsus length, only 2 mm tubing diameter wrapping
  the tarsus and a 50-70 mm male body, so 2 mm is the reported width and 12 mm an
  upper estimate for the five-segment chain; print_scale_mm 60-110 mm follows the
  paper''s own x8 scale-up (spring 4.5 mm, rod 5 mm, 25 mm mesh). Process caveat per
  the brief: the printed build is ABS on an ANYCUBIC Photon Mono, a resin MSLA machine,
  so it is recorded in other_print_evidence and fdm_evidence is empty - this class
  is gated on FDM evidence and this seed does not supply it. Full text stored here
  is only the first 20k characters and stops mid-sentence in section 3.2.'
provenance:
  query: insect-inspired claw
  seed: c025
  source: arxiv
  worker: c025
  batch: 4
---

# Beetle tarsus ball-and-socket chain

Organism: Mecynorhina torquata (groove-headed flower beetle, Scarabaeidae), foreleg tarsus of five tarsomeres.

Structure. Five hollow, cylinder-like tarsomeres in a row, each seating on the next as a ball in a socket, with stiff dorsal cuticle and a stretchable elastic membrane along the underside. One thin tendon runs the length of the chain from the tibia, and the articulations are arranged so the unloaded chain curls downwards.

Function. It lets the beetle walk on compliant or deeply perforated ground such as mesh: the chain bends so the claws can dip into a depression and be dragged back out without blocking the swing phase. When the animal pulls its single tendon the same chain bends inward and stiffens so the claws can push and hook against the substrate.

Mechanism. Tension in the single tendon closes the pre-angled ball-and-socket joints, so one input both curls the chain inward and pre-compresses it into a rigid column. The ventral membrane stretches during that pull and recoils passively to straighten the chain again for swing phase. Both states are needed: cutting the socket and membrane under one tarsomere stopped the claws attaching securely to the mesh, while wrapping the whole tarsus in heat-shrink tubing left the beetle struggling to draw its claws out of the same mesh.

Scale: organism 2 to 12 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Five-segment tarsal chain with ball-and-socket joints, string tendon and steel compression springs, printed in ABS on an ANYCUBIC Photon Mono (resin MSLA) printer and cable-driven by an AX12A servo, Tran-Ngoc 2022

References:
- A robotic leg inspired from an insect leg (2022), doi:10.1088/1748-3190/ac78b5

Notes. Overlaps the flexure brick (blk_insect_tarsus_pad_finger_chain, blk_print_in_place_notched_tarsal_chain) and the tension-stiffening idea in jamming_string. What this source adds is the measured trade-off and its lesion evidence: bending 55.7 +/- 4.4 deg on mesh vs 27.7 +/- 5.4 deg on solid ground; release-swing-touchdown cycle 446.1 +/- 50.5 ms vs 406.6 +/- 67.8 ms; return spring 0.54 N/mm, 4.5 mm outer diameter; 5 tarsomeres; chain scaled x8. Cutting one joint's socket plus membrane abolished secure attachment, and a 2 mm heat-shrink tube (shrunk with a ~150 C iron over ~20 s, shrink temperature ~90 C) that rigidified the tarsus made claw withdrawal hard, so a printed template must span both a soft and a tension-stiffened state, not one. bio_scale_mm is partly inferred: the source reports no tarsus length, only 2 mm tubing diameter wrapping the tarsus and a 50-70 mm male body, so 2 mm is the reported width and 12 mm an upper estimate for the five-segment chain; print_scale_mm 60-110 mm follows the paper's own x8 scale-up (spring 4.5 mm, rod 5 mm, 25 mm mesh). Process caveat per the brief: the printed build is ABS on an ANYCUBIC Photon Mono, a resin MSLA machine, so it is recorded in other_print_evidence and fdm_evidence is empty - this class is gated on FDM evidence and this seed does not supply it. Full text stored here is only the first 20k characters and stops mid-sentence in section 3.2.
