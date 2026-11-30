---
id: blk_armadillo_banded_plate_chain
name: Armadillo banded plate chain
organism: Dasypus novemcinctus (nine-banded armadillo)
structure: Dermal bone plates packed in transverse rows inside the skin, organised
  as five discrete assemblages (head, pectoral, banded, pelvic, tail shields) of which
  the pectoral, banded and pelvic shields articulate into one carapace. Unmineralized
  dermis between the rows is the only compliant part of the shell.
function: Shields the trunk against predation and burrowing abrasion while the animal
  still bends, twists and walks. The row-and-skin layout buys near-continuous coverage
  without a rigid tube that would lock the torso.
mechanism: Each plate row is quasi-rigid in its own plane, so bending is forced into
  the narrow skin windows between rows, where membrane strain is highest; the shell
  is therefore soft in bending but taut in in-plane tension. When the body curls,
  adjacent row edges tilt until they butt, and rotation stops by plate contact rather
  than by skin strain, so bending stiffness rises steeply with curl angle. Because
  the plates are separate stiff islands, that stiffening is recoverable and repeatable
  instead of a permanent set.
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: band_width_mm
  min: 4
  max: 14
  unit: mm
  note: printed rigid band pitch; scaled so a band is at least 3 perimeters wide at
    0.4 mm nozzle
- name: band_gap_mm
  min: 0.8
  max: 4
  unit: mm
  note: the skin window between bands; the only hinge, so it sets free-bend stiffness
- name: band_thickness_mm
  min: 1.2
  max: 4
  unit: mm
  note: stiff-island thickness; bending stiffness goes as the cube, so this is the
    main tuning knob in monolithic TPU
- name: plates_per_band
  min: 3
  max: 7
  unit: count
  note: islands per transverse row, mimicking osteoderm count; the abstract gives
    no count
- name: band_edge_chamfer_deg
  min: 0
  max: 30
  unit: deg
  note: chamfer or overlap of facing band edges; sets how smoothly the buttress engages
- name: lock_curl_deg
  min: 25
  max: 80
  unit: deg
  note: curl angle at which band edges touch and rotation stops; design target, not
    a source value
- name: bands_per_brick
  min: 2
  max: 6
  unit: count
  note: number of bands in one finger or wrist brick
- name: backing_wall_mm
  min: 0.6
  max: 2
  unit: mm
  note: continuous thin skin holding the bands in order; keeps the chain printable
    as one part
references:
- doi: 10.1002/jmor.10475
  arxiv: null
  title: Osteoderm morphology and development in the nine-banded armadillo, Dasypus
    novemcinctus (Mammalia, Xenarthra, Cingulata)
  year: 2006
  resolved: true
- doi: 10.7717/peerj.4066/fig-8
  arxiv: null
  title: 'Figure 8: Plots illustrating osteoderm count, variation, and linear measurements
    across the transverse osteoderm rows.'
  year: null
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
confidence: 0.66
status: verified
restricted: false
notes: 'Overlaps blk_fin_ray; the new content is (a) the plates as separate islands
  inside a soft membrane rather than a continuous tube wall and (b) the buttress stop
  that switches stiffness with curl angle, which is a tendon-free stiffness switch
  for a wiping or scraping finger. Also overlaps brick jamming_string, which reaches
  the same effect by friction rather than by geometry. EVIDENCE QUALITY: only the
  abstract of 10.1002/jmor.10475 was available (no full text pre-fetched for this
  seed), and it reports no counts or linear dimensions, so bio_scale_mm [5, 30] is
  an order-of-magnitude estimate for one band plus its two skin windows (whole carapace
  of order 250-350 mm) and all parameters are printed-brick proposals. 10.7717/peerj.4066/fig-8
  is cited only as the pointer to the real morphometrics: its caption names osteoderm
  count and linear measurements across transverse rows, but I saw the caption, not
  the article, so the curator must pull the numbers from the parent PeerJ paper before
  promotion. print_scale_mm [20, 70]: 20 mm is one two-band fingertip link, 70 mm
  a full finger or wrist link, i.e. the bio band pitch of order 5-10 mm scaled up
  2-3x to clear FDM resolution. Plain print argument (no source printed this): the
  whole chain prints monolithically in TPU 95A, the stiff ''plates'' being simply
  thick zones of the same filament, so island stiffness comes from the t-cubed term
  and no second material is needed; PETG or PLA bands epoxied into a printed TPU skin
  is the alternative. Leads not citable here because they arrived with empty abstracts:
  10.1002/mame.201300267 (armadillo-like flexible thermal protection system, Natali
  et al. 2013) and 10.52202/081621-0026 (flexible hard armour plates tested in bent
  versus flat configurations, 2025) both look like engineered versions of this mechanism
  and are worth a fetch on a later seed.'
