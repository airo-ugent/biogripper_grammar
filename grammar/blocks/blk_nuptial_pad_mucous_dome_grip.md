---
id: blk_nuptial_pad_mucous_dome_grip
name: Nuptial-pad mucous dome grip
organism: Sylvirana nigrovittata (black-marked frog, Ranidae), forefinger nuptial
  pad and humeral gland
structure: The nuptial pad surface is a field of cylindrical structures with dome-like
  tips, 24.01 +/- 3.96 um wide and 21.16 +/- 4.37 um long, pierced by mucous openings;
  histology shows a thick keratinised stratified squamous epithelium over a dense
  dermis packed with specialised mucous glands. The neighbouring humeral gland is
  a rough squamous surface with microridges.
function: It lets a male clamp a wet, struggling female for the hours of amplexus
  without abrading her and without any suction. In gripper terms it is holding a slippery
  compliant object with a lubricated soft pad.
mechanism: Dome-tipped columns deform onto the partner's skin so the pad conforms
  locally, while the mucous openings keep a thin aqueous film in the interface that
  stops dry sticking and desiccation. The thick keratinised epithelium above the soft
  dermis carries the shear the glandular tissue cannot, giving a stiff thin skin on
  a compliant body rather than a uniformly soft pad.
bio_scale_mm:
- 0.017
- 0.028
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: dome column width
  min: 0.02
  max: 0.028
  unit: mm
  note: 24.01 +/- 3.96 um reported
- name: dome column length
  min: 0.017
  max: 0.026
  unit: mm
  note: 21.16 +/- 4.37 um
- name: printed dome diameter
  min: 0.6
  max: 1.2
  unit: mm
  note: my proposal, the FDM-scale analogue of the dome-tipped columns
- name: printed dome pitch
  min: 1.5
  max: 4
  unit: mm
  note: my proposal; the source counts openings but gives no density
- name: open (drainage or reservoir) area fraction
  min: 5
  max: 30
  unit: '%'
  note: not reported; bracket for a template that puts fluid between the domes instead
    of on a fully closed face
- name: stiff skin over compliant body
  min: 0.8
  max: 3
  unit: mm
  note: print the keratin-over-dermis inversion as a thin PETG or PLA plate behind
    a TPU dome field; thicknesses are mine, the layering is the source's histology
- name: subarticular tubercle size (comparative tread)
  min: 0.01
  max: 0.013
  unit: mm
  note: 10.02 +/- 2.85 um by 13.08 +/- 1.94 um prismatic-cell domes on the same limb,
    an alternative coarse-tread geometry
references:
- doi: 10.37828/em.2024.78.16
  arxiv: null
  title: 'Scanning electron microscopy and light microscopy of tongue, fingers, toes,
    nuptial pad, and humeral gland in Sylvirana nigrovittata (Anura: Ranidae)'
  year: 2024
  resolved: true
tags:
- grasp
- adhere
- conform
- capture
confidence: 0.35
status: verified
restricted: false
notes: 'The one card on this seed whose organism is an amphibian; kept because the
  pad is a gripping organ and the seed returned it. Mechanism sentences are inference:
  the source is descriptive SEM plus H&E histology with no mechanical test, and the
  abstract is truncated mid-sentence on the humeral gland. Overlap: blk_mucus_channel_fluid_reservoir_pad
  (bricks.json:2912) already carries the fluid-reservoir pad idea from tree frogs,
  blk_duo_gland_switchable_adhesive_footprint (:1616) the two-gland switch, and blk_tree_frog_wet_capillary_toe_pad
  (:4388) the wet capillary tread; this card''s distinct content is grip-on-a-slippery-live-target
  backed by a keratinised skin over a glandular dermis, which no existing card names.
  Confidence 0.35 - the glands themselves are unprintable, only the dome field plus
  a fluid channel and the stiff-skin-over-soft-layer laminate can be. Not carded from
  the same abstract: the digital-pad prismatic-cell tread (7.09 +/- 0.97 um fingertip
  cells, 8.40 +/- 1.37 um toe cells), because tree-frog and torrent-frog toe-pad bricks
  already cover wet hexagonal treads.'
provenance:
  query: chameleon tongue prey capture adhesion
  seed: b028
  source: s2
  worker: b028
  batch: 3
---

# Nuptial-pad mucous dome grip

Organism: Sylvirana nigrovittata (black-marked frog, Ranidae), forefinger nuptial pad and humeral gland.

Structure. The nuptial pad surface is a field of cylindrical structures with dome-like tips, 24.01 +/- 3.96 um wide and 21.16 +/- 4.37 um long, pierced by mucous openings; histology shows a thick keratinised stratified squamous epithelium over a dense dermis packed with specialised mucous glands. The neighbouring humeral gland is a rough squamous surface with microridges.

Function. It lets a male clamp a wet, struggling female for the hours of amplexus without abrading her and without any suction. In gripper terms it is holding a slippery compliant object with a lubricated soft pad.

Mechanism. Dome-tipped columns deform onto the partner's skin so the pad conforms locally, while the mucous openings keep a thin aqueous film in the interface that stops dry sticking and desiccation. The thick keratinised epithelium above the soft dermis carries the shear the glandular tissue cannot, giving a stiff thin skin on a compliant body rather than a uniformly soft pad.

Scale: organism 0.017 to 0.028 mm; proposed brick 25 to 45 mm.

References:
- Scanning electron microscopy and light microscopy of tongue, fingers, toes, nuptial pad, and humeral gland in Sylvirana nigrovittata (Anura: Ranidae) (2024), doi:10.37828/em.2024.78.16

Notes. The one card on this seed whose organism is an amphibian; kept because the pad is a gripping organ and the seed returned it. Mechanism sentences are inference: the source is descriptive SEM plus H&E histology with no mechanical test, and the abstract is truncated mid-sentence on the humeral gland. Overlap: blk_mucus_channel_fluid_reservoir_pad (bricks.json:2912) already carries the fluid-reservoir pad idea from tree frogs, blk_duo_gland_switchable_adhesive_footprint (:1616) the two-gland switch, and blk_tree_frog_wet_capillary_toe_pad (:4388) the wet capillary tread; this card's distinct content is grip-on-a-slippery-live-target backed by a keratinised skin over a glandular dermis, which no existing card names. Confidence 0.35 - the glands themselves are unprintable, only the dome field plus a fluid channel and the stiff-skin-over-soft-layer laminate can be. Not carded from the same abstract: the digital-pad prismatic-cell tread (7.09 +/- 0.97 um fingertip cells, 8.40 +/- 1.37 um toe cells), because tree-frog and torrent-frog toe-pad bricks already cover wet hexagonal treads.
