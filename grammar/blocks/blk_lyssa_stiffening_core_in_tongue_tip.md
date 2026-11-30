---
id: blk_lyssa_stiffening_core_in_tongue_tip
name: Lyssa stiffening core in tongue tip
organism: Felidae (clouded leopard, Katanga lion, Eurasian lynx, Pallas's cat)
structure: 'A median band of tougher tissue lying under the epithelium of the ventral
  tongue apex, within the muscle fibres: in all four wild felids examined it is dominated
  by adipose tissue, least developed relative to tongue size in the lion, and it was
  reported as hyaline cartilage sheathed in thin collagen fibres in the Persian leopard.
  Comparable ridges run along the midline of the ruminant apex, in camel described
  as a fibrous ridge a short distance behind the tip.'
function: It braces the flattened, very compliant apex so that pull from the lingual
  muscles is transmitted as protrusion and pressing instead of the tip buckling, which
  is what lets the same soft organ work as a scraper that strips meat off bone and
  as a grooming comb.
mechanism: 'A soft, nearly incompressible body carrying a stiffer internal cord makes
  tip stiffness strongly directional: stiff along the pull axis, still compliant sideways
  and against a curved surface. Loading the cord side lengthens and straightens the
  apex, so the appendage switches between a floppy probe and a load-bearing scraper
  according to which muscle set pulls, with no joint and no discrete locking element.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 45.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: core_length_mm
  min: 25
  max: 80
  unit: mm
  note: proposed; the felid paper measures lyssa length with a 0.1 mm caliper but
    the value falls outside the fetched excerpt
- name: core_dia_mm
  min: 2
  max: 8
  unit: mm
  note: proposed median spar
- name: embed_depth_pct
  min: 30
  max: 70
  unit: '% of pad thickness'
  note: sub-epithelial and intramuscular, i.e. buried, not a surface rib
- name: offset_from_tip_mm
  min: 5
  max: 30
  unit: mm
  note: the band starts behind the free tip and runs caudally toward the frenulum
- name: core_to_body_stiffness_ratio
  min: 3
  max: 20
  unit: ratio
  note: 'proposed: PETG or PLA spar in a TPU pad, or a infill step inside one part'
- name: channel_wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: TPU skin over the core, printed as one part with the channel open then closed
references:
- doi: 10.3390/biology12040516
  arxiv: null
  title: Comparative Study of Lingual Papillae, Lingual Glands and Lyssa of the Tongue
    of Selected Wild Felids (Carnivora, Felidae) in Biological Aspects
  year: 2023
  resolved: true
tags:
- stiffen
- conform
- grasp
- reach
- scrape
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Different mechanism class from the other cards in this seed (stiffness switching
  rather than surface friction), found inside a papillae query: the felid tongue''s
  scraping ability depends on a braced tip, and the brick is an embedded stiff spar
  that turns a soft pad into a pushable one, useful for a compliant wrist or a fingertip
  that must press without folding. Weakest evidence card of the six: only the abstract
  and methods of the felid paper were inside the fetched 20,000 characters, so no
  measured lyssa length or tissue modulus is available, the 10 to 60 mm bio scale
  is inferred from tongue size, and the camel fibrous ridge is described in notes
  without being a reference because its DOI is uncertain. Directional stiffness is
  a hypothesis from the geometry and needs a three-point bend test on a printed coupon
  before promotion.'
provenance:
  query: cattle tongue papillae prehension
  seed: s072
  source: openalex
  worker: s072
  batch: 1
---

# Lyssa stiffening core in tongue tip

Organism: Felidae (clouded leopard, Katanga lion, Eurasian lynx, Pallas's cat).

Structure. A median band of tougher tissue lying under the epithelium of the ventral tongue apex, within the muscle fibres: in all four wild felids examined it is dominated by adipose tissue, least developed relative to tongue size in the lion, and it was reported as hyaline cartilage sheathed in thin collagen fibres in the Persian leopard. Comparable ridges run along the midline of the ruminant apex, in camel described as a fibrous ridge a short distance behind the tip.

Function. It braces the flattened, very compliant apex so that pull from the lingual muscles is transmitted as protrusion and pressing instead of the tip buckling, which is what lets the same soft organ work as a scraper that strips meat off bone and as a grooming comb.

Mechanism. A soft, nearly incompressible body carrying a stiffer internal cord makes tip stiffness strongly directional: stiff along the pull axis, still compliant sideways and against a curved surface. Loading the cord side lengthens and straightens the apex, so the appendage switches between a floppy probe and a load-bearing scraper according to which muscle set pulls, with no joint and no discrete locking element.

Scale: organism 10 to 60 mm; proposed brick 45 to 110 mm.

References:
- Comparative Study of Lingual Papillae, Lingual Glands and Lyssa of the Tongue of Selected Wild Felids (Carnivora, Felidae) in Biological Aspects (2023), doi:10.3390/biology12040516

Notes. Different mechanism class from the other cards in this seed (stiffness switching rather than surface friction), found inside a papillae query: the felid tongue's scraping ability depends on a braced tip, and the brick is an embedded stiff spar that turns a soft pad into a pushable one, useful for a compliant wrist or a fingertip that must press without folding. Weakest evidence card of the six: only the abstract and methods of the felid paper were inside the fetched 20,000 characters, so no measured lyssa length or tissue modulus is available, the 10 to 60 mm bio scale is inferred from tongue size, and the camel fibrous ridge is described in notes without being a reference because its DOI is uncertain. Directional stiffness is a hypothesis from the geometry and needs a three-point bend test on a printed coupon before promotion.
