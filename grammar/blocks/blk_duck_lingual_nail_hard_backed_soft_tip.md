---
id: blk_duck_lingual_nail_hard_backed_soft_tip
name: Duck lingual nail hard-backed soft tip
organism: Anas platyrhynchos f. domestica (domestic duck); Anser anser f. domestica
  (domestic goose) for comparison
structure: A flat, triangular, white horny plate - the lingual nail - sits on the
  ventral face of the spatula-shaped tongue apex, its edges projecting forward and
  to the sides; average length 13 mm and width 10 mm. It is orthokeratinized epithelium
  about 229 um thick of which the outer keratin layer is 76 um, whereas the dorsal
  face of the same apex carries softer parakeratinized epithelium, with fat and cartilage
  behind it.
function: It is the working surface for pecking, an exoskeleton for an otherwise soft
  tongue apex so the tip can push, prise and place items without collapsing. In the
  goose the same region is loaded with Herbst corpuscles, so the plate also positions
  the animal's own sense organs relative to what is being grasped.
mechanism: 'A stiff thin shell bonded to a thick compliant substrate: the keratin
  plate carries compression and point load while the fat cushion and entoglossal cartilage
  behind it keep the assembly from bending through. The two epithelia differ only
  in how keratin is retained (ortho = nuclei lost, hard and smooth; para = nuclei
  retained, tougher and more flexible), so hardness is graded across one continuous
  skin rather than joined at a seam.'
bio_scale_mm:
- 10.0
- 13.0
print_scale_mm:
- 30.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hard plate length
  min: 10
  max: 13
  unit: mm
  note: lingual nail mean length (1.3 cm) in domestic duck
- name: hard plate width
  min: 8
  max: 10
  unit: mm
  note: mean width through the middle 1.0 cm; apex width 1.6 cm
- name: keratin skin thickness
  min: 0.076
  max: 0.229
  unit: mm
  note: keratinized layer 76.2 um; whole orthokeratinized epithelium 229.4 um (30
    measurements)
- name: hard fraction of the cover layer
  min: 0.33
  max: 0.33
  unit: fraction
  note: '76.2/229.4: one third of the skin thickness does the stiffening'
- name: printed hard skin thickness
  min: 0.6
  max: 1.5
  unit: mm
  note: 'proposed: 3-5 extrusion widths, the thinnest reliable hard wall, so the print
    is thickness-anisotropic relative to the biology'
- name: printed plate coverage of pad face
  min: 0.5
  max: 0.9
  unit: fraction
  note: proposed, following the nail covering most of the apex on one face only
- name: printed compliant backing thickness
  min: 4
  max: 10
  unit: mm
  note: proposed fat-cushion analogue in soft TPU under a PLA or full-infill skin
references:
- doi: 10.1007/s00435-016-0302-2
  arxiv: null
  title: 'Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos
    f. domestica, Anatidae): LM and SEM study'
  year: 2016
  resolved: true
- doi: 10.1002/ar.21447
  arxiv: null
  title: Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f.
    Domestica)
  year: 2011
  resolved: true
- doi: 10.1242/jeb.245171
  arxiv: null
  title: Biomechanics illuminates form-function relationships in bird bills
  year: 2023
  resolved: true
tags:
- scrape
- conform
- grasp
confidence: 0.6
status: merged
restricted: false
notes: 'Overlap: blk_duck_tongue_papillae_filter_brush and blk_duck_tongue_median_groove_debris_channel
  are the same organ but different mechanisms; the functional twins in the library
  are blk_fingernail_plate_behind_the_pad, the tip_nail_scoop family (blk_nail_backed_slanted_peeling_lip,
  blk_primate_fingernail_leading_edge) and blk_lyssa_stiffening_core_in_tongue_tip.
  What this card adds is measured numbers for a bird version - plate 13x10 mm, skin
  0.229 mm with a 0.076 mm hard sublayer, i.e. a 1:3 stiffness-layer ratio - and the
  ortho/para keratin contrast, which says a printed pad can vary hardness across one
  continuous surface instead of joining two materials. Also worth flagging to the
  orchestrator: the goose paper puts Herbst corpuscles exactly under this hard plate,
  so a printed version is the natural home for a sensing pocket (cf. pad_pocket /
  blk_human_palmar_pad_with_foam_core). Print scale 30-45 mm chosen so the hard skin
  can be 3+ nozzle widths while the plate still spans most of a fingertip face; nothing
  printed in any source.'
provenance:
  query: duck bill lamellae filter feeding morphology
  seed: z006
  source: openalex
  worker: z006
  batch: 2
---

# Duck lingual nail hard-backed soft tip

Organism: Anas platyrhynchos f. domestica (domestic duck); Anser anser f. domestica (domestic goose) for comparison.

Structure. A flat, triangular, white horny plate - the lingual nail - sits on the ventral face of the spatula-shaped tongue apex, its edges projecting forward and to the sides; average length 13 mm and width 10 mm. It is orthokeratinized epithelium about 229 um thick of which the outer keratin layer is 76 um, whereas the dorsal face of the same apex carries softer parakeratinized epithelium, with fat and cartilage behind it.

Function. It is the working surface for pecking, an exoskeleton for an otherwise soft tongue apex so the tip can push, prise and place items without collapsing. In the goose the same region is loaded with Herbst corpuscles, so the plate also positions the animal's own sense organs relative to what is being grasped.

Mechanism. A stiff thin shell bonded to a thick compliant substrate: the keratin plate carries compression and point load while the fat cushion and entoglossal cartilage behind it keep the assembly from bending through. The two epithelia differ only in how keratin is retained (ortho = nuclei lost, hard and smooth; para = nuclei retained, tougher and more flexible), so hardness is graded across one continuous skin rather than joined at a seam.

Scale: organism 10 to 13 mm; proposed brick 30 to 45 mm.

References:
- Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos f. domestica, Anatidae): LM and SEM study (2016), doi:10.1007/s00435-016-0302-2
- Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f. Domestica) (2011), doi:10.1002/ar.21447
- Biomechanics illuminates form-function relationships in bird bills (2023), doi:10.1242/jeb.245171

Notes. Overlap: blk_duck_tongue_papillae_filter_brush and blk_duck_tongue_median_groove_debris_channel are the same organ but different mechanisms; the functional twins in the library are blk_fingernail_plate_behind_the_pad, the tip_nail_scoop family (blk_nail_backed_slanted_peeling_lip, blk_primate_fingernail_leading_edge) and blk_lyssa_stiffening_core_in_tongue_tip. What this card adds is measured numbers for a bird version - plate 13x10 mm, skin 0.229 mm with a 0.076 mm hard sublayer, i.e. a 1:3 stiffness-layer ratio - and the ortho/para keratin contrast, which says a printed pad can vary hardness across one continuous surface instead of joining two materials. Also worth flagging to the orchestrator: the goose paper puts Herbst corpuscles exactly under this hard plate, so a printed version is the natural home for a sensing pocket (cf. pad_pocket / blk_human_palmar_pad_with_foam_core). Print scale 30-45 mm chosen so the hard skin can be 3+ nozzle widths while the plate still spans most of a fingertip face; nothing printed in any source.
