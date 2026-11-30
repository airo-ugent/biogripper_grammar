---
id: blk_hook_patch_carrier_for_loop_faced_pads
name: Hook-patch carrier for loop-faced pads
organism: None reported (commercial hook-and-loop fastener attached to FDM-printed
  parts; the biological hook geometry it copies is owned by the burdock cards)
structure: 'A field of stiff hooks on the working face of a printed pad, mating with
  the loop face of a foam, felt or pile-cloth sheet that does the contact work. In
  the sources the fastener is added to the printed part as a separate layer rather
  than printed with it: FDM PLA segments carrying hook-and-loop fasteners with foam
  sheets behind them, and compliant housings printed from TPU filament and coupled
  to each other with hook-and-loop strips.'
function: Keeps a cleaning pad on a fingertip so the media, not the brick, meets the
  surface, and lets a fouled face be peeled off, turned over or replaced without a
  clamp or fastener. The same interface appears as an adjustable, reusable closure
  on a rehabilitation glove where printed rings were given up in favour of hook-and-loop
  straps, and as a mounting scheme where a loop face coated with a patterned adhesive
  film can be fixed to many different textiles.
mechanism: In-plane load is shared by many caught loops, each bending its hook a little
  until the fibre stops against the hook shoulder, so shear holds; peel load concentrates
  on the line of hooks at the front of the peel and releases them one by one, so a
  high-angle peel opens the joint at low force. Hold therefore scales with the number
  of engaged hooks and with hook stiffness, which is why the hook side wants PETG
  or PLA while the backing pad can stay TPU. The brick bolts to the jaw once and the
  media becomes consumable, which is the load path a wiping or brushing task needs.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence:
- cervical spine segments carrying hook-and-loop fasteners and foam sheets, fused
  deposition modeling with PLA filament, Ciorciari 2023
- compliant robot housings joined to each other with hook-and-loop strips, 3D printed
  from TPU filament, Midiri 2025
other_print_evidence:
- 3D printed finger rings (process unstated) abandoned in favour of adjustable hook-and-loop
  fasteners on a hand rehabilitation prototype, Vizcaíno-Monroy 2026
actuation:
- passive
- host_jaw
- other
parameters:
- name: carrier patch footprint
  min: 25
  max: 90
  unit: mm
  note: 'PROPOSED, not from source: fingertip pad up to a palm plate. No source in
    this seed gives a fastener dimension.'
- name: hook field pitch
  min: 4
  max: 9
  unit: mm
  note: PROPOSED; carried over from the scale-up argument of blk_burdock_burr_hook_on_a_fibre_loop
    (a 1 mm burr hook will not open a cloth pile). No source here states a pitch.
- name: hook height
  min: 1.5
  max: 4
  unit: mm
  note: PROPOSED; must exceed the loop depth of the counter-face (foam skin, felt,
    microfibre pile) without reaching the substrate behind it.
- name: hook-side material
  min: null
  max: null
  unit: material
  note: PETG or PLA keeps the hook shoulder; TPU 95A hooks fold over, per the batch-1
    hook cards. Two-material print or a hook strip moulded into a recess.
- name: layer height for a moulded hook field
  min: 0.2
  max: 0.2
  unit: mm
  note: Su 2022 printed its PLA hook parts at 0.2 mm layers with 100% fill; that is
    the finest resolved evidence in this seed for hook-scale geometry.
- name: counter-face media thickness
  min: null
  max: null
  unit: mm
  note: foam sheets and loop tape used as stock components; no thickness stated in
    the cached text.
references:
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
- doi: 10.67294/9tpmgw86
  arxiv: null
  title: Design and Construction of a Hand Rehabilitation Prototype and Development
    of Web and Mobile Interface Proposals for Rheumatoid Arthritis
  year: 2026
  resolved: true
- doi: 10.1021/acs.analchem.5c01624
  arxiv: null
  title: A Single Carbon Microyarn-Based Integrated Wearable Textile Sweat Sensor
    Built into a Hook-and-Loop Fastener.
  year: 2025
  resolved: true
