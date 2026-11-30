---
id: blk_bridged_bristle_tuft_freed_by_cutting
name: Bridged bristle tuft freed by cutting
organism: None reported (two-end bridged hair arrays, printed as bridges then cut
  free and heat-curled)
structure: Hairs printed as bridges stretched between two anchors, so every strand
  is fixed at both ends while the print runs and none can sag or be knocked over;
  the wall or ring carrying the far ends is then cut away and the freed tuft is deformed
  with hot air to give curl.
function: A dense, tough brush face that survives being pushed, and can be post-formed
  into a swept lip - a bristle field that does not need the hot end to dodge finished
  hairs.
mechanism: Two-end fixity turns each hair into a taut beam, so it deflects only under
  much more load than a cantilever of the same strand, and roots can be packed to
  a density drag-stringing cannot reach. Cutting one set of roots afterwards converts
  the bridge field back into a cantilever brush, which is the price paid for printing
  it robustly.
bio_scale_mm:
- 10.0
- 200.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- bridged hair fields ('fiber bridging') printed as nozzle-orifice-thick strands on
  FDM machines, with the tuft cut free afterwards, surveyed in Takahashi 2019
- bridged mane of a lion model, FDM, separated from the print wall and heat-gun deformed,
  surveyed in Takahashi 2019
- high-density hair combining Gcode-drawn 0.08 mm strands with two-end bridge fixity,
  printed then cut, Takahashi 2019 (author's own earlier work, cited as its ref 10
  and not read here)
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: strand diameter
  min: 0.08
  max: 0.4
  unit: mm
  note: nozzle-orifice scale for ordinary bridging; 0.08 mm only in the Gcode-controlled
    dense variant
- name: root fixity
  min: 2
  max: 2
  unit: ends
  note: both ends anchored during printing, one end cut free afterwards - the whole
    point of the variant
- name: bridge span
  min: 10
  max: 200
  unit: mm
  note: printed tuft depth; must land on real anchors, and the anchors are waste to
    cut away (the pappus print discarded its ring and pillar)
- name: hair density
  min: null
  max: null
  unit: null
  note: 'reported only qualitatively: bridged hair is ''one-hair-thick'' and limited,
    the Gcode variant reaches high density'
- name: post-process heat forming
  min: null
  max: null
  unit: null
  note: heat gun or hair dryer over a former cup; the source used two nested cups
    to curl hairs inward
references:
- doi: 10.3756/artsci.18.87
  arxiv: null
  title: 3D Printed Dandelion Cotton using a Printing Technique of Fused Deposition
    Modeling
  year: 2019
  resolved: true
- doi: 10.1145/2807442.2807484
  arxiv: null
  title: 3D Printed Hair
  year: 2015
  resolved: true
tags:
- brush
- wipe
- clean
- scrape
confidence: 0.6
status: merged
restricted: false
notes: 'OVERLAP: closest to ''Long-span bridged brush tuft'' (blk_long_span_bridged_brush_tuft)
  and ''Wavy steep-set hair loop substrate'' (blk_wavy_steep_set_hair_loop_substrate,
  verified at experiments/scout/batch-03/bricks.json:8491); if the curator already
  has a bridged-tuft brick, this card''s only new content is the fixity/density/cutting
  trade table and the heat-forming step, so it is the first candidate to drop. The
  three FDM items above are artist and workshop practice described in Takahashi 2019
  (Drooloop flowers, Leonard''s fiber bridging, the ''Hairy lion'' model), not peer-reviewed
  prints - attribute the recipe to the survey, not to the makers. Takahashi 2019 also
  contrasts resin (stereolithographic) hair printing, Cilllia, as its ref 11: that
  route stacks hairs vertically and cannot easily lay them flat, so it is not FDM
  evidence and I did not read it. No TPU print in any source here.'
provenance:
  query: 3D printed hair fused deposition modeling
  seed: p016
  source: openalex
  worker: p016
  batch: 3
---

# Bridged bristle tuft freed by cutting

Organism: None reported (two-end bridged hair arrays, printed as bridges then cut free and heat-curled).

Structure. Hairs printed as bridges stretched between two anchors, so every strand is fixed at both ends while the print runs and none can sag or be knocked over; the wall or ring carrying the far ends is then cut away and the freed tuft is deformed with hot air to give curl.

Function. A dense, tough brush face that survives being pushed, and can be post-formed into a swept lip - a bristle field that does not need the hot end to dodge finished hairs.

Mechanism. Two-end fixity turns each hair into a taut beam, so it deflects only under much more load than a cantilever of the same strand, and roots can be packed to a density drag-stringing cannot reach. Cutting one set of roots afterwards converts the bridge field back into a cantilever brush, which is the price paid for printing it robustly.

Scale: organism 10 to 200 mm; proposed brick 15 to 40 mm.

FDM evidence:
- bridged hair fields ('fiber bridging') printed as nozzle-orifice-thick strands on FDM machines, with the tuft cut free afterwards, surveyed in Takahashi 2019
- bridged mane of a lion model, FDM, separated from the print wall and heat-gun deformed, surveyed in Takahashi 2019
- high-density hair combining Gcode-drawn 0.08 mm strands with two-end bridge fixity, printed then cut, Takahashi 2019 (author's own earlier work, cited as its ref 10 and not read here)

References:
- 3D Printed Dandelion Cotton using a Printing Technique of Fused Deposition Modeling (2019), doi:10.3756/artsci.18.87
- 3D Printed Hair (2015), doi:10.1145/2807442.2807484

Notes. OVERLAP: closest to 'Long-span bridged brush tuft' (blk_long_span_bridged_brush_tuft) and 'Wavy steep-set hair loop substrate' (blk_wavy_steep_set_hair_loop_substrate, verified at experiments/scout/batch-03/bricks.json:8491); if the curator already has a bridged-tuft brick, this card's only new content is the fixity/density/cutting trade table and the heat-forming step, so it is the first candidate to drop. The three FDM items above are artist and workshop practice described in Takahashi 2019 (Drooloop flowers, Leonard's fiber bridging, the 'Hairy lion' model), not peer-reviewed prints - attribute the recipe to the survey, not to the makers. Takahashi 2019 also contrasts resin (stereolithographic) hair printing, Cilllia, as its ref 11: that route stacks hairs vertically and cannot easily lay them flat, so it is not FDM evidence and I did not read it. No TPU print in any source here.
