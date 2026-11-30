---
id: blk_wet_tamped_pollen_load_cohesion
name: Wet-tamped pollen load cohesion
organism: Apis mellifera (western honey bee)
structure: 'Not an organ but the carried load itself: thousands of dry pollen grains
  bound into a firm pellet 1.5 to 2.5 mm across, formed on the third pair of legs.
  The bee wets the grains with nectar and gland secretions while it rolls and presses
  the mass.'
function: It converts a free-flowing dust into a coherent package that survives flight,
  handling and storage in the comb, where it ferments into bee bread. Without the
  added liquid the same grains would shake off the basket on the first turn.
mechanism: A few per cent of liquid puts a capillary bridge at every grain contact,
  which gives the pile a yield stress; tamping then draws the grains close enough
  that the bridges are short and strong. The result is a plug that holds its shape
  under its own weight yet is still loose enough to be crushed apart, and it sheds
  surplus liquid as it is formed. For a print this means a capture face paired with
  a tamp and a flexible collar, so dust and grit become one removable plug instead
  of a spill.
bio_scale_mm:
- 1.5
- 2.5
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: liquid fraction
  min: 5
  max: 30
  unit: wt %
  note: fresh bee-collected loads are reported at 20 to 30 g water per 100 g
- name: particle size
  min: 0.0025
  max: 0.25
  unit: mm
  note: pollen grains as reported; printed brick should handle 0.05 to 8 mm debris
- name: plug diameter
  min: 2
  max: 30
  unit: mm
  note: bee load is 1.5 to 2.5 mm; scaled to a fingertip tamp face
- name: tamp pressure
  min: 5
  max: 50
  unit: kPa
  note: the library's 5 N tip bench on a 30 mm dish is about 7 kPa
- name: collar draft angle
  min: 0
  max: 20
  unit: deg
  note: so the formed plug can be ejected
- name: collar wall thickness
  min: 1
  max: 4
  unit: mm
  note: TPU hoop that yields when the plug firms up
- name: debris angularity
  min: null
  max: null
  unit: null
  note: angular grit tamps into a stronger plug than rounded dust; wet lint and hair
    bridge by fibre contact instead
references:
- doi: 10.36547/ae.2019.1.4.41-47
  arxiv: null
  title: Bee Pollen – Nutritional and Toxicological Aspects
  year: 2019
  resolved: true
- doi: 10.1007/0-306-48380-7_1016
  arxiv: null
  title: Corbicula
  year: 2006
  resolved: true
tags:
- capture
- clean
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap to declare: jamming_string also turns a loose granular mass solid,
  but that brick stiffens by tendon tension in a bead string and is dry and repeatable,
  while this one is capillary, needs moisture and is a one-shot capture. Value for
  the task set is the wet cases (wiping a wet tile S1, a concave bowl S2) where the
  debris is already damp and a tamp face can pick it up as a plug. Weakness, and the
  reason confidence is low: dry dust will not hold, and dosing liquid from inside
  a gripper is a design smell, so the honest version relies on the wet target surface
  or a damp held cloth. The 2019 source states the facts (grains put together with
  nectar and gland secretions, loads 1.5 to 2.5 mm, 20 to 30 per cent water); the
  capillary-bridge explanation of why that binds is mine, not the paper''s. No print
  evidence in this seed.'
provenance:
  query: bee pollen basket corbicula
  seed: s100
  source: openalex
  worker: s100
  batch: 1
---

# Wet-tamped pollen load cohesion

Organism: Apis mellifera (western honey bee).

Structure. Not an organ but the carried load itself: thousands of dry pollen grains bound into a firm pellet 1.5 to 2.5 mm across, formed on the third pair of legs. The bee wets the grains with nectar and gland secretions while it rolls and presses the mass.

Function. It converts a free-flowing dust into a coherent package that survives flight, handling and storage in the comb, where it ferments into bee bread. Without the added liquid the same grains would shake off the basket on the first turn.

Mechanism. A few per cent of liquid puts a capillary bridge at every grain contact, which gives the pile a yield stress; tamping then draws the grains close enough that the bridges are short and strong. The result is a plug that holds its shape under its own weight yet is still loose enough to be crushed apart, and it sheds surplus liquid as it is formed. For a print this means a capture face paired with a tamp and a flexible collar, so dust and grit become one removable plug instead of a spill.

Scale: organism 1.5 to 2.5 mm; proposed brick 20 to 45 mm.

References:
- Bee Pollen – Nutritional and Toxicological Aspects (2019), doi:10.36547/ae.2019.1.4.41-47
- Corbicula (2006), doi:10.1007/0-306-48380-7_1016

Notes. Overlap to declare: jamming_string also turns a loose granular mass solid, but that brick stiffens by tendon tension in a bead string and is dry and repeatable, while this one is capillary, needs moisture and is a one-shot capture. Value for the task set is the wet cases (wiping a wet tile S1, a concave bowl S2) where the debris is already damp and a tamp face can pick it up as a plug. Weakness, and the reason confidence is low: dry dust will not hold, and dosing liquid from inside a gripper is a design smell, so the honest version relies on the wet target surface or a damp held cloth. The 2019 source states the facts (grains put together with nectar and gland secretions, loads 1.5 to 2.5 mm, 20 to 30 per cent water); the capillary-bridge explanation of why that binds is mine, not the paper's. No print evidence in this seed.
