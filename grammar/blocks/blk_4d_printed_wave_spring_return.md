---
id: blk_4d_printed_wave_spring_return
name: 4D printed wave spring return
organism: none (4D-printed bilayer wave spring, axial compression element)
structure: 'A wave spring: a ring of stacked zig-zag waves that carries axial load,
  printed flat as a two-ply bilayer and then deployed into the wave by a thermal stimulus
  so the print layers run along the wave instead of being cut across it.'
function: Transmits a full axial load and returns a mechanism to its rest position
  in a much smaller stacked height than a coil spring, and can be re-deployed by cold
  programming after the waves take plastic set.
mechanism: Direct 4D printing on a fused filament fabrication machine uses bilayer
  actuators that print flat and curl on heating, aligning the layers in the direction
  of the wave. Because the cyclic load is then carried along the deposited material
  rather than across the layer bonds, the layering effect that limits other cyclically
  loaded printed parts is removed, and the springs reached 10^4 cycles without failure.
  Extended cycling causes plastic deformation, which is undone by cold re-programming
  that restores the original mechanical properties.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Deployable polymer wave springs printed as flat bilayers on a fused filament fabrication
  system and thermally deployed, filament not named in the abstract, Chapuis & Shea
  2023
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: free_height
  min: 15
  max: 80
  unit: mm
  note: my proposal; the abstract gives only a free-height reduction relative to coil
    springs, no dimension
- name: outer_diameter
  min: 20
  max: 60
  unit: mm
  note: proposed to fit behind a printed finger or as a wrist preload spring
- name: wave_count
  min: 1
  max: 4
  unit: waves
  note: proposed stacked waves per spring
- name: wave_amplitude
  min: 3
  max: 12
  unit: mm
  note: proposed deployment height of one wave
- name: ply_thickness
  min: 1
  max: 3
  unit: mm
  note: each of the two 4D plies; proposed
- name: deployment_temperature
  min: 50
  max: 90
  unit: degC
  note: thermal stimulus that deploys the flat print; the source abstract says only
    thermal stimulus, range is my PLA/TPU guess
- name: cold_programming_strain
  min: 0
  max: 70
  unit: '%'
  note: re-deployment is by cold programming; 70% applied strain at ambient temperature
    is the closest quantified cold-programming value in this seed (Shadman 2025)
- name: fatigue_life
  min: 10000
  max: 10000
  unit: cycles
  note: 10^4 cycles without failure, reported
references:
- doi: 10.1016/j.matdes.2023.112163
  arxiv: null
  title: Redeployable, 4D printed wave spring actuators
  year: 2023
  resolved: true
tags:
- stiffen
- conform
confidence: 0.6
status: parked
restricted: false
notes: 'Not a snap and not biological: it is the antagonist/energy-storage element
  this mechanism class is missing. Overlap: it is a better-compressing sibling of
  return_strip (extensor-ligament return, thickness 2-5 mm, pretension 0-30 N) and
  of the spring-return route in the wrist brick; it adds FFF evidence that a flat-printed
  then thermally deployed part survives 10^4 loading cycles, which is exactly the
  fatigue wall the PLA bilayer card runs into. It also shares the flat-print-then-heat-deploy
  trick with FreeShell (Yuan 2026). MEASUREMENT GAP: the text file hits/s009/04.txt
  is a raw PDF byte dump (JFIF/PDF header garbage), not extractable text, so I worked
  from the abstract only; no stiffness in N/mm, no snap force, no snap time is available,
  and the filament is not named there either, so bio_scale_mm 20-80 mm is my assumption
  of device scale, not a reported size. print_scale_mm 20-60 mm chosen as a wrist
  or fingertip preload spring that stacks inside a 60 mm finger housing. Highest-value
  follow-up: reprint the flat geometry in PETG and TPU and measure the load-deflection
  curve.'
provenance:
  query: 4D printed bistable shell PLA
  seed: s009
  source: openalex
  worker: s009
  batch: 4
---

# 4D printed wave spring return

Organism: none (4D-printed bilayer wave spring, axial compression element).

Structure. A wave spring: a ring of stacked zig-zag waves that carries axial load, printed flat as a two-ply bilayer and then deployed into the wave by a thermal stimulus so the print layers run along the wave instead of being cut across it.

Function. Transmits a full axial load and returns a mechanism to its rest position in a much smaller stacked height than a coil spring, and can be re-deployed by cold programming after the waves take plastic set.

Mechanism. Direct 4D printing on a fused filament fabrication machine uses bilayer actuators that print flat and curl on heating, aligning the layers in the direction of the wave. Because the cyclic load is then carried along the deposited material rather than across the layer bonds, the layering effect that limits other cyclically loaded printed parts is removed, and the springs reached 10^4 cycles without failure. Extended cycling causes plastic deformation, which is undone by cold re-programming that restores the original mechanical properties.

Scale: organism 20 to 80 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Deployable polymer wave springs printed as flat bilayers on a fused filament fabrication system and thermally deployed, filament not named in the abstract, Chapuis & Shea 2023

References:
- Redeployable, 4D printed wave spring actuators (2023), doi:10.1016/j.matdes.2023.112163

Notes. Not a snap and not biological: it is the antagonist/energy-storage element this mechanism class is missing. Overlap: it is a better-compressing sibling of return_strip (extensor-ligament return, thickness 2-5 mm, pretension 0-30 N) and of the spring-return route in the wrist brick; it adds FFF evidence that a flat-printed then thermally deployed part survives 10^4 loading cycles, which is exactly the fatigue wall the PLA bilayer card runs into. It also shares the flat-print-then-heat-deploy trick with FreeShell (Yuan 2026). MEASUREMENT GAP: the text file hits/s009/04.txt is a raw PDF byte dump (JFIF/PDF header garbage), not extractable text, so I worked from the abstract only; no stiffness in N/mm, no snap force, no snap time is available, and the filament is not named there either, so bio_scale_mm 20-80 mm is my assumption of device scale, not a reported size. print_scale_mm 20-60 mm chosen as a wrist or fingertip preload spring that stacks inside a 60 mm finger housing. Highest-value follow-up: reprint the flat geometry in PETG and TPU and measure the load-deflection curve.
