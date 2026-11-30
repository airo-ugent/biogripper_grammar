---
id: blk_homogeneous_soft_gathering_tooth
name: Homogeneous soft gathering tooth
organism: Paludomid snails feeding on soft substrates (freshwater Gastropoda)
structure: A radular tooth whose cusp and body have essentially the same stiffness
  - no hard cap and no tip-to-base gradient. It fills the same position in the tooth
  row occupied by a scratching species' graded tooth.
function: It gathers soft food rather than cutting it off a hard surface, sweeping
  material toward the mouth without scoring the substrate the animal feeds on.
mechanism: Uniform low stiffness removes the stiff-to-soft interface where a gradient
  tooth starts its cracks, so the whole tooth bends under the pressing load. With
  no hard phase the edge cannot dig in, and the contact patch grows, keeping peak
  pressure low on a delicate surface. Wear resistance is traded for conformance and
  a sweeping rather than a cutting stroke.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 2.0
- 10.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tooth height (printed)
  min: 2
  max: 8
  unit: mm
  note: proposed print value; no dimensions in the sources
- name: single-filament hardness
  min: 20
  max: 60
  unit: Shore A
  note: TPU grade for an all-soft gather tooth; design target, not a source value
- name: working edge radius
  min: 0.3
  max: 1.2
  unit: mm
  note: rounded edge sweeps instead of cutting
- name: element pitch
  min: 2
  max: 6
  unit: mm
  note: spacing of a gather-tooth band on a fingertip
- name: uniform infill
  min: 50
  max: 100
  unit: '%'
  note: deliberately constant - the point of this brick is the absence of a gradient
- name: cantilever deflection at working load
  min: 1
  max: 5
  unit: mm
  note: design target for the bending stroke
references:
- doi: 10.2139/ssrn.3813472
  arxiv: null
  title: Gradients of Mechanical Properties in Taenioglossan Radular Teeth is Linked
    with Specific Function and Ecological Niche
  year: 2021
  resolved: true
- doi: 10.1186/s12862-021-01754-4
  arxiv: null
  title: Trophic specialisation reflected by radular tooth material properties in
    an “ancient” Lake Tanganyikan gastropod species flock
  year: 2021
  resolved: true
tags:
- conform
- wipe
- clean
- grasp
confidence: 0.75
status: parked
restricted: false
notes: Compliant counterpart to the graded-cusp card, and the case where the biology
  explicitly says a gradient is NOT needed. Closest library neighbours are blk_graded_goethite_tooth_leading_edge
  (opposite case) and pad_plain / blk_mammalian_fingertip_digital_pulp (soft but toothless);
  the BMC paper assigns a gathering function to a tooth type on mechanical grounds,
  which is the justification for a distinct soft-tip brick. Highest-confidence card
  of this batch because a uniformly soft TPU tooth is trivially FDM-printable as-is.
  No source printed it; bio_scale_mm is an estimate of the whole small radula (abstracts
  give none) and print_scale_mm is a fingertip tooth element chosen from existing
  tip-band practice.
provenance:
  query: radular tooth mechanical properties
  seed: z010
  source: crossref
  worker: z010
  batch: 2
---

# Homogeneous soft gathering tooth

Organism: Paludomid snails feeding on soft substrates (freshwater Gastropoda).

Structure. A radular tooth whose cusp and body have essentially the same stiffness - no hard cap and no tip-to-base gradient. It fills the same position in the tooth row occupied by a scratching species' graded tooth.

Function. It gathers soft food rather than cutting it off a hard surface, sweeping material toward the mouth without scoring the substrate the animal feeds on.

Mechanism. Uniform low stiffness removes the stiff-to-soft interface where a gradient tooth starts its cracks, so the whole tooth bends under the pressing load. With no hard phase the edge cannot dig in, and the contact patch grows, keeping peak pressure low on a delicate surface. Wear resistance is traded for conformance and a sweeping rather than a cutting stroke.

Scale: organism 0.5 to 5 mm; proposed brick 2 to 10 mm.

References:
- Gradients of Mechanical Properties in Taenioglossan Radular Teeth is Linked with Specific Function and Ecological Niche (2021), doi:10.2139/ssrn.3813472
- Trophic specialisation reflected by radular tooth material properties in an “ancient” Lake Tanganyikan gastropod species flock (2021), doi:10.1186/s12862-021-01754-4

Notes. Compliant counterpart to the graded-cusp card, and the case where the biology explicitly says a gradient is NOT needed. Closest library neighbours are blk_graded_goethite_tooth_leading_edge (opposite case) and pad_plain / blk_mammalian_fingertip_digital_pulp (soft but toothless); the BMC paper assigns a gathering function to a tooth type on mechanical grounds, which is the justification for a distinct soft-tip brick. Highest-confidence card of this batch because a uniformly soft TPU tooth is trivially FDM-printable as-is. No source printed it; bio_scale_mm is an estimate of the whole small radula (abstracts give none) and print_scale_mm is a fingertip tooth element chosen from existing tip-band practice.
