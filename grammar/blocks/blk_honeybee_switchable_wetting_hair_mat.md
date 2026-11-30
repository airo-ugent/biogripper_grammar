---
id: blk_honeybee_switchable_wetting_hair_mat
name: Honeybee switchable-wetting hair mat
organism: Apis mellifera ligustica (Italian honeybee)
structure: 'The bristle mat of the glossal surface treated as a re-entrant roughness
  rather than as a drag device: hair angle, exposed solid area and apparent surface
  energy change together as the hairs are raised or lowered.'
function: It presents a wetting, fluid-holding surface on the loading stroke and a
  low-drag, non-wetting surface on the insertion stroke, so nectar from 25 to 55 percent
  sugar is taken up reliably. Reported as the wettability half of the feeding mechanism.
mechanism: Raising the erection angle increases the glossal surface area exposed to
  the liquid and lowers the apparent contact angle, so the liquid spreads into the
  mat and is held between the bristles; flattening the hairs closes the texture and
  sheds the film. The retraction erection angle stays roughly stable across nectar
  concentrations, so the wetting state is set by the geometry the animal holds rather
  than by the fluid.
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle_erection_angle_deg
  min: 0
  max: 90
  unit: deg
  note: 'the control variable: contact angle falls and surface area rise as it increases
    (Chen 2015)'
- name: bristle_length_mm
  min: 3
  max: 12
  unit: mm
  note: bee 0.032-0.172 mm hairs (Edrees 2019), scaled
- name: bristle_pitch_mm
  min: 3
  max: 6
  unit: mm
  note: 'bee spacing derived: 16-20 hairs round a mid-glossa circumference of about
    0.30 mm gives roughly 0.017 mm, scaled x200 to stay printable'
- name: medium_sugar_concentration_pct_w_w
  min: 25
  max: 55
  unit: '% w/w'
  note: range tested by Chen 2015 as the viscosity proxy; a printed brick is tested
    in one cleaning medium per setting
- name: apparent_contact_angle_shift_deg
  min: null
  max: null
  unit: deg
  note: Chen 2015 reports a decrease with rising erection angle at 35, 45 and 55 percent
    sugar; the abstract gives no magnitudes
- name: pad_diameter_mm
  min: 30
  max: 60
  unit: mm
  note: fingertip-wetting pad sized to the gripper, not to the bee
references:
- doi: 10.1093/jisesa/iev143
  arxiv: null
  title: Switchable Wettability of the Honeybee's Tongue Surface Regulated by Erectable
    Glossal Hairs
  year: 2015
  resolved: true
- doi: 10.1103/physics.15.167
  arxiv: null
  title: Honeybee Tongue Hair Linked to Nectar-Collection Efficiency
  year: 2022
  resolved: true
- doi: 10.3390/insects12090762
  arxiv: null
  title: 'Nectar Feeding by a Honey Bee''s Hairy Tongue: Morphology, Dynamics, and
    Energy-Saving Strategies'
  year: 2021
  resolved: true
- doi: 10.1038/srep15002
  arxiv: null
  title: Energy saving strategies of honeybees in dipping nectar
  year: 2015
  resolved: true
tags:
- wipe
- conform
- capture
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Same organ as the erectable-hair card but a different mechanism (wetting and
  film retention rather than anisotropic drag), so it is the fluid-holding variant
  of the bristle pad: a candidate for carrying cleaning medium to a target instead
  of shedding it. Overlaps pad_bristle (template) and the conforming-pad family. Print
  scale chosen as a fingertip pad 30-60 mm because the mechanism lives in a surface
  texture, so it wants pad area more than reach. No printing evidence in any source
  read or seen at abstract level, so both evidence lists are empty. Doubts: at centimetre
  scale gravity and inertia are large next to the capillary term that the bee exploits,
  so this should be tested as a medium-carrying brush pad and not as a dry-adhesion
  or moisture-puller; Gasparini 2022 is a synopsis of a paper I did not fetch, used
  only for the claim that hair length and diameter set collection efficiency.'
provenance:
  query: honeybee tongue hairs viscous fluid
  seed: s096
  source: openalex
  worker: s096
  batch: 1
---

# Honeybee switchable-wetting hair mat

Organism: Apis mellifera ligustica (Italian honeybee).

Structure. The bristle mat of the glossal surface treated as a re-entrant roughness rather than as a drag device: hair angle, exposed solid area and apparent surface energy change together as the hairs are raised or lowered.

Function. It presents a wetting, fluid-holding surface on the loading stroke and a low-drag, non-wetting surface on the insertion stroke, so nectar from 25 to 55 percent sugar is taken up reliably. Reported as the wettability half of the feeding mechanism.

Mechanism. Raising the erection angle increases the glossal surface area exposed to the liquid and lowers the apparent contact angle, so the liquid spreads into the mat and is held between the bristles; flattening the hairs closes the texture and sheds the film. The retraction erection angle stays roughly stable across nectar concentrations, so the wetting state is set by the geometry the animal holds rather than by the fluid.

Scale: organism 1 to 3 mm; proposed brick 30 to 60 mm.

References:
- Switchable Wettability of the Honeybee's Tongue Surface Regulated by Erectable Glossal Hairs (2015), doi:10.1093/jisesa/iev143
- Honeybee Tongue Hair Linked to Nectar-Collection Efficiency (2022), doi:10.1103/physics.15.167
- Nectar Feeding by a Honey Bee's Hairy Tongue: Morphology, Dynamics, and Energy-Saving Strategies (2021), doi:10.3390/insects12090762
- Energy saving strategies of honeybees in dipping nectar (2015), doi:10.1038/srep15002

Notes. Same organ as the erectable-hair card but a different mechanism (wetting and film retention rather than anisotropic drag), so it is the fluid-holding variant of the bristle pad: a candidate for carrying cleaning medium to a target instead of shedding it. Overlaps pad_bristle (template) and the conforming-pad family. Print scale chosen as a fingertip pad 30-60 mm because the mechanism lives in a surface texture, so it wants pad area more than reach. No printing evidence in any source read or seen at abstract level, so both evidence lists are empty. Doubts: at centimetre scale gravity and inertia are large next to the capillary term that the bee exploits, so this should be tested as a medium-carrying brush pad and not as a dry-adhesion or moisture-puller; Gasparini 2022 is a synopsis of a paper I did not fetch, used only for the claim that hair length and diameter set collection efficiency.
