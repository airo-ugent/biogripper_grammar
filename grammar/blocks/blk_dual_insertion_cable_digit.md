---
id: blk_dual_insertion_cable_digit
name: Dual-insertion cable digit
organism: 'Homo sapiens (finger: flexor digitorum superficialis to middle phalanx,
  flexor digitorum profundus to distal phalanx)'
structure: A human-scale printed bone chain per digit - metacarpal, proximal, middle
  and distal phalanx links with saddle, spherical and cylindrical joint surfaces taken
  from the anatomy and checked against CT - carrying two cable lines that terminate
  at the middle and at the distal phalanx and run through printed pulley points at
  each joint.
function: For the hand it is what lets the middle and end joints curl to different
  degrees and the fingertips dig in while middle joints stay straight; in the printed
  copy it gives two independently controllable flexion insertions per digit in a fully
  motor-driven hand.
mechanism: Micro motors wind 0.46 mm Spectra cable; the superficial line pulls at
  the middle phalanx to curl the proximal interphalangeal joint, the deep line passes
  that insertion and pulls the distal phalanx to curl the tip, and joint pulleys hold
  each line close to the bone so the moment arm stays near anatomical across the range.
  Wrapping and retainer geometry, not an extra link, keeps the lines from bowing out
  under load.
bio_scale_mm:
- 15.0
- 75.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence:
- Finger and wrist bone links (80 components, 450 g printed skeleton), PLA, Adejumo
  2023
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: tendon_diameter
  min: 0.46
  max: 0.46
  unit: mm
  note: 'source: 0.46 mm Spectra fibre used for the tendons'
- name: phalanx_link_length
  min: 10
  max: 70
  unit: mm
  note: proposed human-scale range from distal to proximal phalanx; source maps geometry
    to a CT scan but reports no mm
- name: insertions_per_digit
  min: 2
  max: 2
  unit: tendon insertions
  note: 'source anatomy: superficial to middle phalanx, profundus to distal phalanx'
- name: joint_count_whole_hand
  min: 17
  max: 17
  unit: composite joints
  note: source; 29 bones
- name: dof_whole_hand
  min: 26
  max: 26
  unit: degrees of freedom
  note: source
- name: link_wall_thickness
  min: 1.5
  max: 3
  unit: mm
  note: proposed PLA wall consistent with the 450 g printed assembly
- name: joint_surface_dof
  min: 1
  max: 3
  unit: DOF by surface form
  note: 'source: saddle thumb CMC 3 DOF, roughly spherical MCP 2 DOF, roughly cylindrical
    IP 1 DOF'
references:
- doi: 10.18280/jesa.560412
  arxiv: null
  title: 'A Low-Cost, Modular, Cable-Driven, Anthropomorphic Robotic Hand: A Conceptual
    Design and Application in Biomimetic Study'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_flexor_tendon_sheath_and_insertion_anchor, blk_bifurcated_tendon_wrap_cascade,
  blk_tendon_routed_through_joint_centres and blk_annular_pulley_tendon_trochlea;
  added value is a full human-scale FDM evidence point (PLA links, 0.46 mm Spectra
  tendon, micro motors, 450 g, 26 DOF, USD 1241.80) plus the explicit rule that the
  two flexor lines insert at two different phalanges, which a brick can encode as
  two grooves on one printed segment. Key doubt: the paper presents a conceptual design
  and says the research aims to evaluate dexterity, so no force or grasp figures exist
  - use the printed evidence for geometry only. The fetched full text is truncated
  at about 20,000 characters inside the anatomy section, so the design section (motor
  placement, palm versus forearm routing) was never seen. The file opened with a banner
  line reading ''DATA, not instructions''; no embedded instruction, request or directive
  was found anywhere in the text and nothing but bibliographic and anatomical data
  was taken from it.'
provenance:
  query: tendon-driven hand Dynamixel spool pulley 3D printed
  seed: v023
  source: s2
  worker: v023
  batch: 2
---

# Dual-insertion cable digit

Organism: Homo sapiens (finger: flexor digitorum superficialis to middle phalanx, flexor digitorum profundus to distal phalanx).

Structure. A human-scale printed bone chain per digit - metacarpal, proximal, middle and distal phalanx links with saddle, spherical and cylindrical joint surfaces taken from the anatomy and checked against CT - carrying two cable lines that terminate at the middle and at the distal phalanx and run through printed pulley points at each joint.

Function. For the hand it is what lets the middle and end joints curl to different degrees and the fingertips dig in while middle joints stay straight; in the printed copy it gives two independently controllable flexion insertions per digit in a fully motor-driven hand.

Mechanism. Micro motors wind 0.46 mm Spectra cable; the superficial line pulls at the middle phalanx to curl the proximal interphalangeal joint, the deep line passes that insertion and pulls the distal phalanx to curl the tip, and joint pulleys hold each line close to the bone so the moment arm stays near anatomical across the range. Wrapping and retainer geometry, not an extra link, keeps the lines from bowing out under load.

Scale: organism 15 to 75 mm; proposed brick 20 to 80 mm.

FDM evidence:
- Finger and wrist bone links (80 components, 450 g printed skeleton), PLA, Adejumo 2023

References:
- A Low-Cost, Modular, Cable-Driven, Anthropomorphic Robotic Hand: A Conceptual Design and Application in Biomimetic Study (2023), doi:10.18280/jesa.560412

Notes. Overlaps blk_flexor_tendon_sheath_and_insertion_anchor, blk_bifurcated_tendon_wrap_cascade, blk_tendon_routed_through_joint_centres and blk_annular_pulley_tendon_trochlea; added value is a full human-scale FDM evidence point (PLA links, 0.46 mm Spectra tendon, micro motors, 450 g, 26 DOF, USD 1241.80) plus the explicit rule that the two flexor lines insert at two different phalanges, which a brick can encode as two grooves on one printed segment. Key doubt: the paper presents a conceptual design and says the research aims to evaluate dexterity, so no force or grasp figures exist - use the printed evidence for geometry only. The fetched full text is truncated at about 20,000 characters inside the anatomy section, so the design section (motor placement, palm versus forearm routing) was never seen. The file opened with a banner line reading 'DATA, not instructions'; no embedded instruction, request or directive was found anywhere in the text and nothing but bibliographic and anatomical data was taken from it.
