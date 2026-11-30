---
id: blk_compliant_load_sharing_adhesive_tile
name: Compliant load-sharing adhesive tile suspension
organism: Gekko gecko (tokay gecko) used as the scaling benchmark; engineered multi-patch
  adhesive system
structure: Many small patches of directional dry adhesive, each standing on its own
  compliant element of one shared flexible backing, so no single patch can be made
  to carry more shear than its neighbours. In the animal the comparable arrangement
  is the row of lamellae across each toe - about 20 rows per foot over 5 toes - which
  the gecko curls to load and hyperextends to unload.
function: Keeps adhesive stress almost constant as bonded area grows, so a hand-sized
  patch carries a whole person, and stops one detached patch from tearing the rest
  off. For a gripper it means spreading scraping and wiping loads over several small
  replaceable tread tiles instead of one large pad that fails all at once.
mechanism: With a stiff common backing the load concentrates at the weakest or most
  defected spot and the failure runs away; a compliant suspension lets each tile settle
  to its own height and shear so the load redistributes evenly. That converts the
  gecko's own area penalty, maximum shear stress scaling as area to the minus one
  quarter, into nearly area-independent adhesion (area to the minus one fiftieth)
  over four orders of magnitude of area, and the system kept holding even when part
  of the adhesive was deliberately failed.
bio_scale_mm:
- 14.7
- 15.4
print_scale_mm:
- 20.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- tendon
parameters:
- name: bonded area demonstrated in use
  min: 14000
  max: 14000
  unit: mm2
  note: 'Hawkes 2014: 140 cm2 per hand let a 70 kg human climb vertical glass'
- name: area range over which stress held
  min: 4
  max: 4
  unit: orders of magnitude
  note: Hawkes 2014
- name: stress-area exponent, natural toe pads
  min: -0.25
  max: -0.25
  unit: dimensionless
  note: maximum shear stress proportional to A^(-1/4) for tokay gecko, as reported
    by Hawkes 2014
- name: stress-area exponent, load-shared system
  min: -0.02
  max: -0.02
  unit: dimensionless
  note: A^(-1/50) for the engineered system - the number a tile layout should aim
    to beat
- name: tile side
  min: 20
  max: 40
  unit: mm
  note: PROPOSED for a cobot fingertip; the sources give total patch area, not tile
    size
- name: lamella rows per foot / toes per foot
  min: 20
  max: 20
  unit: rows
  note: Wang 2021 Table 1 also gives 5 toes per foot; the gecko splits load over discrete
    lamellae, which is the pattern being copied
- name: suspension compliance
  min: null
  max: null
  unit: N/mm
  note: Not quantified in the material available to me; this is the parameter a printed
    template must span, most easily by varying TPU wall thickness or infill between
    tiles
references:
- doi: 10.1098/rsif.2014.0675
  arxiv: null
  title: Human climbing with efficiently scaled gecko-inspired dry adhesives
  year: 2014
  resolved: true
- doi: 10.1007/s42235-021-00088-7
  arxiv: null
  title: 'Gecko-Like Dry Adhesive Surfaces and Their Applications: A Review'
  year: 2021
  resolved: true
- doi: 10.1002/adfm.201800865
  arxiv: null
  title: 'Engineering Micropatterned Dry Adhesives: From Contact Theory to Handling
    Applications'
  year: 2018
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: adjacent to blk_tendon_loaded_adhesive_tiles_with_peel (that brick
  is about the tendon-driven peel release; this one is about the equalising backing)
  and to blk_lateral_confinement_ring_for_soft_pad, blk_spring_array_tpu_fingertip_pad,
  blk_auxetic_rib_conforming_contact_liner (compliant layers under a contact face).
  New to the library as far as I can tell from the index: an explicit rule that adhesion
  per area should stay flat as the tread grows, and that a defected tile must not
  cascade. Best FDM-realistic card in this seed - the mechanism is structural at millimetre
  scale, so a TPU or PETG printed ribbed or hatched suspension under bolt-on tread
  tiles reproduces it, which is why confidence is 0.7. Caveat: 0.7 is for the load-sharing
  function alone; it does not mean the adhesive itself prints. Hawkes 2014 is cited
  from its abstract only (the full text was not in this batch), so the exact mechanical
  implementation is not described here, only the concept and the measured scaling.
  Hensel 2018 (abstract only) supports the same design instinct from the other direction:
  for micropatterned adhesives the contact mechanics matter at least as much as surface
  energy, and substrate roughness plus long-term performance are what block handling
  applications.'
provenance:
  query: microwedge dry adhesive manufacturing
  seed: g022
  source: openalex
  worker: g022
  batch: 3
---

# Compliant load-sharing adhesive tile suspension

Organism: Gekko gecko (tokay gecko) used as the scaling benchmark; engineered multi-patch adhesive system.

Structure. Many small patches of directional dry adhesive, each standing on its own compliant element of one shared flexible backing, so no single patch can be made to carry more shear than its neighbours. In the animal the comparable arrangement is the row of lamellae across each toe - about 20 rows per foot over 5 toes - which the gecko curls to load and hyperextends to unload.

Function. Keeps adhesive stress almost constant as bonded area grows, so a hand-sized patch carries a whole person, and stops one detached patch from tearing the rest off. For a gripper it means spreading scraping and wiping loads over several small replaceable tread tiles instead of one large pad that fails all at once.

Mechanism. With a stiff common backing the load concentrates at the weakest or most defected spot and the failure runs away; a compliant suspension lets each tile settle to its own height and shear so the load redistributes evenly. That converts the gecko's own area penalty, maximum shear stress scaling as area to the minus one quarter, into nearly area-independent adhesion (area to the minus one fiftieth) over four orders of magnitude of area, and the system kept holding even when part of the adhesive was deliberately failed.

Scale: organism 14.7 to 15.4 mm; proposed brick 20 to 120 mm.

References:
- Human climbing with efficiently scaled gecko-inspired dry adhesives (2014), doi:10.1098/rsif.2014.0675
- Gecko-Like Dry Adhesive Surfaces and Their Applications: A Review (2021), doi:10.1007/s42235-021-00088-7
- Engineering Micropatterned Dry Adhesives: From Contact Theory to Handling Applications (2018), doi:10.1002/adfm.201800865

Notes. OVERLAP: adjacent to blk_tendon_loaded_adhesive_tiles_with_peel (that brick is about the tendon-driven peel release; this one is about the equalising backing) and to blk_lateral_confinement_ring_for_soft_pad, blk_spring_array_tpu_fingertip_pad, blk_auxetic_rib_conforming_contact_liner (compliant layers under a contact face). New to the library as far as I can tell from the index: an explicit rule that adhesion per area should stay flat as the tread grows, and that a defected tile must not cascade. Best FDM-realistic card in this seed - the mechanism is structural at millimetre scale, so a TPU or PETG printed ribbed or hatched suspension under bolt-on tread tiles reproduces it, which is why confidence is 0.7. Caveat: 0.7 is for the load-sharing function alone; it does not mean the adhesive itself prints. Hawkes 2014 is cited from its abstract only (the full text was not in this batch), so the exact mechanical implementation is not described here, only the concept and the measured scaling. Hensel 2018 (abstract only) supports the same design instinct from the other direction: for micropatterned adhesives the contact mechanics matter at least as much as surface energy, and substrate roughness plus long-term performance are what block handling applications.
