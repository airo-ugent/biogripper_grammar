---
id: blk_yucca_marginal_spiral_filaments
name: Yucca marginal spiral filaments
organism: Yucca filamentosa (Adam's needle)
structure: As the leaf matures its epidermis splits along the margin and exfoliates
  into loose curly white filaments, which are fibre bundles whose secondary walls
  are thickened in a helix.
function: 'The filaments form a hairy mat along the leaf edge. People comb them out
  and spin them: the cited study rated Adam''s needle yarn moderately acceptable for
  appearance, texture and durability by 25 faculty, weavers and yarn-centre staff.'
mechanism: Helical secondary-wall thickening makes a freed fibre curl and spring back
  instead of lying straight, so a bundle of them interlocks, holds bulk and resists
  bending in any direction. That is the same entanglement that makes a needle-punched
  felt thick and porous, and a pressed mat of curled filaments keeps many small contact
  points while trapping loose fibres and particles between them. A printed analogue
  is a pad of coiled or spring-backed bristles rather than straight ones.
bio_scale_mm:
- 50.0
- 300.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: filament_diameter_mm
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed print range; neither source gives a geometry. Below 0.4 mm a coiled
    bristle cannot be laid down on a 0.4 mm nozzle
- name: helix_pitch_mm
  min: 2
  max: 10
  unit: mm
  note: proposed; the set of the curl, what makes the bristle springy in every direction
- name: pile_height_mm
  min: 5
  max: 20
  unit: mm
  note: proposed free length of a coiled bristle before it seats fully
- name: bristle_areal_density
  min: 5
  max: 40
  unit: per cm2
  note: proposed; entangling mat versus sparse springy brush
- name: fibre_length_mm
  min: 20
  max: 100
  unit: mm
  note: mean fibre length governs carding and needle-punch outcomes (Badara 2024 measured
    length, short-fibre content and diameter for four recycled fractions); reported
    as a material parameter, not a print one
references:
- doi: 10.58806/ijirme.2024.v3i6n10
  arxiv: null
  title: Development and Acceptability of Yarn from Adams Needle (Yucca Filamentosa)
    Plant as Vegan Textile
  year: 2024
  resolved: true
- doi: 10.1177/00405175241302482
  arxiv: null
  title: 'Mechanically recycled textile fibers in carded and needle-punched non-wovens:
    Implications on processability, structure, and performance'
  year: 2024
  resolved: true
tags:
- brush
- capture
- clean
- wipe
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'LOW-PRIORITY CARD, kept and flagged rather than hidden. The Yucca source is
  a human-subjects acceptability survey (Likert ratings, 25 respondents) and contains
  no geometry, no mechanics and no print route; the helical-thickening claim is general
  plant anatomy and needs a fibre-morphology reference before anyone cites it. It
  is here only because a COILED bristle is a distinct printable texture from a straight
  one and pad_bristle still has no source card at all - a helical toolpath in TPU
  on a 30-70 mm patch is the one testable idea. Overlap: pad_bristle, debris capture
  (s107/s111), and the needle-punch entangling card above. Do not promote without
  a real mechanics source.'
provenance:
  query: needle gripper textile
  seed: s191
  source: s2
  worker: s191
  batch: 1
---

# Yucca marginal spiral filaments

Organism: Yucca filamentosa (Adam's needle).

Structure. As the leaf matures its epidermis splits along the margin and exfoliates into loose curly white filaments, which are fibre bundles whose secondary walls are thickened in a helix.

Function. The filaments form a hairy mat along the leaf edge. People comb them out and spin them: the cited study rated Adam's needle yarn moderately acceptable for appearance, texture and durability by 25 faculty, weavers and yarn-centre staff.

Mechanism. Helical secondary-wall thickening makes a freed fibre curl and spring back instead of lying straight, so a bundle of them interlocks, holds bulk and resists bending in any direction. That is the same entanglement that makes a needle-punched felt thick and porous, and a pressed mat of curled filaments keeps many small contact points while trapping loose fibres and particles between them. A printed analogue is a pad of coiled or spring-backed bristles rather than straight ones.

Scale: organism 50 to 300 mm; proposed brick 30 to 70 mm.

References:
- Development and Acceptability of Yarn from Adams Needle (Yucca Filamentosa) Plant as Vegan Textile (2024), doi:10.58806/ijirme.2024.v3i6n10
- Mechanically recycled textile fibers in carded and needle-punched non-wovens: Implications on processability, structure, and performance (2024), doi:10.1177/00405175241302482

Notes. LOW-PRIORITY CARD, kept and flagged rather than hidden. The Yucca source is a human-subjects acceptability survey (Likert ratings, 25 respondents) and contains no geometry, no mechanics and no print route; the helical-thickening claim is general plant anatomy and needs a fibre-morphology reference before anyone cites it. It is here only because a COILED bristle is a distinct printable texture from a straight one and pad_bristle still has no source card at all - a helical toolpath in TPU on a 30-70 mm patch is the one testable idea. Overlap: pad_bristle, debris capture (s107/s111), and the needle-punch entangling card above. Do not promote without a real mechanics source.
