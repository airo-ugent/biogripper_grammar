---
id: blk_urchin_spine_catch_apparatus_ligament
name: Urchin spine catch apparatus ligament
organism: Anthocidaris crassispina, Strongylocentrotus franciscanus, Diadema setosum
  (sea urchins)
structure: A collagen-fibre sleeve, the catch apparatus, rings the base of each spine
  and joins it to the test; very thin smooth muscle cells lie scattered among the
  extracellular fibres. The functional unit is the whole collar, not a fibre.
function: Holds a spine at whatever angle the spine muscles left it, for long periods
  and without contractile effort - a muscle-like holding capacity built from extracellular
  fibres only.
mechanism: 'In the extensible state the collagen fibrils slide past one another without
  deforming; in the inextensible state cohesive force between the fibrils resists
  that shear and the collar locks in tension. The passive-tension difference between
  the two states exceeds what the collar''s own muscle cells could generate by about
  three orders of magnitude, so the hold is interface cohesion rather than contraction.
  That cohesion is chemistry: viscous resistance rises with pH, falls as ionic strength
  rises, and collapses in Ca-free medium with 5 mM EGTA.'
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: stiffness_ratio_x
  min: 8.0
  max: 10.0
  unit: x
  note: Nearly an order of magnitude tensile stiffness change reported for urchin
    spine ligament in catch (Diab and Gilly 1984); target for a printed soft-to-locked
    filament bundle.
- name: lock_window_deg
  min: 0.0
  max: 10.0
  unit: deg
  note: Deflection of a spine in catch through more than about 10 deg damages the
    biological catch; use as the engagement and over-travel window of the printed
    lock.
- name: filament_dia_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: 'PROPOSED, not from sources: printable stand-in for a collagen fibril bundle
    (TPU rope, braid or printed rods). No fibril dimension is given in the abstracts
    available for this seed.'
- name: filament_count
  min: 6
  max: 24
  unit: count
  note: 'PROPOSED: filaments filling the sleeve; more filaments give more interface
    area, so higher cohesion and higher locked-state stiffness.'
- name: liner_friction_coeff
  min: 0.3
  max: 0.9
  unit: '-'
  note: 'PROPOSED: interface friction between a tightening band and the bundle, the
    mechanical stand-in for Ca-mediated fibril cohesion. The biological switch itself
    cannot be printed.'
- name: band_wraps
  min: 2
  max: 6
  unit: count
  note: 'PROPOSED: wraps of the binding strap set the capstan normal force on the
    bundle and so the lock level, grading stiffness continuously instead of engaging
    geometrically.'
- name: coupon_test_rate_mm_per_min
  min: 0.42
  max: 2.0
  unit: mm/min
  note: 0.42 mm/min equals the 7 um/s slow constant stretch speed used in Hidaka 1983,
    so coupon data stays comparable with the biological measurement.
- name: brick_length_mm
  min: 25.0
  max: 70.0
  unit: mm
  note: 'PROPOSED: a segment or wrist brick that sits between an iso50/rm49 mount
    and a fingertip pad and still leaves the bundle printable at a 0.4 mm nozzle.'
references:
- doi: 10.1242/jeb.103.1.1
  arxiv: null
  title: Fine Structure and Mechanical Properties of the Catch Apparatus of the Sea-Urchin
    Spine, A Collagenous Connective Tissue with Muscle-Like Holding Capacity
  year: 1983
  resolved: true
- doi: 10.1242/jeb.103.1.15
  arxiv: null
  title: Effects of Certain Physico-Chemical Agents On the Mechanical Properties of
    the Catch Apparatus of the Sea-Urchin Spine
  year: 1983
  resolved: true
- doi: 10.1242/jeb.111.1.155
  arxiv: null
  title: Mechanical Properties and Control of Nonmuscular Catch in Spine Ligaments
    of the Sea Urchin, Strongylocentrotus Franciscanus
  year: 1984
  resolved: true
