---
id: blk_size_indexed_mandible_family_with
name: Size-indexed mandible family with hardened margin
organism: Atta laevigata (leafcutter ant, Attini), minim / minor / mediae castes;
  corroborated in Messor wasmanni and four other ant species
structure: One mandible shape repeated at several body sizes within a single colony,
  with the cuticle along the masticatory margin reinforced by zinc and other transition
  metals so the working edge is harder and stiffer than the blade body behind it.
function: Lets small minims tend brood and fungus while larger minors and mediae cut
  and transport leaf fragments sized to their bodies, and keeps the thin edge alive
  through repeated cutting of abrasive plant tissue.
mechanism: 'Transition-metal cross-linking of cuticle proteins raises hardness and
  Young''s modulus at the margin; both properties rise with ant size, and where zinc
  is low (minims) so are the properties, so mineral map rather than shape carries
  the size grading. Within every caste the margin is the hardest region, giving a
  soft tough body behind a thin hard edge - a one-piece functionally graded part that
  arrests cracks instead of shattering. For printing, this reads as one template at
  three to five indexed sizes with edge-only reinforcement: a high-infill or harder-filament
  margin band over a compliant body.'
bio_scale_mm:
- 0.4
- 4.0
print_scale_mm:
- 20.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: size index steps in family
  min: 3
  max: 5
  unit: count
  note: source finds three or more castes with graded properties within one species,
    no count of steps for a template
- name: linear size ratio between steps
  min: 1.4
  max: 2.0
  unit: ratio
  note: proposed; source states ant size is positively related to the material size
    it carries
- name: hardened margin band width
  min: 0.5
  max: 4.0
  unit: mm
  note: proposed; fraction of blade width occupied by the high-hardness zone
- name: margin infill
  min: 60
  max: 100
  unit: '%'
  note: proposed substitute for zinc cross-linking
- name: body infill
  min: 10
  max: 40
  unit: '%'
  note: proposed; sets the soft tough backing behind a hard edge
- name: edge hardness to body hardness ratio
  min: 1.5
  max: 4.0
  unit: ratio
  note: proposed; source shows the margin is consistently the highest-H and highest-E
    region and that the ratio grows with caste, without giving our materials
- name: margin wall thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; minimum for a printable PETG/PLA edge band that will not curl
references:
- doi: 10.1098/rsfs.2023.0048
  arxiv: null
  title: Mandible elemental composition and mechanical properties from distinct castes
    of the leafcutter ant Atta laevigata (Attini; Formicidae)
  year: 2024
  resolved: true
- doi: 10.1116/6.0005368
  arxiv: null
  title: Shell damage and mandible mechanics in the ant Messor wasmanni
  year: 2026
  resolved: true
- doi: 10.1101/2021.08.26.457866
  arxiv: null
  title: Comparative analysis of mandible morphology in four ant species with different
    foraging and nesting habits
  year: 2024
  resolved: true
tags:
- grasp
- scrape
- clean
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Heavy overlap - flagged as a supporting reference card rather than a new brick:
  blk_infill_graded_tpu_friction_face, blk_graded_multi_material_compliant_finger_link,
  blk_dual_mode_graded_stiffness_pinch_tip, blk_modulus_graded_fingertip_skin_stack,
  blk_graded_density_printed_joint_carrier, blk_self_sharpening_differential_wear
  (caddisfly) and blk_graded_goethite_tooth_leading_edge (limpet) already own graded-edge
  and density-graded geometry. What these three ant papers add is a within-species
  quantitative rule - hardness and modulus rise with body size and the margin is the
  hardest region in every caste, with zinc content tracking the properties - which
  argues for (i) indexing our brick templates as a size family with one shape and
  (ii) reinforcing only the working margin rather than the whole finger. Confidence
  is the lowest of the seed: zinc cross-linking has no FDM analogue, only infill fraction
  or a second filament, and none of these sources printed anything. CAUTION on the
  third reference: the hit record carries year 2021 for the bioRxiv comparative-morphology
  paper (I cite it as 2021 in the other three cards and it is a bioRxiv preprint,
  possibly since published elsewhere); the DOI is copied verbatim from the tool result.'
provenance:
  query: ant mandible grasping
  seed: b007
  source: crossref
  worker: b007
  batch: 3
---

# Size-indexed mandible family with hardened margin

Organism: Atta laevigata (leafcutter ant, Attini), minim / minor / mediae castes; corroborated in Messor wasmanni and four other ant species.

Structure. One mandible shape repeated at several body sizes within a single colony, with the cuticle along the masticatory margin reinforced by zinc and other transition metals so the working edge is harder and stiffer than the blade body behind it.

Function. Lets small minims tend brood and fungus while larger minors and mediae cut and transport leaf fragments sized to their bodies, and keeps the thin edge alive through repeated cutting of abrasive plant tissue.

Mechanism. Transition-metal cross-linking of cuticle proteins raises hardness and Young's modulus at the margin; both properties rise with ant size, and where zinc is low (minims) so are the properties, so mineral map rather than shape carries the size grading. Within every caste the margin is the hardest region, giving a soft tough body behind a thin hard edge - a one-piece functionally graded part that arrests cracks instead of shattering. For printing, this reads as one template at three to five indexed sizes with edge-only reinforcement: a high-infill or harder-filament margin band over a compliant body.

Scale: organism 0.4 to 4 mm; proposed brick 20 to 120 mm.

References:
- Mandible elemental composition and mechanical properties from distinct castes of the leafcutter ant Atta laevigata (Attini; Formicidae) (2024), doi:10.1098/rsfs.2023.0048
- Shell damage and mandible mechanics in the ant Messor wasmanni (2026), doi:10.1116/6.0005368
- Comparative analysis of mandible morphology in four ant species with different foraging and nesting habits (2024), doi:10.1101/2021.08.26.457866

Notes. Heavy overlap - flagged as a supporting reference card rather than a new brick: blk_infill_graded_tpu_friction_face, blk_graded_multi_material_compliant_finger_link, blk_dual_mode_graded_stiffness_pinch_tip, blk_modulus_graded_fingertip_skin_stack, blk_graded_density_printed_joint_carrier, blk_self_sharpening_differential_wear (caddisfly) and blk_graded_goethite_tooth_leading_edge (limpet) already own graded-edge and density-graded geometry. What these three ant papers add is a within-species quantitative rule - hardness and modulus rise with body size and the margin is the hardest region in every caste, with zinc content tracking the properties - which argues for (i) indexing our brick templates as a size family with one shape and (ii) reinforcing only the working margin rather than the whole finger. Confidence is the lowest of the seed: zinc cross-linking has no FDM analogue, only infill fraction or a second filament, and none of these sources printed anything. CAUTION on the third reference: the hit record carries year 2021 for the bioRxiv comparative-morphology paper (I cite it as 2021 in the other three cards and it is a bioRxiv preprint, possibly since published elsewhere); the DOI is copied verbatim from the tool result.
