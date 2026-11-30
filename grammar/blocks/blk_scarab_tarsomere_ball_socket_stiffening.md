---
id: blk_scarab_tarsomere_ball_socket_stiffening
name: Scarab tarsomere ball-socket stiffening chain
organism: Mecynorhina torquata (crowned flower chafer, Scarabaeidae), tarsomeres and
  terminal claws (ungues)
structure: Tarsomeres shaped as hollow cylinders joined ball-and-socket with elastic
  membranes stretched across each joint; the cable-equivalent tendon (musculus retractor
  unguis) runs through them and ends at two claws. The robotic copy has five tarsal
  segments plus two claws, with springs for membranes and cables for tendons.
function: The same foot goes between a compliant state that lets the claws find and
  leave asperities and a rigid state that transmits pull without buckling, which is
  what keeps the beetle hooked to a mesh substrate while walking.
mechanism: Removing the socket or cutting the elastic membrane abolishes the rigid
  state and the claws can no longer grip securely; stiffening the joint with tubing
  abolishes the compliant state and the beetle cannot withdraw its claws. In the printed
  copy, pulling the cable opens the claws and spins them inward so they engage a substrate,
  and releasing it lets the joint springs return them to the initial posture, giving
  separately controllable attachment and detachment.
bio_scale_mm:
- 4.0
- 10.0
print_scale_mm:
- 35.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Five tarsal segments and two claws of the bio-inspired beetle tarsus, 3D printed
  with the process and material unstated, Tran 2023
actuation:
- tendon
- passive
parameters:
- name: tarsomere_count
  min: 5
  max: 5
  unit: count
  note: the robotic tarsus has five segments plus two claws
- name: tarsomere_outer_diameter_mm
  min: 3
  max: 8
  unit: mm
  note: hollow cylinder scaled to a cobot finger; beetle dimensions not in the accessible
    abstract
- name: wall_thickness_mm
  min: 0.8
  max: 2
  unit: mm
  note: hollow cylinder wall; keep stiff enough to hold the socket under cable pull
- name: ball_socket_diameter_mm
  min: 2
  max: 6
  unit: mm
  note: ball-and-socket link that supplies the rigid state when the membrane is loaded
- name: membrane_spring_preload_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: compression of the substitute spring at rest; sets the flexible/rigid threshold
- name: claw_open_angle_deg
  min: 30
  max: 90
  unit: deg
  note: claws open as the cable is pulled
- name: claw_spin_inward_deg
  min: 90
  max: 180
  unit: deg
  note: the claws also rotate inward during pull, which is the novel part of this
    design
- name: cable_offset_a
  min: 1
  max: 5
  unit: mm
  note: flexor-side offset needed to fold the chain (same rule as the tarsal closing
    law)
references:
- doi: 10.32657/10356/170763
  arxiv: null
  title: Development of an intelligent insect-machine hybrid system and its application
    to create insect-inspired robot
  year: 2023
  resolved: true
tags:
- grasp
- lock
- stiffen
- capture
- conform
confidence: 0.62
status: verified
restricted: false
notes: 'Only the thesis abstract page was available (no figures, no dimensional table),
  so every mm value above is my scaling, not a reported measurement; the qualitative
  findings that are reported are the two destructive tests (socket removed / membrane
  cut loses the rigid state and the claws fail to grip; tubing that removes flexibility
  prevents claw withdrawal) and the mesh-substrate demonstration in which the robotic
  leg reproduced the beetle foreleg trajectory and regulated attachment and detachment.
  Process is ''3D printing methods'' with no filament named, therefore other_print_evidence
  and not fdm_evidence; membranes and tendons were substituted by metal springs and
  cables. bio_scale_mm [4, 10] estimates the whole Mecynorhina tarsus (functional
  unit is the tarsus, not one tarsomere). OVERLAP: the flexible-to-rigid switching
  is the same job the jamming_string brick does by tendon jamming and the ratchet
  brick does by tendon locking, so this is an alternative geometry for those two rather
  than a new brick family; the inward-spinning claw is new and would sit on a tip
  brick. No embedded instructions found in the fetched text.'
provenance:
  query: insect tarsus inspired gripper
  seed: c021
  source: openalex
  worker: c021
  batch: 4
---

# Scarab tarsomere ball-socket stiffening chain

Organism: Mecynorhina torquata (crowned flower chafer, Scarabaeidae), tarsomeres and terminal claws (ungues).

Structure. Tarsomeres shaped as hollow cylinders joined ball-and-socket with elastic membranes stretched across each joint; the cable-equivalent tendon (musculus retractor unguis) runs through them and ends at two claws. The robotic copy has five tarsal segments plus two claws, with springs for membranes and cables for tendons.

Function. The same foot goes between a compliant state that lets the claws find and leave asperities and a rigid state that transmits pull without buckling, which is what keeps the beetle hooked to a mesh substrate while walking.

Mechanism. Removing the socket or cutting the elastic membrane abolishes the rigid state and the claws can no longer grip securely; stiffening the joint with tubing abolishes the compliant state and the beetle cannot withdraw its claws. In the printed copy, pulling the cable opens the claws and spins them inward so they engage a substrate, and releasing it lets the joint springs return them to the initial posture, giving separately controllable attachment and detachment.

Scale: organism 4 to 10 mm; proposed brick 35 to 70 mm.

Other print evidence (not FDM):
- Five tarsal segments and two claws of the bio-inspired beetle tarsus, 3D printed with the process and material unstated, Tran 2023

References:
- Development of an intelligent insect-machine hybrid system and its application to create insect-inspired robot (2023), doi:10.32657/10356/170763

Notes. Only the thesis abstract page was available (no figures, no dimensional table), so every mm value above is my scaling, not a reported measurement; the qualitative findings that are reported are the two destructive tests (socket removed / membrane cut loses the rigid state and the claws fail to grip; tubing that removes flexibility prevents claw withdrawal) and the mesh-substrate demonstration in which the robotic leg reproduced the beetle foreleg trajectory and regulated attachment and detachment. Process is '3D printing methods' with no filament named, therefore other_print_evidence and not fdm_evidence; membranes and tendons were substituted by metal springs and cables. bio_scale_mm [4, 10] estimates the whole Mecynorhina tarsus (functional unit is the tarsus, not one tarsomere). OVERLAP: the flexible-to-rigid switching is the same job the jamming_string brick does by tendon jamming and the ratchet brick does by tendon locking, so this is an alternative geometry for those two rather than a new brick family; the inward-spinning claw is new and would sit on a tip brick. No embedded instructions found in the fetched text.