tags:
- lock
- stiffen
confidence: 0.35
status: verified
restricted: false
notes: 'OVERLAP: closest existing bricks are jamming_string (blk_beaded_string, bead-on-cable
  friction lock) and the two geometric locks intervertebral (blk_brittle_star_lock)
  and ratchet (blk_bird_tendon_lock). This card is not a duplicate: it is a distributed
  interface-cohesion lock graded by band tension rather than a bead contact or an
  engaged tooth, and it contributes two numbers no printed brick in the library uses
  - an order-of-magnitude stiffness ratio and a 10 deg strain window that a lock must
  be built to survive. The 10 deg limit is a caution, not a benefit: a printed friction
  lock has to tolerate over-travel that the biological tissue cannot. Doubt: the actual
  switch (Ca2+-mediated linkages, pH and ionic strength, transglutaminase crosslinking)
  is chemical and fails promotion criterion 2 outright, so the printed version must
  set cohesion by normal force; confidence 0.35 is for that abstraction, not the tissue.
  NO PRINT EVIDENCE: no source in this seed printed or built anything, so both evidence
  lists are empty and criterion 1 rests on the mechanical argument that a band-tightened
  bundle of TPU filaments in a printed sleeve is a coupon any 0.4 mm nozzle can make.
  bio_scale_mm is NOT reported in any abstract here - it is my bracket of spine-base
  collar diameters for the three named taxa, so the curator should treat it as inference.
  Overlaps sibling seed s017 (echinoderm catch connective tissue), whose hits do carry
  full texts; merge there if the tissue-level chemistry ends up on two cards.'
provenance:
  query: sea urchin spine catch apparatus
  seed: s018
  source: crossref
  worker: s018
  batch: 1
---

# Urchin spine catch apparatus ligament

Organism: Anthocidaris crassispina, Strongylocentrotus franciscanus, Diadema setosum (sea urchins).

Structure. A collagen-fibre sleeve, the catch apparatus, rings the base of each spine and joins it to the test; very thin smooth muscle cells lie scattered among the extracellular fibres. The functional unit is the whole collar, not a fibre.

Function. Holds a spine at whatever angle the spine muscles left it, for long periods and without contractile effort - a muscle-like holding capacity built from extracellular fibres only.

Mechanism. In the extensible state the collagen fibrils slide past one another without deforming; in the inextensible state cohesive force between the fibrils resists that shear and the collar locks in tension. The passive-tension difference between the two states exceeds what the collar's own muscle cells could generate by about three orders of magnitude, so the hold is interface cohesion rather than contraction. That cohesion is chemistry: viscous resistance rises with pH, falls as ionic strength rises, and collapses in Ca-free medium with 5 mM EGTA.

Scale: organism 2 to 12 mm; proposed brick 25 to 70 mm.

References:
- Fine Structure and Mechanical Properties of the Catch Apparatus of the Sea-Urchin Spine, A Collagenous Connective Tissue with Muscle-Like Holding Capacity (1983), doi:10.1242/jeb.103.1.1
- Effects of Certain Physico-Chemical Agents On the Mechanical Properties of the Catch Apparatus of the Sea-Urchin Spine (1983), doi:10.1242/jeb.103.1.15
- Mechanical Properties and Control of Nonmuscular Catch in Spine Ligaments of the Sea Urchin, Strongylocentrotus Franciscanus (1984), doi:10.1242/jeb.111.1.155

Notes. OVERLAP: closest existing bricks are jamming_string (blk_beaded_string, bead-on-cable friction lock) and the two geometric locks intervertebral (blk_brittle_star_lock) and ratchet (blk_bird_tendon_lock). This card is not a duplicate: it is a distributed interface-cohesion lock graded by band tension rather than a bead contact or an engaged tooth, and it contributes two numbers no printed brick in the library uses - an order-of-magnitude stiffness ratio and a 10 deg strain window that a lock must be built to survive. The 10 deg limit is a caution, not a benefit: a printed friction lock has to tolerate over-travel that the biological tissue cannot. Doubt: the actual switch (Ca2+-mediated linkages, pH and ionic strength, transglutaminase crosslinking) is chemical and fails promotion criterion 2 outright, so the printed version must set cohesion by normal force; confidence 0.35 is for that abstraction, not the tissue. NO PRINT EVIDENCE: no source in this seed printed or built anything, so both evidence lists are empty and criterion 1 rests on the mechanical argument that a band-tightened bundle of TPU filaments in a printed sleeve is a coupon any 0.4 mm nozzle can make. bio_scale_mm is NOT reported in any abstract here - it is my bracket of spine-base collar diameters for the three named taxa, so the curator should treat it as inference. Overlaps sibling seed s017 (echinoderm catch connective tissue), whose hits do carry full texts; merge there if the tissue-level chemistry ends up on two cards.
