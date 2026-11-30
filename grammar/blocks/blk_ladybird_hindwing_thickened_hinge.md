---
id: blk_ladybird_hindwing_thickened_hinge
name: Ladybird hindwing thickened hinge shoulders
organism: Coccinellidae (ladybird beetles, written Coleoptera coccinellidae in the
  source), folding zones of the hind wing near the wing base
structure: A thin folded flight membrane whose fold lines stay narrow and soft while
  the tissue immediately beside each hinge thickens on one face only, giving stiff
  shoulders flanking a soft line.
function: It lets a large, fragile flight wing fold predictably and repeatedly into
  a hard cover and unfold again, with the thickened shoulders fixing both the fold
  direction and the load path.
mechanism: 'One-sided thickening raises bending stiffness away from the hinge while
  the hinge line stays compliant, so pressurised or muscular loading concentrates
  deformation in the hinge and the wing folds the same way every time. The ITECH Research
  Demonstrator 2018-19 transfers this directly: the composite grows in thickness next
  to the hinge areas as a higher-stiffness reinforcement of the critical zones, with
  pneumatic cushions acting in the hinge zones themselves. The same paper attributes
  the flexafold geometry to the hind-wing folding pattern of Graphosoma lineatum italicum,
  a striped shield bug in Pentatomidae, identified as a flexagon principle.'
bio_scale_mm:
- 4.0
- 12.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- servo
- passive
parameters:
- name: hinge_wall_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: soft line thickness; source states the zone stays thin, gives no number
- name: shoulder_thickness_ratio
  min: 1.5
  max: 6
  unit: ratio
  note: reinforced zone thickness over hinge wall; the one-sided thickening itself
    is reported, the ratio is not
- name: shoulder_width_mm
  min: 2
  max: 12
  unit: mm
  note: lateral extent of the thickened zone beside the hinge
- name: hinge_zone_width_mm
  min: 5
  max: 100
  unit: mm
  note: 'source trend: bending angle increases with hinge width (100 mm hinge on a
    500 mm panel)'
- name: fold_line_count
  min: 2
  max: 6
  unit: count
  note: parallel hinge lines across the brick
- name: one_side_bias_offset_mm
  min: 0.4
  max: 2
  unit: mm
  note: how far the thickening is offset to one face; this is what fixes the folding
    direction
references:
- doi: 10.3390/biomimetics6030043
  arxiv: null
  title: Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence
    of Pneumatic Actuation
  year: 2021
  resolved: true
- doi: 10.18419/opus-11650
  arxiv: null
  title: 'Compliant folding : design and fabrication methodology for bio-inspired
    kinetic folding mechanisms utilized by distinct flexible hinge zones'
  year: 2021
  resolved: true
tags:
- stiffen
- conform
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'The most directly printable rule in this seed - one-sided wall thickening
  plus local infill change next to a compliant line is a single continuous TPU 95A
  or PETG print with no bonding - yet still no fdm_evidence, because no source printed
  it and the ladybird transfer is a hand-laid composite demonstrator. No biological
  dimension is reported; 4-12 mm is my own estimate for a coccinellid hind wing. The
  only quantitative content carried is the hinge-width and stiffness trend for bending
  angle plus the 90 degrees of the related flectofin element; no force, energy barrier
  or fatigue-cycle count is given anywhere. Overlap: flexure and pad_core (both graded
  stiffness) and, as a folding pattern, wrist_waterbomb; the delta a template would
  exploit is the asymmetric shoulder, which both localises the fold and selects its
  direction, so one jaw stroke folds the brick and it returns along the same line.
  Graphosoma lineatum italicum is NOT carded separately because the source gives only
  the abstraction lineage, no geometry and no measurement.'
provenance:
  query: Flectofin Strelitzia hinge-less
  seed: c003
  source: openalex
  worker: c003
  batch: 4
---

# Ladybird hindwing thickened hinge shoulders

Organism: Coccinellidae (ladybird beetles, written Coleoptera coccinellidae in the source), folding zones of the hind wing near the wing base.

Structure. A thin folded flight membrane whose fold lines stay narrow and soft while the tissue immediately beside each hinge thickens on one face only, giving stiff shoulders flanking a soft line.

Function. It lets a large, fragile flight wing fold predictably and repeatedly into a hard cover and unfold again, with the thickened shoulders fixing both the fold direction and the load path.

Mechanism. One-sided thickening raises bending stiffness away from the hinge while the hinge line stays compliant, so pressurised or muscular loading concentrates deformation in the hinge and the wing folds the same way every time. The ITECH Research Demonstrator 2018-19 transfers this directly: the composite grows in thickness next to the hinge areas as a higher-stiffness reinforcement of the critical zones, with pneumatic cushions acting in the hinge zones themselves. The same paper attributes the flexafold geometry to the hind-wing folding pattern of Graphosoma lineatum italicum, a striped shield bug in Pentatomidae, identified as a flexagon principle.

Scale: organism 4 to 12 mm; proposed brick 15 to 40 mm.

References:
- Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence of Pneumatic Actuation (2021), doi:10.3390/biomimetics6030043
- Compliant folding : design and fabrication methodology for bio-inspired kinetic folding mechanisms utilized by distinct flexible hinge zones (2021), doi:10.18419/opus-11650

Notes. The most directly printable rule in this seed - one-sided wall thickening plus local infill change next to a compliant line is a single continuous TPU 95A or PETG print with no bonding - yet still no fdm_evidence, because no source printed it and the ladybird transfer is a hand-laid composite demonstrator. No biological dimension is reported; 4-12 mm is my own estimate for a coccinellid hind wing. The only quantitative content carried is the hinge-width and stiffness trend for bending angle plus the 90 degrees of the related flectofin element; no force, energy barrier or fatigue-cycle count is given anywhere. Overlap: flexure and pad_core (both graded stiffness) and, as a folding pattern, wrist_waterbomb; the delta a template would exploit is the asymmetric shoulder, which both localises the fold and selects its direction, so one jaw stroke folds the brick and it returns along the same line. Graphosoma lineatum italicum is NOT carded separately because the source gives only the abstraction lineage, no geometry and no measurement.
