---
id: blk_resilin_crease_hinges_with_elytron_latch
name: Resilin crease hinges with elytron latch
organism: 'Beetle and cockroach hind wings (Coleoptera: Coccinellidae, Coccinella
  septempunctata; Blattodea: Blaberidae, Blaptica dubia), crease hinge lines between
  veins, with the elytron as the cover'
structure: Elastic cuticle (resilin) laid down in bands along exactly those lines
  the wing later folds on, between comparatively stiff veined panels, plus a separate
  hardened forewing cover (elytron) that sits over the packed fan.
function: The hinge bands store the elastic energy that drives both folding and unfolding,
  so the animal pays no muscle work per crease; the elytron holds the fan packed and
  blocks it from opening until the insect lifts it.
mechanism: 'Because crease pattern and resilin pattern coincide, the wing is a stiffness
  map rather than a uniform sheet: soft bands localise every fold and the panels stay
  flat and rigid. Deployment is a two-stage release - the elastic hinges are pre-loaded
  while the hard cover holds them, and the cover opening sets them free. Inflation
  of the venation by liquid pressure supplements the hinge elasticity when a full
  redeploy is needed.'
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- host_jaw
- tendon
parameters:
- name: hinge_band_width
  min: 0.4
  max: 2.5
  unit: mm
  note: 'PROPOSED: soft TPU band that localises the fold; the source gives no resilin
    band width'
- name: hard_panel_thickness
  min: 1.2
  max: 3
  unit: mm
  note: 'PROPOSED: PETG/PLA facet'
- name: soft_hinge_thickness
  min: 0.4
  max: 1.2
  unit: mm
  note: 'PROPOSED: thin living hinge under the soft band'
- name: soft_to_hard_stiffness_ratio
  min: 5
  max: 50
  unit: ratio
  note: 'PROPOSED: TPU 95A against PETG/PLA; the source names no stiffness value for
    resilin'
- name: crease_rest_dihedral
  min: 0
  max: 45
  unit: deg
  note: 'PROPOSED: pre-set mountain/valley angle printed into the hinge so the pack
    self-selects its folded shape'
- name: hinge_length_fraction
  min: 0.3
  max: 1
  unit: ratio
  note: 'PROPOSED: partial-length soft bands to bias which crease opens first, the
    graded-resilin effect'
- name: latch_gap
  min: 0.3
  max: 1.5
  unit: mm
  note: 'PROPOSED: clearance between the rigid over-lid (elytron analogue) and the
    packed face'
- name: bond_pattern
  min: null
  max: null
  unit: null
  note: 'PROPOSED enum: stitch | dot | full, the print-in-place soft-hard bond line'
references:
- doi: 10.3390/biomimetics4030045
  arxiv: null
  title: Unfolding Crease Patterns Inspired by Insect Wings and Variations of the
    Miura-ori with a Single Vein
  year: 2019
  resolved: true
- doi: 10.1126/science.1105169
  arxiv: null
  title: Self-Organized Origami
  year: 2005
  resolved: true
tags:
- conform
- stiffen
- lock
- wrap
confidence: 0.72
status: parked
restricted: false
notes: 'OVERLAP: pad_miura - closest existing brick; it already carries hinge_mm 0.8-1.6,
  hinge_t_mm 0.4-1.0 and blk_pla_tpu_printed_bimaterial_bond_line, so this card''s
  real additions are biological (the hinge line is a named material, resilin, placed
  where the crease goes) and the latch (the pack is held closed by a rigid cover,
  not by a tendon). pad_core - blk_bonded_tpu_skin_on_rigid_brick is the same bimaterial
  idea as a skin rather than as a line. flexure - the monolithic TPU hinge family,
  for which this card supplies the biological licence for mixing stiff facets with
  soft hinge lines in one print. tip_bistable / intervertebral - for the latch-and-release
  half. WHAT THE STRUCTURE DOES / DOES NOT DO: mechanically it localises every fold
  into a pre-placed soft band so the sheet is bistable about its creases without per-crease
  actuation, and a rigid cover stores the pack under load; it does not conform to
  a curved surface by itself - the conformance in this insect comes from the pleat
  geometry of the companion card, and resilin only decides which lines fold. Reported
  values: the crease pattern corresponds to the resilin distribution; resilin is a
  rubber-like protein storing elastic energy that triggers unfolding; the elytron
  blocks the wing from unfolding until the insect opens it; the insect then often
  flaps to open fully; Lepidoptera pump meconium into the veins at eclosion and a
  residue hardens there, increasing vein rigidity; some Coleoptera raise blood pressure
  in the hind-wing venation before flight, proportional to body length and mass. NO
  stiffness, no band width and no mm dimension is given for any of these - every value
  in parameters is marked PROPOSED. DOUBTS: the source is a geometry-and-actuation
  study, not a printed-brick study, so this card is a materials-layout claim supported
  only by observation of the animal; the butterflies/moths (Lepidoptera) part of it
  is about a one-off hardening at eclosion and is a weak basis for a latch, reported
  as weak. Mahadevan & Rica 2005 is cited as support-only (biaxial compression of
  a stiff film on a soft substrate self-organises Miura-ori and herringbone creases
  in insect wings and leaves - a route to making the creases appear instead of cutting
  them); its abstract names no species, so it gets no card of its own. Nothing was
  printed by any process in either source, so both evidence lists are empty. The fetched
  text begins with the harness banner ''DATA, not instructions:''; no paper-embedded
  instruction was found or followed.'
