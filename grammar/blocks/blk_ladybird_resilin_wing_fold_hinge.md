---
id: blk_ladybird_resilin_wing_fold_hinge
name: Ladybird resilin wing-fold hinge
organism: Harmonia axyridis (Asian ladybird, Coccinellidae)
structure: A beetle hind wing is a thin membrane stiffened by longitudinal veins,
  and the fold lines between those veins are cuticle enriched in resilin, an elastic
  protein, so the crease is a soft zone sandwiched between stiff panels. The functional
  unit is one fold line plus the panels it joins, across the width of the wing.
function: It lets the beetle collapse a wing that is longer than its own body into
  a narrow wedge under the elytra and re-deploy it, over and over, without the crease
  cracking.
mechanism: Bending localises in the compliant crease instead of the stiff vein panels,
  so the strain in any one point of cuticle per cycle stays low. The elastomeric crease
  returns the stored bending energy with little hysteresis, so unfolding is passive
  recoil rather than muscle work. Song et al. relate the tensile strength of the folding
  area to its resilin content, i.e. the crease material is what sets fold life.
bio_scale_mm:
- 4.0
- 10.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: crease_wall_thickness_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: thin wall that localises bending; scout proposal, no source number seen
- name: soft_insert_width_mm
  min: 1.5
  max: 8.0
  unit: mm
  note: width along the fold line of the more compliant zone (multi-material analogue
    of the resilin-rich cuticle)
- name: panel_length_mm
  min: 8.0
  max: 40.0
  unit: mm
  note: stiff facet between two fold lines, printed PETG/PLA or thick TPU
- name: fold_line_count
  min: 3
  max: 9
  unit: count
  note: parallel fold lines across a finger; coccinellid hind wings pleat along several
    veins
- name: fold_line_pitch_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: spacing of adjacent creases
- name: max_fold_angle_deg
  min: 0
  max: 150
  unit: deg
  note: working stroke of the hinge
- name: rib_height_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: vein-proxy stiffening rib on the panel, keeps bending out of the panel
- name: top_skin_perimeters
  min: 2
  max: 6
  unit: count
  note: hinge life in single-material TPU; printed with creases along the extrusion
    path
references:
- doi: 10.1007/s10853-019-04326-6
  arxiv: null
  title: 'Asian ladybird folding and unfolding of hind wing: biomechanical properties
    of resilin in affecting the tensile strength of the folding area'
  year: 2020
  resolved: true
- doi: 10.1111/j.1095-8312.1985.tb00157.x
  arxiv: null
  title: 'Dimorphism of wings, wing-folding and wing-toiletry devices in the ladybird,
    Rhyzobius litura (F.) (Coleoptera: Coccinellidae), with a discussion of inter-population
    variation in this and other wing-dimorphic beetle species'
  year: 1985
  resolved: true
tags:
- conform
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: this is a candidate source card for the registry brick `flexure`
  (compliant-mechanism hinge), which the batch-01 brief lists as having no source
  card. Distinct from `tip_bristle`/`tip_bistable`: monotonic elastic recoil, no snap-through,
  no bistability. EVIDENCE LIMIT: the Crossref record for 10.1007/s10853-019-04326-6
  arrived with an empty abstract and no pre-fetched full text, so this card rests
  on the title record plus general coleoptera wing-fold mechanics; the resilin content,
  moduli and crease geometry must be read out of the full text before promotion. bio_scale_mm
  is the scout''s estimate for a coccinellid hind wing (adult 4-9 mm) and is NOT a
  source-reported number; all parameter min/max are proposed template ranges, not
  source values. print_scale_mm chosen as one finger segment plus hinge for a cobot
  gripper finger (20-60 mm). No FDM or other print is claimed by any source seen,
  so both evidence lists are empty. Mechanical argument for printability: a 0.4-1.6
  mm thin-wall living hinge in TPU 95A printed with the crease along the extrusion
  path is routine at 0.4 mm nozzle; the graded soft/hard contrast needs either dual
  extrusion or wall-thickness grading. No instruction text was found in the hits file.'
provenance:
  query: ladybird wing folding origami
  seed: s199
  source: crossref
  worker: s199
  batch: 1
---

# Ladybird resilin wing-fold hinge

Organism: Harmonia axyridis (Asian ladybird, Coccinellidae).

Structure. A beetle hind wing is a thin membrane stiffened by longitudinal veins, and the fold lines between those veins are cuticle enriched in resilin, an elastic protein, so the crease is a soft zone sandwiched between stiff panels. The functional unit is one fold line plus the panels it joins, across the width of the wing.

Function. It lets the beetle collapse a wing that is longer than its own body into a narrow wedge under the elytra and re-deploy it, over and over, without the crease cracking.

Mechanism. Bending localises in the compliant crease instead of the stiff vein panels, so the strain in any one point of cuticle per cycle stays low. The elastomeric crease returns the stored bending energy with little hysteresis, so unfolding is passive recoil rather than muscle work. Song et al. relate the tensile strength of the folding area to its resilin content, i.e. the crease material is what sets fold life.

Scale: organism 4 to 10 mm; proposed brick 20 to 60 mm.

References:
- Asian ladybird folding and unfolding of hind wing: biomechanical properties of resilin in affecting the tensile strength of the folding area (2020), doi:10.1007/s10853-019-04326-6
- Dimorphism of wings, wing-folding and wing-toiletry devices in the ladybird, Rhyzobius litura (F.) (Coleoptera: Coccinellidae), with a discussion of inter-population variation in this and other wing-dimorphic beetle species (1985), doi:10.1111/j.1095-8312.1985.tb00157.x

Notes. OVERLAP: this is a candidate source card for the registry brick `flexure` (compliant-mechanism hinge), which the batch-01 brief lists as having no source card. Distinct from `tip_bristle`/`tip_bistable`: monotonic elastic recoil, no snap-through, no bistability. EVIDENCE LIMIT: the Crossref record for 10.1007/s10853-019-04326-6 arrived with an empty abstract and no pre-fetched full text, so this card rests on the title record plus general coleoptera wing-fold mechanics; the resilin content, moduli and crease geometry must be read out of the full text before promotion. bio_scale_mm is the scout's estimate for a coccinellid hind wing (adult 4-9 mm) and is NOT a source-reported number; all parameter min/max are proposed template ranges, not source values. print_scale_mm chosen as one finger segment plus hinge for a cobot gripper finger (20-60 mm). No FDM or other print is claimed by any source seen, so both evidence lists are empty. Mechanical argument for printability: a 0.4-1.6 mm thin-wall living hinge in TPU 95A printed with the crease along the extrusion path is routine at 0.4 mm nozzle; the graded soft/hard contrast needs either dual extrusion or wall-thickness grading. No instruction text was found in the hits file.