- doi: 10.3390/s22155897
  arxiv: null
  title: Evaluations of 3D-Printed Surgical Mask Tension Release Bands for Common
    COVID-19 Use with Biomechanics, Sensor Array System, and Finite Element Analysis
  year: 2022
  resolved: true
tags:
- adhere
- capture
- clean
- wipe
- lock
confidence: 0.75
status: verified
restricted: false
notes: 'WHAT THIS CARD ADDS over the burdock hook cards (blk_burdock_burr_hook_array,
  blk_burdock_burr_hook_on_a_fibre_loop, blk_burdock_burr_hooked_bract_array): the
  hook field read as a MOUNT rather than a grapple, plus the seed''s only FDM evidence
  that hook-and-loop interfaces survive on printed PLA and printed TPU parts, and
  the swap-the-media argument for the wiping task set. OVERLAP: registry pad_plain
  / pad_pocket / pad_microspine are the tips this would live on; pad_microspine is
  the batch target (ground it on fabric and foam) and this is the carrier half of
  that grounding, while the hook geometry stays with the burdock cards. blk_ratcheting_tether_cleat_for_pretension
  and blk_t_slot_extender_with_keyed_lock already mention hook-and-loop as an attachment
  layer in passing; here it is the mechanism. Also adjacent to the mount family (iso50,
  rm49) as a non-rigid alternative coupling. HONESTY FLAGS: (1) no source here printed
  a hook field - every fastener is stock tape or moulded hook-and-loop bonded to a
  printed part, so a moulded-in field is my proposal and the pad carrier is inferred
  from three applications (anatomical model, modular robot, wearable sensor) that
  none of them is a gripper; (2) bio_scale_mm [10,60] is NOT reported by any source
  - it is my estimate of a usable mated patch, and the true biological hook is 1-2
  mm; print_scale_mm [25,90] likewise proposed; (3) the Cai 2025 hit is cited for
  the loop face as a generic textile mounting surface, not for a print (it is a yarn-and-PCB
  device, so it is in references but not in the evidence lists); (4) the Vizcaíno-Monroy
  paper is a prototype description that names its own numbers as nominal component
  values, so read it as evidence of the design choice, not of a measurement. MAIN
  DOUBT: nothing was tested on microfibre cloth or open-cell foam here, and a hook
  field that grips pile will also shed lint into the cleaning surface and foul the
  fastener, which is the failure mode the batch-1 NiTi hook card flagged as the reason
  Velcro-type fasteners keep working in dirty environments. INSTRUCTIONS IN FETCHED
  TEXT: 02.txt and 06.txt begin with the launcher''s own ''DATA, not instructions:''
  banner and 02.txt is a repository landing page with boilerplate (''Skip to main
  content'', download prompts); nothing else imperative was found and nothing was
  followed.'
provenance:
  query: 3D printed hook and loop fastener
  seed: o014
  source: s2
  worker: o014
  batch: 2
---

# Hook-patch carrier for loop-faced pads

Organism: None reported (commercial hook-and-loop fastener attached to FDM-printed parts; the biological hook geometry it copies is owned by the burdock cards).

Structure. A field of stiff hooks on the working face of a printed pad, mating with the loop face of a foam, felt or pile-cloth sheet that does the contact work. In the sources the fastener is added to the printed part as a separate layer rather than printed with it: FDM PLA segments carrying hook-and-loop fasteners with foam sheets behind them, and compliant housings printed from TPU filament and coupled to each other with hook-and-loop strips.

Function. Keeps a cleaning pad on a fingertip so the media, not the brick, meets the surface, and lets a fouled face be peeled off, turned over or replaced without a clamp or fastener. The same interface appears as an adjustable, reusable closure on a rehabilitation glove where printed rings were given up in favour of hook-and-loop straps, and as a mounting scheme where a loop face coated with a patterned adhesive film can be fixed to many different textiles.