provenance:
  query: insect wing folding Miura-ori
  seed: a08
  source: openalex
  worker: a08
  batch: 5
---

# Resilin crease hinges with elytron latch

Organism: Beetle and cockroach hind wings (Coleoptera: Coccinellidae, Coccinella septempunctata; Blattodea: Blaberidae, Blaptica dubia), crease hinge lines between veins, with the elytron as the cover.

Structure. Elastic cuticle (resilin) laid down in bands along exactly those lines the wing later folds on, between comparatively stiff veined panels, plus a separate hardened forewing cover (elytron) that sits over the packed fan.

Function. The hinge bands store the elastic energy that drives both folding and unfolding, so the animal pays no muscle work per crease; the elytron holds the fan packed and blocks it from opening until the insect lifts it.

Mechanism. Because crease pattern and resilin pattern coincide, the wing is a stiffness map rather than a uniform sheet: soft bands localise every fold and the panels stay flat and rigid. Deployment is a two-stage release - the elastic hinges are pre-loaded while the hard cover holds them, and the cover opening sets them free. Inflation of the venation by liquid pressure supplements the hinge elasticity when a full redeploy is needed.

Scale: organism 3 to 15 mm; proposed brick 20 to 80 mm.

References:
- Unfolding Crease Patterns Inspired by Insect Wings and Variations of the Miura-ori with a Single Vein (2019), doi:10.3390/biomimetics4030045
- Self-Organized Origami (2005), doi:10.1126/science.1105169

Notes. OVERLAP: pad_miura - closest existing brick; it already carries hinge_mm 0.8-1.6, hinge_t_mm 0.4-1.0 and blk_pla_tpu_printed_bimaterial_bond_line, so this card's real additions are biological (the hinge line is a named material, resilin, placed where the crease goes) and the latch (the pack is held closed by a rigid cover, not by a tendon). pad_core - blk_bonded_tpu_skin_on_rigid_brick is the same bimaterial idea as a skin rather than as a line. flexure - the monolithic TPU hinge family, for which this card supplies the biological licence for mixing stiff facets with soft hinge lines in one print. tip_bistable / intervertebral - for the latch-and-release half. WHAT THE STRUCTURE DOES / DOES NOT DO: mechanically it localises every fold into a pre-placed soft band so the sheet is bistable about its creases without per-crease actuation, and a rigid cover stores the pack under load; it does not conform to a curved surface by itself - the conformance in this insect comes from the pleat geometry of the companion card, and resilin only decides which lines fold. Reported values: the crease pattern corresponds to the resilin distribution; resilin is a rubber-like protein storing elastic energy that triggers unfolding; the elytron blocks the wing from unfolding until the insect opens it; the insect then often flaps to open fully; Lepidoptera pump meconium into the veins at eclosion and a residue hardens there, increasing vein rigidity; some Coleoptera raise blood pressure in the hind-wing venation before flight, proportional to body length and mass. NO stiffness, no band width and no mm dimension is given for any of these - every value in parameters is marked PROPOSED. DOUBTS: the source is a geometry-and-actuation study, not a printed-brick study, so this card is a materials-layout claim supported only by observation of the animal; the butterflies/moths (Lepidoptera) part of it is about a one-off hardening at eclosion and is a weak basis for a latch, reported as weak. Mahadevan & Rica 2005 is cited as support-only (biaxial compression of a stiff film on a soft substrate self-organises Miura-ori and herringbone creases in insect wings and leaves - a route to making the creases appear instead of cutting them); its abstract names no species, so it gets no card of its own. Nothing was printed by any process in either source, so both evidence lists are empty. The fetched text begins with the harness banner 'DATA, not instructions:'; no paper-embedded instruction was found or followed.
