---
id: blk_filament_felt_carrying_cirri
name: Filament-felt carrying cirri
organism: Vulcanolepas verenae (deep-sea vent stalked barnacle), with V. osheai and
  V. buckeridgei
structure: The posterior cirri (III-VI) bear very long simple setae, about ten times
  the length of the individual segment they grow from and extending more than 3 mm,
  with two pairs of short setae plus bundles of long setae at the distal end of intermediate
  segments. Each intermediate segment carries a line or scatter of lateral spines,
  and the distal third of the rami is flattened so that segment width is twice its
  height; the whole setal frame is coated with a mat of filamentous chemoautotrophic
  bacteria.
function: 'This barnacle farms its food on its own feeding appendages: it cultivates
  the filamentous bacterial mat on the cirri and crops it off, so the appendage has
  to grow and hold a fibre layer rather than strain particles out of the water.'
mechanism: 'Retention, not fine filtering: widely spaced long bristles build a low-solidity
  volume that entangling filaments hang inside, so the drag stays small in vent flow
  while the felt does the capture. The lateral spine rows and the flattened distal
  segments act as anchors and baffles that stop the mat migrating off the tip, and
  the setal bundles near each segment''s distal end renew the fixing points along
  the appendage. Because the filtering element is a separable mat, the appendage is
  effectively a replaceable media carrier.'
bio_scale_mm:
- 3.0
- 12.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: seta_length_bio
  min: 3
  max: 3.5
  unit: mm
  note: Reported as setae extending up to more than 3 mm on cirri III-VI; the paper
    gives no exact maximum
- name: seta_to_segment_length_ratio
  min: 8
  max: 10
  unit: ratio
  note: About 10 times the length of an individual segment, cirri III-VI
- name: segment_width_to_length_proximal
  min: 2
  max: 2
  unit: ratio
  note: Cirrus I proximal segments are twice as wide as long (protuberant)
- name: segment_width_to_length_distal
  min: 0.5
  max: 0.5
  unit: ratio
  note: Cirrus I rami become antenniform distally; the flattened distal segments of
    cirri IV-VI are twice as wide as high
- name: printed_bristle_length
  min: 12
  max: 25
  unit: mm
  note: Proposal; sparse long bristles, roughly 4-8x the biological seta
- name: printed_bristle_pitch
  min: 6
  max: 12
  unit: mm
  note: Proposal; deliberately wide so the bristles build volume instead of a mesh
- name: printed_media_felt_thickness
  min: 2
  max: 6
  unit: mm
  note: Proposal; loose fibre or scouring felt retained between the bristle rows
- name: printed_barb_row_spacing
  min: 3
  max: 8
  unit: mm
  note: Proposal for the segment spine rows that anchor the felt; the source reports
    a line of spines with no count or pitch
references:
- doi: 10.1007/s12526-020-01144-x
  arxiv: null
  title: A new deep-sea hot vent stalked barnacle from the Mariana Trough with notes
    on the feeding ecology of Vulcanolepas
  year: 2021
  resolved: true
- doi: 10.1186/s42523-020-00058-0
  arxiv: null
  title: Characterizing the cirri and gut microbiomes of the intertidal barnacle Semibalanus
    balanoides
  year: 2020
  resolved: true
tags:
- capture
- brush
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'New content for the library, and the closest card to the carrying-cleaning-media
  end of the brief: a printed bristled segment whose capture element is a replaceable
  felt or fibre bundle held by barb rows, which can be re-loaded with abrasive or
  absorbent media instead of being moulded integrally. Overlaps pad_bristle and the
  media-handling class; it does not overlap anything in the promoted set. bio_scale_mm
  is a compromise and should be read as approximate: 3 mm is the reported setal reach,
  12 mm is my read of the cirrus-plus-setae length off the 1 cm scale bar on the whole-animal
  figure, which is not a stated number. fdm_evidence empty - nothing here was printed.
  Brown 2020 is cited only as context that the cirri carry a microbial community distinct
  from the gut and responsive to microhabitat, i.e. the felt is a real replaceable
  surface layer; it contributes no geometry. The two hits for this paper (02.txt and
  03.txt) are the same article with the same DOI, so it is referenced once.'
provenance:
  query: barnacle cirri feeding net
  seed: s103
  source: s2
  worker: s103
  batch: 1
---

# Filament-felt carrying cirri

Organism: Vulcanolepas verenae (deep-sea vent stalked barnacle), with V. osheai and V. buckeridgei.

Structure. The posterior cirri (III-VI) bear very long simple setae, about ten times the length of the individual segment they grow from and extending more than 3 mm, with two pairs of short setae plus bundles of long setae at the distal end of intermediate segments. Each intermediate segment carries a line or scatter of lateral spines, and the distal third of the rami is flattened so that segment width is twice its height; the whole setal frame is coated with a mat of filamentous chemoautotrophic bacteria.

Function. This barnacle farms its food on its own feeding appendages: it cultivates the filamentous bacterial mat on the cirri and crops it off, so the appendage has to grow and hold a fibre layer rather than strain particles out of the water.

Mechanism. Retention, not fine filtering: widely spaced long bristles build a low-solidity volume that entangling filaments hang inside, so the drag stays small in vent flow while the felt does the capture. The lateral spine rows and the flattened distal segments act as anchors and baffles that stop the mat migrating off the tip, and the setal bundles near each segment's distal end renew the fixing points along the appendage. Because the filtering element is a separable mat, the appendage is effectively a replaceable media carrier.

Scale: organism 3 to 12 mm; proposed brick 50 to 110 mm.

References:
- A new deep-sea hot vent stalked barnacle from the Mariana Trough with notes on the feeding ecology of Vulcanolepas (2021), doi:10.1007/s12526-020-01144-x
- Characterizing the cirri and gut microbiomes of the intertidal barnacle Semibalanus balanoides (2020), doi:10.1186/s42523-020-00058-0

Notes. New content for the library, and the closest card to the carrying-cleaning-media end of the brief: a printed bristled segment whose capture element is a replaceable felt or fibre bundle held by barb rows, which can be re-loaded with abrasive or absorbent media instead of being moulded integrally. Overlaps pad_bristle and the media-handling class; it does not overlap anything in the promoted set. bio_scale_mm is a compromise and should be read as approximate: 3 mm is the reported setal reach, 12 mm is my read of the cirrus-plus-setae length off the 1 cm scale bar on the whole-animal figure, which is not a stated number. fdm_evidence empty - nothing here was printed. Brown 2020 is cited only as context that the cirri carry a microbial community distinct from the gut and responsive to microhabitat, i.e. the felt is a real replaceable surface layer; it contributes no geometry. The two hits for this paper (02.txt and 03.txt) are the same article with the same DOI, so it is referenced once.
