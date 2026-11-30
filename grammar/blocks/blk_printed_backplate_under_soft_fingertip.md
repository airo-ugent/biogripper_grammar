---
id: blk_printed_backplate_under_soft_fingertip
name: Printed backplate under soft fingertip pad
organism: Homo sapiens (fingertip pulp over the distal phalanx, with a stiff dorsal
  layer)
structure: 'A fingertip brick: a solid printed backplate that holds the contact element
  and its wiring, wrapped in a moulded or fully printed compliant layer, mounted on
  a distal segment whose joint is deliberately not actuated so the interior volume
  is free.'
function: The pulp spreads and damps contact over a hard terminal bone so a pinch
  conforms without slipping and without damaging the object; here the same stack also
  reports whether the tip touched anything.
mechanism: Force-sensing resistors sit on the FDM-printed PLA backplate under a silicone
  skin; ORCA notes that the compliant, irregular skin dampens load differently depending
  on where the tip is indented, so force magnitude is unrecoverable and the stack
  is used as a binary contact detector on all five tips. Ruka-v2 keeps the same soft-tip
  function with no casting at all, by fitting entirely 3D-printed compliant fingertip
  attachments, which removes silicone handling from the build. Rigidifying the distal
  joint (ORCA) both deletes a slack-prone tendon path and creates the room the pad-and-sensor
  stack needs.
bio_scale_mm:
- 12.0
- 20.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence:
- Fingertip tactile backplate carrying a thin-film pressure sensor, solid FDM-printed
  PLA, Christoph 2025
other_print_evidence:
- Silicone-moulded skin cast over the printed PLA backplate as the fingertip outer
  layer, Christoph 2025
- ORCA whole hand (phalanges, palm) stated as 3D-printed with PLA named as the structural
  material; process named only as 3D printing except for the backplate, Christoph
  2025
- Compliant E-flesh-form fingertip attachments made entirely from 3D-printed components,
  filament unstated, Liu 2026
actuation:
- passive
- host_jaw
parameters:
- name: Tip pad footprint
  min: 12
  max: 20
  unit: mm
  note: my estimate for a human-scale fingertip pulp area; the sources state anthropomorphic
    size, not pad dimensions
- name: Backplate infill
  min: 100
  max: 100
  unit: percent
  note: the source says 'solid' FDM-printed PLA backplate; no print settings are given,
    so read 100 percent as my reading of 'solid'
- name: Skin layer thickness
  min: null
  max: null
  unit: mm
  note: silicone skin thickness not published; this is the knob a template should
    sweep because it sets contact-force damping
- name: Sensor element
  min: null
  max: null
  unit: mm
  note: RP-C7.6-ST thin-film pressure sensor named by model only; no footprint, thickness
    or force range quoted in the text
- name: Sensor wire bore
  min: 0.2
  max: 0.2
  unit: mm
  note: 0.2 mm copper wire routed through the finger and palm inside PTFE tubing -
    gives the internal channel a real minimum
- name: Single-finger tip force
  min: 2.14
  max: 2.2
  unit: N
  note: BiDexHand measurement behind the pinch load case
- name: Whole-hand payload
  min: 4.54
  max: 4.54
  unit: kg
  note: BiDexHand lifts a 10 lb dumbbell in a whole-hand/hook grasp
- name: Distal-joint actuation
  min: 0
  max: 1
  unit: count
  note: 'binary design choice: ORCA leaves the DIP unactuated to free tip volume and
    kill slack; BiDexHand and Ruka-v2 actuate it through the coupling of card 1'
- name: Hand mass
  min: 1.2
  max: 1.2
  unit: kg
  note: ORCA total weight, the inertia the wrist brick has to carry
references:
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2604.27557'
  title: Function-based Parametric Co-Design Optimization of Dexterous Hands
  year: 2026
  resolved: true
