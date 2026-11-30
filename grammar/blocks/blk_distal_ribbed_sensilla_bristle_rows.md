---
id: blk_distal_ribbed_sensilla_bristle_rows
name: Distal ribbed sensilla bristle rows
organism: 'Maniola jurtina (meadow brown, Nymphalidae: Satyrinae)'
structure: The distal region of the proboscis carries dense rows of styloconic sensilla,
  each a long ribbed quill raised on a short nail, while longer chaetico trichoid
  bristles of various lengths scatter over the rest of the shaft.
function: The bristles contact-test the surface the probe touches, so the animal extends
  its coil only where liquid is worth taking, and they are placed where a narrow floral
  tube is first entered.
mechanism: Each bristle is a slender compliant cantilever on a short socket, and six
  flat ridges run its quill, stiffening it against buckling when the tip is pressed
  against a wall. Concentrating the array distally puts contact detection where the
  probe first touches, leaving the proximal shaft smooth enough to coil and flex freely.
bio_scale_mm:
- 1.0
- 6.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: ribs per bristle
  min: 6
  max: 6
  unit: count
  note: pluricarinate styloconia with six flat protrusions on the quill (SEM)
- name: bristle quill to nail length
  min: 3
  max: 3
  unit: ratio
  note: quill long, nail relatively short as described; absolute lengths in micrometres
    are not numeric in the retrieved text
- name: array extent
  min: null
  max: null
  unit: fraction of length
  note: styloconia dense only in the distal region; chaetica along the whole shaft
    - fractional extents not reported numerically
- name: bristle height, printed
  min: 1.5
  max: 6
  unit: mm
  note: 'my proposal, not a source value: the only geometry an FDM nozzle can resolve
    is a scale-up of the array by roughly two orders of magnitude'
- name: row pitch, printed
  min: 1.5
  max: 4
  unit: mm
  note: my proposal; must exceed a 0.4 mm nozzle diameter and stay clear of the neighbouring
    bristle wall
references:
- doi: 10.17798/bitlisfen.1521246
  arxiv: null
  title: 'Micromorphology of the Proboscis Sensilla of Maniola jurtina (Linnaeus,
    1758) (Nymphalidae: Satyrinae)'
  year: 2024
  resolved: true
tags:
- reach
- brush
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Only the geometry transfers: the chemosensory function (terminal pore, receptor
  cell) cannot be printed, so the brick is a distal bristle field for contact and
  wiping inside a corner, or a mechanical proxy that pairs with pad_pocket''s embedded
  taxels. Overlap: pad_bristle (insect grooming setae and combs) - this card adds
  a lepidopteran proboscis-tip reference and the ribbed-cantilever stiffening detail,
  which the grooming-comb brick does not carry. Doubt: the retrieved page gave the
  abstract and reference list only, so no sensilla length number is quotable and bio_scale_mm
  [1,6] is my estimate for the distal bristle field of a butterfly proboscis, not
  a reported value; confidence is low because at printable scale the bristles are
  no longer the organism''s.'
provenance:
  query: butterfly proboscis coiling uncoiling
  seed: s133
  source: s2
  worker: s133
  batch: 1
---

# Distal ribbed sensilla bristle rows

Organism: Maniola jurtina (meadow brown, Nymphalidae: Satyrinae).

Structure. The distal region of the proboscis carries dense rows of styloconic sensilla, each a long ribbed quill raised on a short nail, while longer chaetico trichoid bristles of various lengths scatter over the rest of the shaft.

Function. The bristles contact-test the surface the probe touches, so the animal extends its coil only where liquid is worth taking, and they are placed where a narrow floral tube is first entered.

Mechanism. Each bristle is a slender compliant cantilever on a short socket, and six flat ridges run its quill, stiffening it against buckling when the tip is pressed against a wall. Concentrating the array distally puts contact detection where the probe first touches, leaving the proximal shaft smooth enough to coil and flex freely.

Scale: organism 1 to 6 mm; proposed brick 10 to 30 mm.

References:
- Micromorphology of the Proboscis Sensilla of Maniola jurtina (Linnaeus, 1758) (Nymphalidae: Satyrinae) (2024), doi:10.17798/bitlisfen.1521246

Notes. Only the geometry transfers: the chemosensory function (terminal pore, receptor cell) cannot be printed, so the brick is a distal bristle field for contact and wiping inside a corner, or a mechanical proxy that pairs with pad_pocket's embedded taxels. Overlap: pad_bristle (insect grooming setae and combs) - this card adds a lepidopteran proboscis-tip reference and the ribbed-cantilever stiffening detail, which the grooming-comb brick does not carry. Doubt: the retrieved page gave the abstract and reference list only, so no sensilla length number is quotable and bio_scale_mm [1,6] is my estimate for the distal bristle field of a butterfly proboscis, not a reported value; confidence is low because at printable scale the bristles are no longer the organism's.
