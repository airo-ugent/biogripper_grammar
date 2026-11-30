---
id: blk_gecko_skin_lined_accordion_envelope
name: Gecko-skin-lined accordion envelope gripper
organism: Gekkonidae (gecko), toe skin replicated as a patterned bore lining
structure: A soft cylindrical accordion bellows with coupled parallel fluidic channels
  fed from a single port, a gecko-like patterned skin lining the bore, and an optional
  sealing lip on the rim.
function: 'A fingerless gripper with several grasping modes off one pressure line:
  enveloping wrap on irregular shapes, gentle holding of fragile items such as eggs,
  suction lift on flat faces via the lip, and expansion grip from inside an opening
  or a handle. The lining lets the same pressure hold more weight.'
mechanism: Inflation opens the orifice to receive the object and deflation closes
  it to produce grasp force, so the wrap is set by pressure alone. The accordion wall
  buckles in a controlled way, capping contact force so fragile contents survive.
  The microstructured lining adds gecko-style directional friction against the object,
  lifting up to 20 N.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
- passive
parameters:
- name: object_lift
  min: 20
  max: 20
  unit: N
  note: with the gecko-like interior skin, arXiv 1912.06753 abstract
- name: fluidic_ports
  min: 1
  max: 1
  unit: ports
  note: single-port control of coupled parallel channels
- name: parallel_channels
  min: 2
  max: 4
  unit: channels
  note: count is my proposal; abstract says only 'coupled, parallel'
- name: bore_diameter
  min: 40
  max: 80
  unit: mm
  note: my proposal; no dimension in the abstract
- name: lining_feature_pitch
  min: 1.0
  max: 4.0
  unit: mm
  note: my proposal for a printable ridge analogue
- name: wall_buckling_mode
  min: null
  max: null
  unit: null
  note: buckling is what makes the grasp safe for fragile objects
- name: seal_lip
  min: null
  max: null
  unit: null
  note: optional rim lip turns the same bellows into a suction cup
references:
- doi: null
  arxiv: '1912.06753'
  title: 'A Multimodal, Enveloping Soft Gripper: Shape Conformation, Bioinspired Adhesion,
    and Expansion-Driven Suction'
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
- adhere
- capture
confidence: 0.4
status: verified
restricted: false
notes: 'Abstract-only card: this hit has no text_file, so everything above comes from
  the arXiv 1912.06753 abstract and the fabrication section was never readable - the
  abstract says only ''design and fabrication'' with no process named, so both evidence
  lists are empty rather than guessed. The borrowable mechanism is the lining, not
  the bellows: a replaceable ridged sleeve that upgrades a plain wrap grasp at unchanged
  pressure, sized by the bore rather than by the gecko. print_scale_mm [40,90] and
  bio_scale_mm [10,30] are my estimates, not source values. Only measured figure is
  the 20 N lift. Overlap: sleeve is a lining form of pad_tread, soft body relates
  to pad_core, and the bimodal buckling action relates to wrist_buckle_ring. Confidence
  0.4 because an FDM TPU bellows is hard to make pressure-retaining at this wall scale
  and the source device is moulded elastomer.'
provenance:
  query: gecko adhesive gripper
  seed: g001
  source: arxiv
  worker: g001
  batch: 4
---

# Gecko-skin-lined accordion envelope gripper

Organism: Gekkonidae (gecko), toe skin replicated as a patterned bore lining.

Structure. A soft cylindrical accordion bellows with coupled parallel fluidic channels fed from a single port, a gecko-like patterned skin lining the bore, and an optional sealing lip on the rim.

Function. A fingerless gripper with several grasping modes off one pressure line: enveloping wrap on irregular shapes, gentle holding of fragile items such as eggs, suction lift on flat faces via the lip, and expansion grip from inside an opening or a handle. The lining lets the same pressure hold more weight.

Mechanism. Inflation opens the orifice to receive the object and deflation closes it to produce grasp force, so the wrap is set by pressure alone. The accordion wall buckles in a controlled way, capping contact force so fragile contents survive. The microstructured lining adds gecko-style directional friction against the object, lifting up to 20 N.

Scale: organism 10 to 30 mm; proposed brick 40 to 90 mm.

References:
- A Multimodal, Enveloping Soft Gripper: Shape Conformation, Bioinspired Adhesion, and Expansion-Driven Suction (2019), arXiv:1912.06753

Notes. Abstract-only card: this hit has no text_file, so everything above comes from the arXiv 1912.06753 abstract and the fabrication section was never readable - the abstract says only 'design and fabrication' with no process named, so both evidence lists are empty rather than guessed. The borrowable mechanism is the lining, not the bellows: a replaceable ridged sleeve that upgrades a plain wrap grasp at unchanged pressure, sized by the bore rather than by the gecko. print_scale_mm [40,90] and bio_scale_mm [10,30] are my estimates, not source values. Only measured figure is the 20 N lift. Overlap: sleeve is a lining form of pad_tread, soft body relates to pad_core, and the bimodal buckling action relates to wrist_buckle_ring. Confidence 0.4 because an FDM TPU bellows is hard to make pressure-retaining at this wall scale and the source device is moulded elastomer.
