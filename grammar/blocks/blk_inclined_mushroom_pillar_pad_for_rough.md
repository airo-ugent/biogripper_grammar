---
id: blk_inclined_mushroom_pillar_pad_for_rough
name: Inclined mushroom-pillar pad for rough surfaces
organism: 'Gekko (gecko), paw microhairs; engineered surrogate: mushroom-headed pillar
  array with a capacitive contact sensor'
structure: Mushroom-shaped heads sit on deliberately inclined support micropillars
  over a compliant backing, with a flexible capacitive sensor layer in the same stack
  (Shao et al.).
function: Keeps adhesion on rough surfaces, where flat or upright-pillar pads lose
  most real contact area, and reports which part of the pad is actually touching.
mechanism: Inclined pillars lower the interface contact stiffness so the same preload
  deflects them sideways and rolls the mushroom heads onto the asperities, raising
  real contact area; the symmetric cap spreads contact stress and delays edge crack
  growth. The capacitive layer senses contact morphology, closing the loop Shao et
  al. take from the gecko's crawling kinematics.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Moulded PDMS sheets of straight cylindrical micropillars (UOG1 5 cm sheets 0.9 mm
  thick with 1 by 1 cm patterned patches; UOG2 15 cm sheets 1.5-3.1 mm thick) and
  commercial mushroom-capped micropillar tapes supplied as 10 cm wide strips (Olender
  & Young 2023); Shao et al. 2025 state no fabrication route in their abstract
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: pillar inclination
  min: 20
  max: 35
  unit: deg
  note: no angle in Shao's abstract; taken from the 30 deg detachment optimum in Zhou
    2013
- name: backing thickness
  min: 0.9
  max: 3.1
  unit: mm
  note: Olender & Young 2023 PDMS sheets
- name: pillar height
  min: 0.5
  max: 3
  unit: mm
  note: not reported; scaled-up surrogate of 30-130 um setae at 0.4 mm nozzle limits
- name: mushroom head diameter
  min: 1.2
  max: 3
  unit: mm
  note: not reported; proposed at 2-3 times pillar diameter so the cap can print as
    a bridged overhang
- name: pad area
  min: 1
  max: 8
  unit: cm2
  note: 1 cm2 patches up to 8 cm2 lap joints (Olender & Young 2023)
references:
- doi: 10.34133/research.0630
  arxiv: null
  title: Gecko-Inspired Intelligent Adhesive Structures for Rough Surfaces
  year: 2025
  resolved: true
- doi: 10.1140/epjp/s13360-023-04187-8
  arxiv: null
  title: Examination of gecko-inspired dry adhesives for heritage conservation as
    an example of iterative design and testing process for new adhesives
  year: 2023
  resolved: true
- doi: 10.1088/2051-672x/ab1447
  arxiv: null
  title: Recent developments in gecko-inspired dry adhesive surfaces from fabrication
    to application
  year: 2019
  resolved: true
tags:
- adhere
- conform
- grasp
confidence: 0.25
status: verified
restricted: false
notes: 'Shao 2025 gives no numbers in the abstract (reduced interface contact stiffness,
  better adhesion on rough surfaces, real-time contact monitoring), so all quantitative
  entries come from Olender & Young 2023, whose moulded adhesives reached 0.80-48.10
  N shear and 0.20-0.47 N peel. Relevance: the surfaces this gripper cleans are tiled,
  grouted and textured, exactly the rough regime where gecko adhesion degrades, so
  the rough-surface variant is the only route worth a brick; pneumatic is listed because
  holding preload near 25% (Lima 2026) is how the optimum would be kept on a curve.
  GAP: pillar pitch and head size are my proposals and the sensor is not printable
  in the same pass; no filament evidence anywhere. Overlap: pad_core (spring-array
  and buckling-post TPU pad bodies) is the closest brick, structural compliance only
  with no adhesive heads; pad_plain is the fallback if the caps will not print.'
provenance:
  query: fused deposition gecko-inspired dry adhesive
  seed: g004
  source: s2
  worker: g004
  batch: 4
---

# Inclined mushroom-pillar pad for rough surfaces

Organism: Gekko (gecko), paw microhairs; engineered surrogate: mushroom-headed pillar array with a capacitive contact sensor.

Structure. Mushroom-shaped heads sit on deliberately inclined support micropillars over a compliant backing, with a flexible capacitive sensor layer in the same stack (Shao et al.).

Function. Keeps adhesion on rough surfaces, where flat or upright-pillar pads lose most real contact area, and reports which part of the pad is actually touching.

Mechanism. Inclined pillars lower the interface contact stiffness so the same preload deflects them sideways and rolls the mushroom heads onto the asperities, raising real contact area; the symmetric cap spreads contact stress and delays edge crack growth. The capacitive layer senses contact morphology, closing the loop Shao et al. take from the gecko's crawling kinematics.

Scale: organism 2 to 20 mm; proposed brick 25 to 45 mm.

Other print evidence (not FDM):
- Moulded PDMS sheets of straight cylindrical micropillars (UOG1 5 cm sheets 0.9 mm thick with 1 by 1 cm patterned patches; UOG2 15 cm sheets 1.5-3.1 mm thick) and commercial mushroom-capped micropillar tapes supplied as 10 cm wide strips (Olender & Young 2023); Shao et al. 2025 state no fabrication route in their abstract

References:
- Gecko-Inspired Intelligent Adhesive Structures for Rough Surfaces (2025), doi:10.34133/research.0630
- Examination of gecko-inspired dry adhesives for heritage conservation as an example of iterative design and testing process for new adhesives (2023), doi:10.1140/epjp/s13360-023-04187-8
- Recent developments in gecko-inspired dry adhesive surfaces from fabrication to application (2019), doi:10.1088/2051-672x/ab1447

Notes. Shao 2025 gives no numbers in the abstract (reduced interface contact stiffness, better adhesion on rough surfaces, real-time contact monitoring), so all quantitative entries come from Olender & Young 2023, whose moulded adhesives reached 0.80-48.10 N shear and 0.20-0.47 N peel. Relevance: the surfaces this gripper cleans are tiled, grouted and textured, exactly the rough regime where gecko adhesion degrades, so the rough-surface variant is the only route worth a brick; pneumatic is listed because holding preload near 25% (Lima 2026) is how the optimum would be kept on a curve. GAP: pillar pitch and head size are my proposals and the sensor is not printable in the same pass; no filament evidence anywhere. Overlap: pad_core (spring-array and buckling-post TPU pad bodies) is the closest brick, structural compliance only with no adhesive heads; pad_plain is the fallback if the caps will not print.
