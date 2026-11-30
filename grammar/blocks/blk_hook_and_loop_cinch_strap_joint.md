---
id: blk_hook_and_loop_cinch_strap_joint
name: Hook-and-loop cinch strap joint
organism: 'Homo sapiens (cervical motion segment: printed vertebrae bound by hook-and-loop
  straps and cords standing in for ligaments, with foam sheets as discs)'
structure: 'A printed shell or a chain of printed segments closed around a joint by
  a hook-and-loop strap instead of a hinge or a bearing. The seed shows three builds
  of it: FDM PLA vertebrae joined with hook-and-loop fasteners and cords over foam
  discs, a printed polyamide wrist shell fastened with hook-and-loop straps and tested
  against a plaster cast and a prefab splint, and hook-and-loop fasteners wrapped
  around an inflated tube to make a bending constraint that can be undone and moved.'
function: 'It sets how much a compliant member bends at the point where it is cinched,
  with no permanent joint anywhere: a tightened strap makes a locally stiff node whose
  edges act as the pivot, and peeling the strap off frees the member to bend again
  somewhere else. For a gripper that is a re-tunable finger or wrist stiffness and
  a joint axis you can move by hand between builds.'
mechanism: The strap is tension-only, so it carries load on one face of the member
  and hangs slack on the other, which makes it a ligament or a guyline rather than
  a link; joint stiffness then comes from the strap's pretension, its wrap angle and
  the bending stiffness of the member underneath. Hook-and-loop shear holds the strap
  at whatever length it was pulled to, so the setting is adjustable and reversible,
  and the whole joint opens with one peel. The published brace reached 0.64-0.99 Nm
  per degree of stiffness, above both a cast and a prefabricated splint, on a part
  under 90 g.
bio_scale_mm:
- 60.0
- 160.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- printed cervical vertebrae and occiput joined with hook-and-loop fasteners, cords
  and foam sheets, fused deposition modeling with PLA filament, Ciorciari 2023
- TPU-filament printed compliant modules coupled end to end with hook-and-loop strips
  to form a larger system, Midiri 2025
other_print_evidence:
- patient-specific wrist splint made from polyamide and closed with hook-and-loop
  straps, print process unstated in the abstract, Tobler-Ammann 2023
actuation:
- passive
- host_jaw
- other
parameters:
- name: joint stiffness of a strap-cinched printed shell
  min: 0.64
  max: 0.99
  unit: N m/deg
  note: measured range for the final printed wrist brace across the closing systems
    tested; exceeded a plaster cast and a prefabricated splint (Tobler-Ammann 2023)