provenance:
  query: armadillo osteoderm flexible armour
  seed: s045
  source: crossref
  worker: s045
  batch: 1
---

# Armadillo banded plate chain

Organism: Dasypus novemcinctus (nine-banded armadillo).

Structure. Dermal bone plates packed in transverse rows inside the skin, organised as five discrete assemblages (head, pectoral, banded, pelvic, tail shields) of which the pectoral, banded and pelvic shields articulate into one carapace. Unmineralized dermis between the rows is the only compliant part of the shell.

Function. Shields the trunk against predation and burrowing abrasion while the animal still bends, twists and walks. The row-and-skin layout buys near-continuous coverage without a rigid tube that would lock the torso.

Mechanism. Each plate row is quasi-rigid in its own plane, so bending is forced into the narrow skin windows between rows, where membrane strain is highest; the shell is therefore soft in bending but taut in in-plane tension. When the body curls, adjacent row edges tilt until they butt, and rotation stops by plate contact rather than by skin strain, so bending stiffness rises steeply with curl angle. Because the plates are separate stiff islands, that stiffening is recoverable and repeatable instead of a permanent set.

Scale: organism 5 to 30 mm; proposed brick 20 to 70 mm.

References:
- Osteoderm morphology and development in the nine-banded armadillo, Dasypus novemcinctus (Mammalia, Xenarthra, Cingulata) (2006), doi:10.1002/jmor.10475
- Figure 8: Plots illustrating osteoderm count, variation, and linear measurements across the transverse osteoderm rows. (None), doi:10.7717/peerj.4066/fig-8

Notes. Overlaps blk_fin_ray; the new content is (a) the plates as separate islands inside a soft membrane rather than a continuous tube wall and (b) the buttress stop that switches stiffness with curl angle, which is a tendon-free stiffness switch for a wiping or scraping finger. Also overlaps brick jamming_string, which reaches the same effect by friction rather than by geometry. EVIDENCE QUALITY: only the abstract of 10.1002/jmor.10475 was available (no full text pre-fetched for this seed), and it reports no counts or linear dimensions, so bio_scale_mm [5, 30] is an order-of-magnitude estimate for one band plus its two skin windows (whole carapace of order 250-350 mm) and all parameters are printed-brick proposals. 10.7717/peerj.4066/fig-8 is cited only as the pointer to the real morphometrics: its caption names osteoderm count and linear measurements across transverse rows, but I saw the caption, not the article, so the curator must pull the numbers from the parent PeerJ paper before promotion. print_scale_mm [20, 70]: 20 mm is one two-band fingertip link, 70 mm a full finger or wrist link, i.e. the bio band pitch of order 5-10 mm scaled up 2-3x to clear FDM resolution. Plain print argument (no source printed this): the whole chain prints monolithically in TPU 95A, the stiff 'plates' being simply thick zones of the same filament, so island stiffness comes from the t-cubed term and no second material is needed; PETG or PLA bands epoxied into a printed TPU skin is the alternative. Leads not citable here because they arrived with empty abstracts: 10.1002/mame.201300267 (armadillo-like flexible thermal protection system, Natali et al. 2013) and 10.52202/081621-0026 (flexible hard armour plates tested in bent versus flat configurations, 2025) both look like engineered versions of this mechanism and are worth a fetch on a later seed.
