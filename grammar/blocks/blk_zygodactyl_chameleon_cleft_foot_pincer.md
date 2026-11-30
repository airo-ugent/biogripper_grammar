---
id: blk_zygodactyl_chameleon_cleft_foot_pincer
name: Zygodactyl chameleon cleft-foot pincer
organism: Chamaeleo calyptratus (veiled chameleon), family Chamaeleonidae - hand and
  foot autopodium
structure: 'The foot is split down its midline into two opposed bundles of digits
  that stay joined by their shared interdigital skin: on the foot digits I-II medially
  and III-IV-V laterally, on the hand the grouping is reversed to I-II-III and IV-V.
  Behind the cleft the wrist or ankle keeps only a few, unusually large cartilage-bone
  elements instead of the many small carpals of a generalised lizard.'
function: It is a clamp that rings a branch and holds the animal's whole mass while
  it reaches with the other limbs. Diaz and Trainor report that chameleons achieve
  arboreal security by this branch grasping rather than by claws or skin specialisations
  as geckos and anoles do.
mechanism: Because the digits of a bundle are webbed together, one bundle behaves
  as a single thick curved jaw, so one flexor group closes several digits at once
  and spreads contact load along a continuous arch instead of along separate tips.
  The two bundles oppose across the cleft and their inner faces close into a near-complete
  ring around a rod, and the enlarged mesopodial elements form a ball-and-socket with
  the forearm so the whole clamp can roll to line up with a slanted perch.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: digits fused per bundle (medial, lateral)
  min: null
  max: null
  unit: count
  note: foot (2,3) and hand (3,2) in Chamaeleo calyptratus, Diaz and Trainor 2015
    - print the two as a handed, interchangeable pair
- name: cleft angle between the two bundles
  min: 40
  max: 120
  unit: deg
  note: proposed sweep; the source describes the cleft but gives no angle
- name: inner arch radius
  min: 3
  max: 20
  unit: mm
  note: proposed; sets the perch radius at which the two bundles first touch
- name: wrap arc per bundle
  min: 120
  max: 320
  unit: deg
  note: proposed; near 320 deg the ring closes and the grasp becomes form-closed on
    a rod
- name: web height between fused digits
  min: 20
  max: 90
  unit: '% of bundle length'
  note: interdigital tissue is retained in the animal; sweep how far up the digits
    to fuse into one面 face
- name: bundle length along the perch axis
  min: 8
  max: 35
  unit: mm
  note: proposed; longer gives more contact area and more torsional resistance about
    the branch
- name: wall thickness of the printed bundle
  min: 1.5
  max: 6
  unit: mm
  note: proposed for a 0.4 mm nozzle in TPU
references:
- doi: 10.1186/s12862-015-0464-4
  arxiv: null
  title: Hand/foot splitting and the 're-evolution' of mesopodial skeletal elements
    during the evolution and radiation of chameleons
  year: 2015
  resolved: true
- doi: 10.1038/s41598-025-20357-3
  arxiv: null
  title: A new twist in the evolution of chameleons uncovers an extremely specialized
    optic nerve morphology
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: nearest existing brick is blk_v_cleft_circumvertical_grasp_wrap (arboreal
  primate cleft between opposing digits) - this is the reptile convergent and it adds
  two things that brick lacks: the asymmetric digit grouping (foot 2+3 against hand
  3+2), which argues for a handed pair of swap-in bricks on the same root, and the
  fused interdigital web that makes each bundle one continuous face rather than separate
  fingers. Also adjacent to blk_opposed_flexible_claw_spine_foot_element (Serica orientalis)
  and to the pad_plain wrap family. The Collins et al. 2025 hit is cited only for
  its list of chameleon features including grasping hands and feet, not for the foot
  mechanics. UNCERTAINTY: bio_scale_mm is my estimate for a veiled-chameleon autopodium
  - no source in this seed reports a millimetre dimension for the foot, and no source
  printed a foot, hence empty evidence lists. Confidence is high only for the shape
  (two opposed compliant TPU bundles around a rod is routine in this library), not
  for any force claim. CAUTION: the ''gripping rather than claws or epidermal modifications''
  line in Diaz and Trainor conflicts with Spinner et al. 2014, which measures working
  subdigital setae on the same species, so do not print this brick without the friction
  face of the setae card.'
provenance:
  query: chameleon foot grasping
  seed: b027
  source: openalex
  worker: b027
  batch: 3
---

# Zygodactyl chameleon cleft-foot pincer

Organism: Chamaeleo calyptratus (veiled chameleon), family Chamaeleonidae - hand and foot autopodium.

Structure. The foot is split down its midline into two opposed bundles of digits that stay joined by their shared interdigital skin: on the foot digits I-II medially and III-IV-V laterally, on the hand the grouping is reversed to I-II-III and IV-V. Behind the cleft the wrist or ankle keeps only a few, unusually large cartilage-bone elements instead of the many small carpals of a generalised lizard.

Function. It is a clamp that rings a branch and holds the animal's whole mass while it reaches with the other limbs. Diaz and Trainor report that chameleons achieve arboreal security by this branch grasping rather than by claws or skin specialisations as geckos and anoles do.

Mechanism. Because the digits of a bundle are webbed together, one bundle behaves as a single thick curved jaw, so one flexor group closes several digits at once and spreads contact load along a continuous arch instead of along separate tips. The two bundles oppose across the cleft and their inner faces close into a near-complete ring around a rod, and the enlarged mesopodial elements form a ball-and-socket with the forearm so the whole clamp can roll to line up with a slanted perch.

Scale: organism 8 to 30 mm; proposed brick 30 to 80 mm.

References:
- Hand/foot splitting and the 're-evolution' of mesopodial skeletal elements during the evolution and radiation of chameleons (2015), doi:10.1186/s12862-015-0464-4
- A new twist in the evolution of chameleons uncovers an extremely specialized optic nerve morphology (2025), doi:10.1038/s41598-025-20357-3

Notes. OVERLAP: nearest existing brick is blk_v_cleft_circumvertical_grasp_wrap (arboreal primate cleft between opposing digits) - this is the reptile convergent and it adds two things that brick lacks: the asymmetric digit grouping (foot 2+3 against hand 3+2), which argues for a handed pair of swap-in bricks on the same root, and the fused interdigital web that makes each bundle one continuous face rather than separate fingers. Also adjacent to blk_opposed_flexible_claw_spine_foot_element (Serica orientalis) and to the pad_plain wrap family. The Collins et al. 2025 hit is cited only for its list of chameleon features including grasping hands and feet, not for the foot mechanics. UNCERTAINTY: bio_scale_mm is my estimate for a veiled-chameleon autopodium - no source in this seed reports a millimetre dimension for the foot, and no source printed a foot, hence empty evidence lists. Confidence is high only for the shape (two opposed compliant TPU bundles around a rod is routine in this library), not for any force claim. CAUTION: the 'gripping rather than claws or epidermal modifications' line in Diaz and Trainor conflicts with Spinner et al. 2014, which measures working subdigital setae on the same species, so do not print this brick without the friction face of the setae card.