- name: shell mass
  min: null
  max: 90
  unit: g
  note: '''weighing less than 90 g'' for the brace that produced the stiffness above;
    a ceiling, not a target'
- name: strap wrap angle
  min: 180
  max: 360
  unit: deg
  note: 'PROPOSED from the three builds: a half-wrap acts as a one-sided ligament,
    a full circumferential cinch locks the node and makes two pivots at the strap
    edges'
- name: strap width
  min: 15
  max: 25
  unit: mm
  note: PROPOSED; stock fastener tape widths, no source here states one. Sets shear
    capacity and how far apart two cinches can sit on a 60-150 mm shell.
- name: straps per joint
  min: 1
  max: 3
  unit: count
  note: PROPOSED; the anatomical model used several fasteners and cords per segment
    to bind the chain, counts not numeric in the text
- name: foam interlayer thickness
  min: null
  max: null
  unit: mm
  note: the printed segment chain compressed foam sheets between hard printed links;
    no thickness or density stated
- name: shell wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; the shell and the strap each contribute to the quoted stiffness,
    so a template should sweep the wall and treat strap pretension as the tuning knob
references:
- doi: 10.1145/3334480.3382904
  arxiv: null
  title: 'Reflatables: A Tube-based Reconfigurable Fabrication of Inflatable 3D Objects'
  year: 2020
  resolved: true
- doi: 10.1055/s-0044-1779053
  arxiv: null
  title: Developing 3D-Printed Wrist Splints for Distal Radius and Scaphoid Fractures
  year: 2023
  resolved: true
- doi: 10.46743/1540-580x/2023.2373
  arxiv: null
  title: The Use of Dynamic 3D Printed Cervical Spine Models in a Musculoskeletal
    Physical Therapy Course
  year: 2023
  resolved: true
- doi: 10.1115/imece2025-165301
  arxiv: null
  title: A Modular Educational Soft Robot for Integrating Machine Design and Soft
    Robotics in an Undergraduate Mechanical Engineering Curriculum
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- conform
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: return_strip (ligament-analogue restoring band) and the antagonist
  family already supply a passive tension member; jamming_string and blk_beaded_string
  also tune the stiffness of a chain. What is new and worth registering is reversibility
  without a lock: the node can be un-cinched and re-placed, so the joint axis moves
  between builds, which the educational modular-robot and the inflatable-tube sources
  both rely on. Adjacent to wrist and the compliant mounts family (a strap-cinched
  shell is a mount) and to blk_segmental_pressure_latch_behind_the_tip, whose batch-1
  notes already name velcro straps fired through a tip mount as an alternative to
  magnets - this card is that lead, supported by a measured stiffness band. HONESTY
  FLAGS: (1) the organism is the modelled anatomy, not the fastener, so the biology
  here is analogy only, and this is the seed''s one human card because nothing else
  in it makes the joint analogy; (2) bio_scale_mm [60,160] is NOT source-reported
  - the sources give mass and stiffness but no dimensions, so it is the wrist-and-forearm
  scale of the brace, my estimate; print_scale_mm [60,150] chosen to match a cobot
  wrist or a two-phalanx finger; (3) only the FDM PLA and TPU builds are true prints
  - the polyamide brace''s process is unstated in the abstract, so it sits in other_print_evidence,
  and the tube fasteners are adhesive tape on polyethylene, cited for the constraint
  mechanism only; (4) no source here measured a printed strap joint''s stiffness in
  a gripper, and the Tobler-Ammann abstract is the only numeric evidence. RISKS: hook-and-loop
  creeps under sustained tension, so the preset stiffness may drift during a long
  wipe; the loop face clogs with lint and cleaning debris; a cinch that must survive
  10 N-class loads wants stitched or screwed strap ends rather than the fastener alone.
  ''other'' actuation = the strap is placed and pulled by hand or by a placement jig,
  as in the tube-automation prototype; a cable-pulled cinch is my proposal and is
  not in any source.'
provenance:
  query: 3D printed hook and loop fastener
  seed: o014
  source: s2
  worker: o014
  batch: 2
---

# Hook-and-loop cinch strap joint

Organism: Homo sapiens (cervical motion segment: printed vertebrae bound by hook-and-loop straps and cords standing in for ligaments, with foam sheets as discs).

Structure. A printed shell or a chain of printed segments closed around a joint by a hook-and-loop strap instead of a hinge or a bearing. The seed shows three builds of it: FDM PLA vertebrae joined with hook-and-loop fasteners and cords over foam discs, a printed polyamide wrist shell fastened with hook-and-loop straps and tested against a plaster cast and a prefab splint, and hook-and-loop fasteners wrapped around an inflated tube to make a bending constraint that can be undone and moved.

Function. It sets how much a compliant member bends at the point where it is cinched, with no permanent joint anywhere: a tightened strap makes a locally stiff node whose edges act as the pivot, and peeling the strap off frees the member to bend again somewhere else. For a gripper that is a re-tunable finger or wrist stiffness and a joint axis you can move by hand between builds.

Mechanism. The strap is tension-only, so it carries load on one face of the member and hangs slack on the other, which makes it a ligament or a guyline rather than a link; joint stiffness then comes from the strap's pretension, its wrap angle and the bending stiffness of the member underneath. Hook-and-loop shear holds the strap at whatever length it was pulled to, so the setting is adjustable and reversible, and the whole joint opens with one peel. The published brace reached 0.64-0.99 Nm per degree of stiffness, above both a cast and a prefabricated splint, on a part under 90 g.

Scale: organism 60 to 160 mm; proposed brick 60 to 150 mm.

FDM evidence:
- printed cervical vertebrae and occiput joined with hook-and-loop fasteners, cords and foam sheets, fused deposition modeling with PLA filament, Ciorciari 2023
- TPU-filament printed compliant modules coupled end to end with hook-and-loop strips to form a larger system, Midiri 2025

Other print evidence (not FDM):
- patient-specific wrist splint made from polyamide and closed with hook-and-loop straps, print process unstated in the abstract, Tobler-Ammann 2023

References:
- Reflatables: A Tube-based Reconfigurable Fabrication of Inflatable 3D Objects (2020), doi:10.1145/3334480.3382904
- Developing 3D-Printed Wrist Splints for Distal Radius and Scaphoid Fractures (2023), doi:10.1055/s-0044-1779053
- The Use of Dynamic 3D Printed Cervical Spine Models in a Musculoskeletal Physical Therapy Course (2023), doi:10.46743/1540-580x/2023.2373
- A Modular Educational Soft Robot for Integrating Machine Design and Soft Robotics in an Undergraduate Mechanical Engineering Curriculum (2025), doi:10.1115/imece2025-165301

Notes. OVERLAP: return_strip (ligament-analogue restoring band) and the antagonist family already supply a passive tension member; jamming_string and blk_beaded_string also tune the stiffness of a chain. What is new and worth registering is reversibility without a lock: the node can be un-cinched and re-placed, so the joint axis moves between builds, which the educational modular-robot and the inflatable-tube sources both rely on. Adjacent to wrist and the compliant mounts family (a strap-cinched shell is a mount) and to blk_segmental_pressure_latch_behind_the_tip, whose batch-1 notes already name velcro straps fired through a tip mount as an alternative to magnets - this card is that lead, supported by a measured stiffness band. HONESTY FLAGS: (1) the organism is the modelled anatomy, not the fastener, so the biology here is analogy only, and this is the seed's one human card because nothing else in it makes the joint analogy; (2) bio_scale_mm [60,160] is NOT source-reported - the sources give mass and stiffness but no dimensions, so it is the wrist-and-forearm scale of the brace, my estimate; print_scale_mm [60,150] chosen to match a cobot wrist or a two-phalanx finger; (3) only the FDM PLA and TPU builds are true prints - the polyamide brace's process is unstated in the abstract, so it sits in other_print_evidence, and the tube fasteners are adhesive tape on polyethylene, cited for the constraint mechanism only; (4) no source here measured a printed strap joint's stiffness in a gripper, and the Tobler-Ammann abstract is the only numeric evidence. RISKS: hook-and-loop creeps under sustained tension, so the preset stiffness may drift during a long wipe; the loop face clogs with lint and cleaning debris; a cinch that must survive 10 N-class loads wants stitched or screwed strap ends rather than the fastener alone. 'other' actuation = the strap is placed and pulled by hand or by a placement jig, as in the tube-automation prototype; a cable-pulled cinch is my proposal and is not in any source.
