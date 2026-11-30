---
id: blk_graded_mineral_shell_on_tooth_cusp
name: Graded mineral shell on tooth cusp
organism: Acanthopleura hirtosa (Australian chiton, class Polyplacophora)
structure: 'Major lateral radula tooth: a curved cusp built on an alpha-chitin organic
  matrix, with iron oxides concentrated in an outer band on the posterior (cutting)
  face - 6-line ferrihydrite laid down first, then magnetite, with goethite at later
  stages - around a calcium apatite core. In the same animal''s relative Acanthopleura
  echinata the core is apatite, whereas Cryptochiton stelleri runs a hydrated iron
  phosphate core instead.'
function: 'It rasps algae and biofilm off rock as the hardest biomineral known in
  an animal, and it is abrasion-resistant and self-sharpening: the tool keeps its
  edge while being worn. The hard band takes the contact, the softer interior carries
  the bending load.'
mechanism: 'Mineral fraction rises from core to the wear-facing band, so the body
  wears back faster than the cap and the geometry of the cutting edge is regenerated
  as the tooth is consumed - differential wear rather than a shaped edge. A printed
  brick keeps the same logic with a hard shell (mineral-filled or rigid filament)
  over a compliant core, so the wear face stays sharp on a curved surface. The cap
  is one-sided (posterior only), which makes the element directionally sensitive:
  it cuts on the drag stroke and slides on the return.'
bio_scale_mm:
- 0.02
- 0.2
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: mineral phases stacked across the cusp section
  min: 3
  max: 4
  unit: phases
  note: magnetite, goethite and calcium apatite in the mature cusp, plus the ferrihydrite
    precursor (McCoey 2019)
- name: hard-band coverage of the cusp surface
  min: 0.1
  max: 0.4
  unit: fraction of surface
  note: not given numerically; the source maps the iron phase as a posterior band
    plus a thin outer coat, so one face only
- name: bio cusp half-width
  min: 0.02
  max: 0.2
  unit: mm
  note: bracketed from the 20 um and 40 um scale bars on whole-tooth images in McCoey
    2019; the paper states no explicit tooth length
- name: printed hard-skin thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: 'design proposal: 2-8 perimeter walls on a 0.4 mm nozzle so the hard face
    survives repeated scraping'
- name: printed wear-face rake angle
  min: 20
  max: 70
  unit: deg
  note: design proposal, not source-reported; set to match the posterior band meeting
    the surface on the drag stroke
- name: printed skin-to-core stiffness contrast
  min: 3
  max: 20
  unit: x
  note: design proposal; in the animal the contrast is mineral fraction, in a print
    it is two filaments or two filler loadings
references:
- doi: 10.48550/arxiv.1902.09637
  arxiv: null
  title: Quantum magnetic imaging of iron biomineralisation in teeth of the chiton
    Acanthopleura hirtosa
  year: 2019
  resolved: true
tags:
- scrape
- wipe
- clean
- conform
confidence: 0.68
status: parked
restricted: false
notes: 'Overlap: strongest with blk_chiton_magnetite_capped_self_sharpening and blk_graded_goethite_tooth_leading_edge,
  and it also repeats the tip idea of blk_mineralized_radular_tooth_working_tips.
  What it adds is a citable primary source (10.48550/arxiv.1902.09637, read in full
  text) for the one-sided, phase-stacked gradient and for the fact that the cap sits
  on the posterior face only, which is what makes the element directional. Doubt:
  an FDM print cannot reach a real hardness gradient in one material; the honest version
  is two materials or a filled/unfilled pair, so confidence is capped below 0.7. The
  Murdoch theses behind this seed (Shaw 2007, Brooker 2006, both doi null in the hit
  record) carry the row-13 mineralisation onset and the limonite/lepidocrocite/apatite
  core variation but cannot be cited under this schema. print_scale_mm chosen as a
  fingertip insert that spans a 40 mm curved surface, well above bio scale because
  print resolution cannot follow a 50 um band. Iron-oxide rather than carbonate teeth
  are also worth noting for a cleaning gripper: acidic duty should not etch the analogy''s
  wear face, though I did not read a paper that tests this.'
provenance:
  query: chiton radula teeth mineralised
  seed: z012
  source: openalex
  worker: z012
  batch: 2
---

# Graded mineral shell on tooth cusp

Organism: Acanthopleura hirtosa (Australian chiton, class Polyplacophora).

Structure. Major lateral radula tooth: a curved cusp built on an alpha-chitin organic matrix, with iron oxides concentrated in an outer band on the posterior (cutting) face - 6-line ferrihydrite laid down first, then magnetite, with goethite at later stages - around a calcium apatite core. In the same animal's relative Acanthopleura echinata the core is apatite, whereas Cryptochiton stelleri runs a hydrated iron phosphate core instead.

Function. It rasps algae and biofilm off rock as the hardest biomineral known in an animal, and it is abrasion-resistant and self-sharpening: the tool keeps its edge while being worn. The hard band takes the contact, the softer interior carries the bending load.

Mechanism. Mineral fraction rises from core to the wear-facing band, so the body wears back faster than the cap and the geometry of the cutting edge is regenerated as the tooth is consumed - differential wear rather than a shaped edge. A printed brick keeps the same logic with a hard shell (mineral-filled or rigid filament) over a compliant core, so the wear face stays sharp on a curved surface. The cap is one-sided (posterior only), which makes the element directionally sensitive: it cuts on the drag stroke and slides on the return.

Scale: organism 0.02 to 0.2 mm; proposed brick 12 to 40 mm.

References:
- Quantum magnetic imaging of iron biomineralisation in teeth of the chiton Acanthopleura hirtosa (2019), doi:10.48550/arxiv.1902.09637

Notes. Overlap: strongest with blk_chiton_magnetite_capped_self_sharpening and blk_graded_goethite_tooth_leading_edge, and it also repeats the tip idea of blk_mineralized_radular_tooth_working_tips. What it adds is a citable primary source (10.48550/arxiv.1902.09637, read in full text) for the one-sided, phase-stacked gradient and for the fact that the cap sits on the posterior face only, which is what makes the element directional. Doubt: an FDM print cannot reach a real hardness gradient in one material; the honest version is two materials or a filled/unfilled pair, so confidence is capped below 0.7. The Murdoch theses behind this seed (Shaw 2007, Brooker 2006, both doi null in the hit record) carry the row-13 mineralisation onset and the limonite/lepidocrocite/apatite core variation but cannot be cited under this schema. print_scale_mm chosen as a fingertip insert that spans a 40 mm curved surface, well above bio scale because print resolution cannot follow a 50 um band. Iron-oxide rather than carbonate teeth are also worth noting for a cleaning gripper: acidic duty should not etch the analogy's wear face, though I did not read a paper that tests this.