- doi: null
  arxiv: '2504.14712'
  title: 'BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous
    Hand'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: sits with blk_slip_on_soft_fingertip_sleeve, blk_human_fingertip_dual_stiffness_pad,
  blk_modulus_graded_fingertip_skin_stack and blk_human_palmar_pad_with_foam_core,
  and it is the reference case for the library tip brick `pad_pocket` (Hall taxel
  pocket). Its two genuinely new pieces are the only explicit FDM-plus-material statement
  in this seed (solid FDM-printed PLA backplate under moulded silicone) and the demonstration
  that a fully printed compliant tip can replace the cast skin, which is what our
  TPU-only workflow needs. The third new rule is structural: leave the distal joint
  un-driven and spend the freed volume on the pad stack. Function-based parametric
  co-design is cited (abstract only) because it puts fingertip geometry and fine-scale
  surface curvature into one parametric design space with deformation kernels that
  change contact behaviour, which is a direct argument for making this brick a template
  rather than a fixed shape. Sensor and skin dimensions are unresolved; the 100 percent
  infill entry is my reading of the word ''solid'' and should be checked before it
  reaches a template.'
provenance:
  query: open-source dexterous hand
  seed: v012
  source: arxiv
  worker: v012
  batch: 2
---

# Printed backplate under soft fingertip pad

Organism: Homo sapiens (fingertip pulp over the distal phalanx, with a stiff dorsal layer).

Structure. A fingertip brick: a solid printed backplate that holds the contact element and its wiring, wrapped in a moulded or fully printed compliant layer, mounted on a distal segment whose joint is deliberately not actuated so the interior volume is free.

Function. The pulp spreads and damps contact over a hard terminal bone so a pinch conforms without slipping and without damaging the object; here the same stack also reports whether the tip touched anything.

Mechanism. Force-sensing resistors sit on the FDM-printed PLA backplate under a silicone skin; ORCA notes that the compliant, irregular skin dampens load differently depending on where the tip is indented, so force magnitude is unrecoverable and the stack is used as a binary contact detector on all five tips. Ruka-v2 keeps the same soft-tip function with no casting at all, by fitting entirely 3D-printed compliant fingertip attachments, which removes silicone handling from the build. Rigidifying the distal joint (ORCA) both deletes a slack-prone tendon path and creates the room the pad-and-sensor stack needs.

Scale: organism 12 to 20 mm; proposed brick 15 to 30 mm.

FDM evidence:
- Fingertip tactile backplate carrying a thin-film pressure sensor, solid FDM-printed PLA, Christoph 2025

Other print evidence (not FDM):
- Silicone-moulded skin cast over the printed PLA backplate as the fingertip outer layer, Christoph 2025
- ORCA whole hand (phalanges, palm) stated as 3D-printed with PLA named as the structural material; process named only as 3D printing except for the backplate, Christoph 2025
- Compliant E-flesh-form fingertip attachments made entirely from 3D-printed components, filament unstated, Liu 2026

References:
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660
- Function-based Parametric Co-Design Optimization of Dexterous Hands (2026), arXiv:2604.27557
- BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous Hand (2025), arXiv:2504.14712

Notes. OVERLAP: sits with blk_slip_on_soft_fingertip_sleeve, blk_human_fingertip_dual_stiffness_pad, blk_modulus_graded_fingertip_skin_stack and blk_human_palmar_pad_with_foam_core, and it is the reference case for the library tip brick `pad_pocket` (Hall taxel pocket). Its two genuinely new pieces are the only explicit FDM-plus-material statement in this seed (solid FDM-printed PLA backplate under moulded silicone) and the demonstration that a fully printed compliant tip can replace the cast skin, which is what our TPU-only workflow needs. The third new rule is structural: leave the distal joint un-driven and spend the freed volume on the pad stack. Function-based parametric co-design is cited (abstract only) because it puts fingertip geometry and fine-scale surface curvature into one parametric design space with deformation kernels that change contact behaviour, which is a direct argument for making this brick a template rather than a fixed shape. Sensor and skin dimensions are unresolved; the 100 percent infill entry is my reading of the word 'solid' and should be checked before it reaches a template.
