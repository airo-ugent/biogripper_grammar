---
id: blk_water_expulsion_network_packing
name: Water-expulsion network packing stiffener
organism: Holothuroidea (sea cucumber body-wall dermis; Holothuria leucospilota in
  the ultrastructural work)
structure: A random 3-D network of collagen fibrils set in a proteoglycan hydrogel
  that makes up most of the body wall, with cells only sparse inside it. The water
  is held in the same compartment as the load-transferring matrix.
function: Moving the last step from the standard to the stiff state lets the animal
  turn its body wall rigid on demand and hold a posture without further effort, while
  the reverse step returns it to a compliant state.
mechanism: 'In the standard-to-stiff transition water exudes from the dermis and the
  centre-to-centre distance between fibrils shortens, so the network packs tighter
  and interfibrillar stress transfer rises. At the same time the matrix itself bonds,
  which is why the stiff state has no toe region and dissipates only 6.4% of the work
  per cycle instead of 43%. A finite-element re-analysis reaches the same conclusion
  from the other direction: the mutability lives in the matrix shear properties and
  effective fibril cohesion, not in the fibrils, which stay near 27-35 MPa.'
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
- host_jaw
parameters:
- name: lattice rod diameter
  min: 1.5
  max: 4.0
  unit: mm
  note: fibril-equivalent of the packed network
- name: lattice solid fraction
  min: 15.0
  max: 35.0
  unit: '%'
  note: fibrils occupied 26.5 +/- 7.1% of tissue area in the standard state
- name: compaction strain of the core
  min: 10.0
  max: 30.0
  unit: '%'
  note: fibril spacing shortens in the stiff state; the source gives the standard-state
    76.8 nm as reference and does not quantify the stiff-state spacing in the text
    read
- name: sealed skin wall thickness
  min: 0.4
  max: 1.6
  unit: mm
  note: printed flexible membrane holding the interstitial fluid, 2-4 perimeters in
    TPU
- name: drainage pore width
  min: 2.0
  max: 6.0
  unit: mm
  note: paths that let fluid move out of the loaded zone while rods stay put
- name: segment outer diameter
  min: 30.0
  max: 70.0
  unit: mm
  note: finger segment or wrist cuff scale
- name: pawl hold stroke
  min: 3.0
  max: 8.0
  unit: mm
  note: travel to be held after drainage so the state costs no power
- name: energy dissipation per cycle
  min: 5.0
  max: 45.0
  unit: '%'
  note: 6.4% stiff, 43.0% standard, 67.5% soft measured in one animal
references:
- doi: 10.1371/journal.pone.0155673
  arxiv: null
  title: Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective
    Tissue of Sea Cucumbers
  year: 2016
  resolved: true
- doi: 10.3390/md21120610
  arxiv: null
  title: Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic?
  year: 2023
  resolved: true
- doi: 10.3390/md21030140
  arxiv: null
  title: Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners
    in Catch Connective Tissue of Echinoderms
  year: 2023
  resolved: true
- doi: 10.1002/advs.78047
  arxiv: null
  title: Sea Cucumber-Inspired Double-Network Biopolymer Hydrogels for Programmable
    Soft Machines
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- conform
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'Overlaps blk_cross_layer_jamming_finger_body, blk_overlapping_laminate_layer_jamming_sheath,
  blk_mutable_collagenous_tube_foot_stem and blk_solid_hydrogel_skin_on_printed_pad;
  the sea cucumber evidence is the biological warrant for that family. New here: the
  stiffening is driven by a change in the matrix and in packing density while the
  fibrils stay the same stiffness, and the state change is marked by a collapse in
  hysteresis (43% to 6.4%), a measurable acceptance target for a printed jamming brick.
  A collagen-alginate double-network hydrogel reaches the same idea artificially (compression-induced
  scaffold densification plus ionic locking, programmable peak stress to 16 MPa, reversible
  lock-unlock retained after cycling to 85% compression), but that material was not
  printed in filament, so it stays out of both evidence lists. Confidence is only
  0.4: FDM cannot make the osmotic water pump, so the print reproduces consolidation
  by mechanical drainage only. print_scale_mm 30-70 mm is a finger segment or wrist
  cuff, chosen from the gripper, not from the animal.'
provenance:
  query: sea cucumber dermis stiffness change mechanics
  seed: j025
  source: openalex
  worker: j025
  batch: 3
---

# Water-expulsion network packing stiffener

Organism: Holothuroidea (sea cucumber body-wall dermis; Holothuria leucospilota in the ultrastructural work).

Structure. A random 3-D network of collagen fibrils set in a proteoglycan hydrogel that makes up most of the body wall, with cells only sparse inside it. The water is held in the same compartment as the load-transferring matrix.

Function. Moving the last step from the standard to the stiff state lets the animal turn its body wall rigid on demand and hold a posture without further effort, while the reverse step returns it to a compliant state.

Mechanism. In the standard-to-stiff transition water exudes from the dermis and the centre-to-centre distance between fibrils shortens, so the network packs tighter and interfibrillar stress transfer rises. At the same time the matrix itself bonds, which is why the stiff state has no toe region and dissipates only 6.4% of the work per cycle instead of 43%. A finite-element re-analysis reaches the same conclusion from the other direction: the mutability lives in the matrix shear properties and effective fibril cohesion, not in the fibrils, which stay near 27-35 MPa.

Scale: organism 0.5 to 5 mm; proposed brick 30 to 70 mm.

References:
- Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective Tissue of Sea Cucumbers (2016), doi:10.1371/journal.pone.0155673
- Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic? (2023), doi:10.3390/md21120610
- Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners in Catch Connective Tissue of Echinoderms (2023), doi:10.3390/md21030140
- Sea Cucumber-Inspired Double-Network Biopolymer Hydrogels for Programmable Soft Machines (2026), doi:10.1002/advs.78047

Notes. Overlaps blk_cross_layer_jamming_finger_body, blk_overlapping_laminate_layer_jamming_sheath, blk_mutable_collagenous_tube_foot_stem and blk_solid_hydrogel_skin_on_printed_pad; the sea cucumber evidence is the biological warrant for that family. New here: the stiffening is driven by a change in the matrix and in packing density while the fibrils stay the same stiffness, and the state change is marked by a collapse in hysteresis (43% to 6.4%), a measurable acceptance target for a printed jamming brick. A collagen-alginate double-network hydrogel reaches the same idea artificially (compression-induced scaffold densification plus ionic locking, programmable peak stress to 16 MPa, reversible lock-unlock retained after cycling to 85% compression), but that material was not printed in filament, so it stays out of both evidence lists. Confidence is only 0.4: FDM cannot make the osmotic water pump, so the print reproduces consolidation by mechanical drainage only. print_scale_mm 30-70 mm is a finger segment or wrist cuff, chosen from the gripper, not from the animal.
