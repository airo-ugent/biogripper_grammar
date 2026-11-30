---
id: blk_soft_epithelial_socket_per_scraper_tooth
name: Soft epithelial socket per scraper tooth
organism: Loricariidae (suckermouth armoured catfishes), teeth of the lower jaw seated
  in the gingival epithelium
structure: Teeth sit loosely in soft tissue rather than fused to bone; several species
  add a layer of soft tissue on the anterior side of the lower shaft, and a ridge
  runs along the posterior side of the tooth. The stout unicuspid teeth of the wood
  scraping Panaque nigrolineatus are the firmly anchored exception, and teeth throughout
  the family are replaced in waves from the inner side of the row.
function: Gives every tooth its own small degree of freedom so the row settles onto
  an uneven surface element by element instead of bridging it, and lets cusps worn
  flat be shed and replaced during the animals life.
mechanism: 'Compliance lives in the mounting rather than in the crown: the soft sleeve
  is a bushing around the tooth base that concentrates rotation just under the shaft
  while the crown stays stiff. The anterior soft tissue band biases the tilt direction
  of an individual tooth as the row is dragged across the substrate. Replacement turns
  wear into a consumable, so the working edge is renewed instead of being re sharpened.'
bio_scale_mm:
- 2.0
- 15.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: tooth_protrusion_mm
  min: 0.5
  max: 3
  unit: mm
  note: proposed height above the soft pad
- name: socket_sleeve_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed thickness of the compliant band around the tooth base
- name: tooth_pitch_mm
  min: 0.8
  max: 3
  unit: mm
  note: proposed spacing within one row
- name: rows_per_leaf
  min: 1
  max: 2
  unit: count
  note: source, each upper and each lower jaw bears one tooth row
- name: independent_tilt_deg
  min: 0
  max: 25
  unit: deg
  note: proposed per tooth tilt allowed by the sleeve, the source states enhanced
    mobility of individual teeth without a value
- name: pad_thickness_mm
  min: 1.5
  max: 5
  unit: mm
  note: proposed depth of the soft mounting pad
- name: replaceable_element_count
  min: 4
  max: 16
  unit: count
  note: proposed number of socketed elements per brick, swapped out when worn
references:
- doi: 10.1002/jmor.10547
  arxiv: null
  title: Morphology and development of teeth and epidermal brushes in loricariid catfishes
  year: 2007
  resolved: true
- doi: 10.1086/667532
  arxiv: null
  title: Soft Dentin Results in Unique Flexible Teeth in Scraping Catfishes
  year: 2012
  resolved: true
tags:
- scrape
- conform
- clean
confidence: 0.7
status: merged
restricted: false
notes: 'Mechanically it lets each stiff scraper element pitch independently inside
  a compliant socket and lets worn elements be replaced; it does not bend within the
  element itself, which is card 1, and it generates no stroke force, the tilt being
  only a reaction to surface profile with no restoring element described. Measured
  values: the 2007 source reports one tooth row per jaw, exquisitely curved usually
  asymmetrically bicuspid crowns, an anterior layer of soft tissue on the lower shaft
  region in several species described as a specialisation enhancing the mobility of
  individual teeth when scraping on uneven surfaces, teeth and probably the epidermal
  brushes assisting in scraping, and the first brushes appearing 2 days after the
  first exogenous feeding synchronous with complete yolk sac resorption. The 2012
  source adds that the proximal tooth portion is embedded in epithelium, that Panaque
  nigrolineatus has stout well anchored unicuspid teeth while Ancistrus triradiatus,
  Pterygoplichthys disjunctivus and Sturisoma aureum have movably attached gracile
  teeth, and that SEM shows loose embedding in soft dental epithelium with a posterior
  ridge. No size, force or stiffness value is given in either. bio_scale_mm 2 to 15
  is my estimate for the toothed span of one jaw leaf; print_scale_mm 15 to 35 chosen
  as a swappable insert strip that fits the existing tip family, pad_bristle at 8
  to 30 mm and pad_microspine at 15 to 40 mm. Overlap: pad_microspine is the closest
  brick, its hinged microspine array in soft pad and print pause hinged microspine
  array already realise an element carried in soft material, and pad_bristle shares
  the rooted taper idea; this card differs in that the element is a stiff scraper
  in a bushing rather than a hook on a printed hinge, and it brings the biological
  wear and replace argument that pairs with the existing replaceable nail lip source.
  Both evidence lists are empty, no printed version appears in either source.'
provenance:
  query: suckermouth catfish teeth scraping
  seed: a01
  source: openalex
  worker: a01
  batch: 5
---

# Soft epithelial socket per scraper tooth

Organism: Loricariidae (suckermouth armoured catfishes), teeth of the lower jaw seated in the gingival epithelium.

Structure. Teeth sit loosely in soft tissue rather than fused to bone; several species add a layer of soft tissue on the anterior side of the lower shaft, and a ridge runs along the posterior side of the tooth. The stout unicuspid teeth of the wood scraping Panaque nigrolineatus are the firmly anchored exception, and teeth throughout the family are replaced in waves from the inner side of the row.

Function. Gives every tooth its own small degree of freedom so the row settles onto an uneven surface element by element instead of bridging it, and lets cusps worn flat be shed and replaced during the animals life.

Mechanism. Compliance lives in the mounting rather than in the crown: the soft sleeve is a bushing around the tooth base that concentrates rotation just under the shaft while the crown stays stiff. The anterior soft tissue band biases the tilt direction of an individual tooth as the row is dragged across the substrate. Replacement turns wear into a consumable, so the working edge is renewed instead of being re sharpened.

Scale: organism 2 to 15 mm; proposed brick 15 to 35 mm.

References:
- Morphology and development of teeth and epidermal brushes in loricariid catfishes (2007), doi:10.1002/jmor.10547
- Soft Dentin Results in Unique Flexible Teeth in Scraping Catfishes (2012), doi:10.1086/667532

Notes. Mechanically it lets each stiff scraper element pitch independently inside a compliant socket and lets worn elements be replaced; it does not bend within the element itself, which is card 1, and it generates no stroke force, the tilt being only a reaction to surface profile with no restoring element described. Measured values: the 2007 source reports one tooth row per jaw, exquisitely curved usually asymmetrically bicuspid crowns, an anterior layer of soft tissue on the lower shaft region in several species described as a specialisation enhancing the mobility of individual teeth when scraping on uneven surfaces, teeth and probably the epidermal brushes assisting in scraping, and the first brushes appearing 2 days after the first exogenous feeding synchronous with complete yolk sac resorption. The 2012 source adds that the proximal tooth portion is embedded in epithelium, that Panaque nigrolineatus has stout well anchored unicuspid teeth while Ancistrus triradiatus, Pterygoplichthys disjunctivus and Sturisoma aureum have movably attached gracile teeth, and that SEM shows loose embedding in soft dental epithelium with a posterior ridge. No size, force or stiffness value is given in either. bio_scale_mm 2 to 15 is my estimate for the toothed span of one jaw leaf; print_scale_mm 15 to 35 chosen as a swappable insert strip that fits the existing tip family, pad_bristle at 8 to 30 mm and pad_microspine at 15 to 40 mm. Overlap: pad_microspine is the closest brick, its hinged microspine array in soft pad and print pause hinged microspine array already realise an element carried in soft material, and pad_bristle shares the rooted taper idea; this card differs in that the element is a stiff scraper in a bushing rather than a hook on a printed hinge, and it brings the biological wear and replace argument that pairs with the existing replaceable nail lip source. Both evidence lists are empty, no printed version appears in either source.