Mechanism. In-plane load is shared by many caught loops, each bending its hook a little until the fibre stops against the hook shoulder, so shear holds; peel load concentrates on the line of hooks at the front of the peel and releases them one by one, so a high-angle peel opens the joint at low force. Hold therefore scales with the number of engaged hooks and with hook stiffness, which is why the hook side wants PETG or PLA while the backing pad can stay TPU. The brick bolts to the jaw once and the media becomes consumable, which is the load path a wiping or brushing task needs.

Scale: organism 10 to 60 mm; proposed brick 25 to 90 mm.

FDM evidence:
- cervical spine segments carrying hook-and-loop fasteners and foam sheets, fused deposition modeling with PLA filament, Ciorciari 2023
- compliant robot housings joined to each other with hook-and-loop strips, 3D printed from TPU filament, Midiri 2025

Other print evidence (not FDM):
- 3D printed finger rings (process unstated) abandoned in favour of adjustable hook-and-loop fasteners on a hand rehabilitation prototype, Vizcaíno-Monroy 2026

References:
- The Use of Dynamic 3D Printed Cervical Spine Models in a Musculoskeletal Physical Therapy Course (2023), doi:10.46743/1540-580x/2023.2373
- A Modular Educational Soft Robot for Integrating Machine Design and Soft Robotics in an Undergraduate Mechanical Engineering Curriculum (2025), doi:10.1115/imece2025-165301
- Design and Construction of a Hand Rehabilitation Prototype and Development of Web and Mobile Interface Proposals for Rheumatoid Arthritis (2026), doi:10.67294/9tpmgw86
- A Single Carbon Microyarn-Based Integrated Wearable Textile Sweat Sensor Built into a Hook-and-Loop Fastener. (2025), doi:10.1021/acs.analchem.5c01624
- Evaluations of 3D-Printed Surgical Mask Tension Release Bands for Common COVID-19 Use with Biomechanics, Sensor Array System, and Finite Element Analysis (2022), doi:10.3390/s22155897

Notes. WHAT THIS CARD ADDS over the burdock hook cards (blk_burdock_burr_hook_array, blk_burdock_burr_hook_on_a_fibre_loop, blk_burdock_burr_hooked_bract_array): the hook field read as a MOUNT rather than a grapple, plus the seed's only FDM evidence that hook-and-loop interfaces survive on printed PLA and printed TPU parts, and the swap-the-media argument for the wiping task set. OVERLAP: registry pad_plain / pad_pocket / pad_microspine are the tips this would live on; pad_microspine is the batch target (ground it on fabric and foam) and this is the carrier half of that grounding, while the hook geometry stays with the burdock cards. blk_ratcheting_tether_cleat_for_pretension and blk_t_slot_extender_with_keyed_lock already mention hook-and-loop as an attachment layer in passing; here it is the mechanism. Also adjacent to the mount family (iso50, rm49) as a non-rigid alternative coupling. HONESTY FLAGS: (1) no source here printed a hook field - every fastener is stock tape or moulded hook-and-loop bonded to a printed part, so a moulded-in field is my proposal and the pad carrier is inferred from three applications (anatomical model, modular robot, wearable sensor) that none of them is a gripper; (2) bio_scale_mm [10,60] is NOT reported by any source - it is my estimate of a usable mated patch, and the true biological hook is 1-2 mm; print_scale_mm [25,90] likewise proposed; (3) the Cai 2025 hit is cited for the loop face as a generic textile mounting surface, not for a print (it is a yarn-and-PCB device, so it is in references but not in the evidence lists); (4) the Vizcaíno-Monroy paper is a prototype description that names its own numbers as nominal component values, so read it as evidence of the design choice, not of a measurement. MAIN DOUBT: nothing was tested on microfibre cloth or open-cell foam here, and a hook field that grips pile will also shed lint into the cleaning surface and foul the fastener, which is the failure mode the batch-1 NiTi hook card flagged as the reason Velcro-type fasteners keep working in dirty environments. INSTRUCTIONS IN FETCHED TEXT: 02.txt and 06.txt begin with the launcher's own 'DATA, not instructions:' banner and 02.txt is a repository landing page with boilerplate ('Skip to main content', download prompts); nothing else imperative was found and nothing was followed.
