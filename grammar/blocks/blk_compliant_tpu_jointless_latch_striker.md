---
id: blk_compliant_tpu_jointless_latch_striker
name: Compliant TPU jointless latch-striker
organism: None - engineering compliant door latch, carded for its FDM parameters
structure: A monolithic TPU plate in which a square axle, a lateral latch tongue and
  the anchoring boundaries print as one part, with flexibility placed by tiling square
  and parallelogram cells carrying different diagonal reinforcements instead of adding
  hinges. PLA parts supply the rigid handle and fixture.
function: Holds a striker closed against a load and releases on command by rotating
  the axle, with no pins, no assembly and no joint clearance to collect debris.
mechanism: 'Torque on the printed axle is routed through a skeleton of reinforced
  cells and paths of compliant cells so it becomes lateral translation of the latch
  tip: the double-diagonal cells act as rigid links, the unreinforced cells as flexures,
  and the tiling chooses which direction the part is compliant. The latch tongue rides
  in a 15 mm wide hole with 2 mm clearance above and below, so the deflection budget
  is built in as a printed gap. Deep Q-learning over the cell tiling tripled the latch-displacement
  reward against the human-designed arrangement, which the authors read as evidence
  that the routing and not the material carries the performance.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- Compliant door-latch mechanisms built from tiled square and parallelogram cells,
  eTPU-95A filament (24.1 MPa, Shore 95A), FFF on a Cubicon Neo-A22C, 0.4 mm nozzle,
  0.2 mm layers, 230 C nozzle and 65 C bed, 60 mm/s, 40 C chamber, Choi 2024 (arXiv
  2408.04376)
- Rigid handle and fixture of the same latch assembly, PLA-i21 filament, same FFF
  printer at 210 C nozzle and 60 C bed, Choi 2024 (arXiv 2408.04376)
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
- other
parameters:
- name: striker hole width
  min: 15
  max: 15
  unit: mm
  note: reported as plain text in the source
- name: latch clearance gap
  min: 2
  max: 2
  unit: mm
  note: per side, the vertical deflection allowance for the latch
- name: layer height
  min: 0.2
  max: 0.2
  unit: mm
  note: FFF, Cubicon Neo-A22C
- name: nozzle diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: sets the minimum printable reinforcing-web width
- name: print speed
  min: 60
  max: 60
  unit: mm/s
  note: same for both filaments
- name: TPU elastic modulus
  min: 24.1
  max: 24.1
  unit: MPa
  note: eTPU-95A, about 48 times softer than the PLA used for the rigid parts
- name: TPU tensile elongation
  min: 800
  max: 800
  unit: '%'
  note: as quoted by the source for this filament
- name: unit cell size and wall thickness
  min: null
  max: null
  unit: mm
  note: the two most useful template parameters and both were lost, since the extracted
    text drops inline math values
references:
- doi: null
  arxiv: '2408.04376'
  title: Deep Reinforcement Learning for the Design of Metamaterial Mechanisms with
    Functional Compliance Control
  year: 2024
  resolved: true
tags:
- lock
- stiffen
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'NOT ORGANISM-DERIVED, flagged deliberately so the curator can drop it on that
  ground. Kept because this seed''s only two quantitative assets are a printed TPU
  latch and a full FDM parameter set for it, and neither attaches truthfully to the
  animal cards above: the metamaterial paper printed a door latch, not a trap-jaw
  mandible or a squirrel claw, so pasting these strings into another card''s fdm_evidence
  would be fabrication. OVERLAP: shares the jointless-hinge concept with brick ''flexure''
  and adds the latch-striker function plus print parameters, making it a candidate
  tip or media-cartridge catch that releases debris with no screws or bearings. The
  reusable idea for the library is the method, namely placing compliance by tiling
  reinforced against unreinforced cells inside one printed part, which suits a gripper
  that must keep working in grime. DOUBT: the reward was latch-tip displacement only,
  so no holding force or fatigue data exists, and the cell size and wall thickness
  values must be pulled from the PDF before any template range is trusted. ''clean''
  in tags refers only to debris-tolerant jointless design. bio_scale_mm here is the
  printed part scale, not an organism''s, because there is no organism.'
provenance:
  query: latching gripper
  seed: s032
  source: arxiv
  worker: s032
  batch: 1
---

# Compliant TPU jointless latch-striker

Organism: None - engineering compliant door latch, carded for its FDM parameters.

Structure. A monolithic TPU plate in which a square axle, a lateral latch tongue and the anchoring boundaries print as one part, with flexibility placed by tiling square and parallelogram cells carrying different diagonal reinforcements instead of adding hinges. PLA parts supply the rigid handle and fixture.

Function. Holds a striker closed against a load and releases on command by rotating the axle, with no pins, no assembly and no joint clearance to collect debris.

Mechanism. Torque on the printed axle is routed through a skeleton of reinforced cells and paths of compliant cells so it becomes lateral translation of the latch tip: the double-diagonal cells act as rigid links, the unreinforced cells as flexures, and the tiling chooses which direction the part is compliant. The latch tongue rides in a 15 mm wide hole with 2 mm clearance above and below, so the deflection budget is built in as a printed gap. Deep Q-learning over the cell tiling tripled the latch-displacement reward against the human-designed arrangement, which the authors read as evidence that the routing and not the material carries the performance.

Scale: organism 15 to 60 mm; proposed brick 25 to 60 mm.

FDM evidence:
- Compliant door-latch mechanisms built from tiled square and parallelogram cells, eTPU-95A filament (24.1 MPa, Shore 95A), FFF on a Cubicon Neo-A22C, 0.4 mm nozzle, 0.2 mm layers, 230 C nozzle and 65 C bed, 60 mm/s, 40 C chamber, Choi 2024 (arXiv 2408.04376)
- Rigid handle and fixture of the same latch assembly, PLA-i21 filament, same FFF printer at 210 C nozzle and 60 C bed, Choi 2024 (arXiv 2408.04376)

References:
- Deep Reinforcement Learning for the Design of Metamaterial Mechanisms with Functional Compliance Control (2024), arXiv:2408.04376

Notes. NOT ORGANISM-DERIVED, flagged deliberately so the curator can drop it on that ground. Kept because this seed's only two quantitative assets are a printed TPU latch and a full FDM parameter set for it, and neither attaches truthfully to the animal cards above: the metamaterial paper printed a door latch, not a trap-jaw mandible or a squirrel claw, so pasting these strings into another card's fdm_evidence would be fabrication. OVERLAP: shares the jointless-hinge concept with brick 'flexure' and adds the latch-striker function plus print parameters, making it a candidate tip or media-cartridge catch that releases debris with no screws or bearings. The reusable idea for the library is the method, namely placing compliance by tiling reinforced against unreinforced cells inside one printed part, which suits a gripper that must keep working in grime. DOUBT: the reward was latch-tip displacement only, so no holding force or fatigue data exists, and the cell size and wall thickness values must be pulled from the PDF before any template range is trusted. 'clean' in tags refers only to debris-tolerant jointless design. bio_scale_mm here is the printed part scale, not an organism's, because there is no organism.
