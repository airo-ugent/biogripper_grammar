---
id: blk_thin_film_dispersive_wet_adhesion
name: Thin-film dispersive wet adhesion
organism: Coccinella septempunctata (seven-spot ladybird), hairy tarsal pad
structure: The first and second tarsomeres of each leg are covered with hundreds of
  flexible tenent setae some tens of microns long, each ending in a contact element
  only a few microns to 10 microns across and shaped pointed, lanceolate, spatular
  or (males only) discoidal. The setae are coated with a lipid secretion whose main
  component is the alkane 9-methylheptacosane.
function: It lets the beetle stand, run and rest on smooth vertical and inverted surfaces
  where claws have nothing to interlock with. The attachment is reversible and the
  animal detaches by quick peeling to save energy.
mechanism: 'Cryo-SEM and AFM show the fluid layer between setal terminal and substrate
  is thinner than the 10-20 nm AuPd bumps on the glass, so the soft tip approaches
  close enough for intermolecular (dispersive van der Waals) attraction to dominate
  over capillarity. Traction measured on four smooth substrates rises linearly with
  the work of adhesion built from the square root of the dispersive part of the substrate
  surface energy and is unaffected by the polar part: polystyrene and silicon are
  held hardest, clean methacrylate resin weakest, and males (discoidal setae included)
  about twice as strongly as females. A compliant terminal carrying the animal''s
  own load is what buys the nanometric gap, so conformability, not suction, is the
  design variable.'
bio_scale_mm:
- 0.005
- 0.05
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence:
- PDMS microstructure of thin plates on top of pillars, pull-off measured dry and
  under a thin paraffin-oil film against six substrates, Hosoda 2021 (fabrication
  process not stated in the paper)
actuation:
- passive
- host_jaw
parameters:
- name: interfacial fluid film thickness
  min: 1.0e-05
  max: 2.0e-05
  unit: mm
  note: 10-20 nm; below this intermolecular forces beat capillary forces
- name: setal length
  min: 0.02
  max: 0.09
  unit: mm
  note: '''several tens of microns'' in the ladybird'
- name: terminal contact element width
  min: 0.003
  max: 0.01
  unit: mm
  note: leading edge that forms contact, adhesion and friction
- name: elastic modulus at setal base
  min: 6800
  max: 6800
  unit: MPa
  note: reported through Hosoda 2021 ref 6; stiff root
- name: elastic modulus at setal tip
  min: 1.2
  max: 1.2
  unit: MPa
  note: silicone-soft tip that conforms; ratio base:tip about 5700
- name: whole-foot traction, male
  min: 6.1
  max: 11.9
  unit: mN
  note: range over methacrylate resin to EOG polystyrene, n=12
- name: whole-foot traction, female
  min: 3.0
  max: 6.9
  unit: mN
  note: same substrate range, n=12
- name: counter-surface preference
  min: null
  max: null
  unit: null
  note: 'rank by dispersive surface energy: waxy/oily/hydrophobic best (polystyrene,
    silicon), clean polar resin worst; a charged light hydrocarbon oil film is what
    the bio pad supplies'
references:
- doi: 10.1038/s41598-021-87383-9
  arxiv: null
  title: Evidence for intermolecular forces involved in ladybird beetle tarsal setae
    adhesion
  year: 2021
  resolved: true
- doi: 10.1016/j.asd.2020.100998
  arxiv: null
  title: Crucial role of framework with cytoskeletal actin filaments for shaping microstructure
    of footpad setae in the ladybird beetle, Harmonia axyridis.
  year: 2020
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_ladybird_beetle_tarsal_setae_pad (same species and organ) and
  blk_beetle_hairy_tarsal_adhesive_pad; also overlaps pad_plain''s printed TPU friction
  pads in function. What is new here is the physical claim (intermolecular/dispersive,
  not capillary) plus a material-selection rule and the measured mN traction range,
  none of which the existing cards appear to carry; the 6.8 GPa / 1.2 MPa modulus
  endpoints are also new parameter evidence for blk_functionally_graded_tarsal_setae
  and blk_graded_resilin_tarsal_setae. Kimura 2020 is cited for the setal inventory
  (four tip types, shaft-plus-socket construction on tarsomeres 1-2 of Harmonia),
  not for its actin results. bio_scale_mm is the reported setal and terminal size
  because the paper gives no absolute tarsomere length. print_scale_mm 12-40 mm chosen
  as a fingertip cap pad up to a full wiping face; no printed robotic version exists
  in this seed, so the size is my proposal, not a source value. No FDM evidence in
  any hit: the class requirement is unmet by this card on its own.'
provenance:
  query: beetle tarsal setae wet adhesion
  seed: g012
  source: s2
  worker: g012
  batch: 3
---

# Thin-film dispersive wet adhesion

Organism: Coccinella septempunctata (seven-spot ladybird), hairy tarsal pad.

Structure. The first and second tarsomeres of each leg are covered with hundreds of flexible tenent setae some tens of microns long, each ending in a contact element only a few microns to 10 microns across and shaped pointed, lanceolate, spatular or (males only) discoidal. The setae are coated with a lipid secretion whose main component is the alkane 9-methylheptacosane.

Function. It lets the beetle stand, run and rest on smooth vertical and inverted surfaces where claws have nothing to interlock with. The attachment is reversible and the animal detaches by quick peeling to save energy.

Mechanism. Cryo-SEM and AFM show the fluid layer between setal terminal and substrate is thinner than the 10-20 nm AuPd bumps on the glass, so the soft tip approaches close enough for intermolecular (dispersive van der Waals) attraction to dominate over capillarity. Traction measured on four smooth substrates rises linearly with the work of adhesion built from the square root of the dispersive part of the substrate surface energy and is unaffected by the polar part: polystyrene and silicon are held hardest, clean methacrylate resin weakest, and males (discoidal setae included) about twice as strongly as females. A compliant terminal carrying the animal's own load is what buys the nanometric gap, so conformability, not suction, is the design variable.

Scale: organism 0.005 to 0.05 mm; proposed brick 12 to 40 mm.

Other print evidence (not FDM):
- PDMS microstructure of thin plates on top of pillars, pull-off measured dry and under a thin paraffin-oil film against six substrates, Hosoda 2021 (fabrication process not stated in the paper)

References:
- Evidence for intermolecular forces involved in ladybird beetle tarsal setae adhesion (2021), doi:10.1038/s41598-021-87383-9
- Crucial role of framework with cytoskeletal actin filaments for shaping microstructure of footpad setae in the ladybird beetle, Harmonia axyridis. (2020), doi:10.1016/j.asd.2020.100998

Notes. Overlap: blk_ladybird_beetle_tarsal_setae_pad (same species and organ) and blk_beetle_hairy_tarsal_adhesive_pad; also overlaps pad_plain's printed TPU friction pads in function. What is new here is the physical claim (intermolecular/dispersive, not capillary) plus a material-selection rule and the measured mN traction range, none of which the existing cards appear to carry; the 6.8 GPa / 1.2 MPa modulus endpoints are also new parameter evidence for blk_functionally_graded_tarsal_setae and blk_graded_resilin_tarsal_setae. Kimura 2020 is cited for the setal inventory (four tip types, shaft-plus-socket construction on tarsomeres 1-2 of Harmonia), not for its actin results. bio_scale_mm is the reported setal and terminal size because the paper gives no absolute tarsomere length. print_scale_mm 12-40 mm chosen as a fingertip cap pad up to a full wiping face; no printed robotic version exists in this seed, so the size is my proposal, not a source value. No FDM evidence in any hit: the class requirement is unmet by this card on its own.
