---
id: blk_printed_shape_memory_elastomer_fiber
name: Printed shape-memory elastomer fiber
organism: None reported (synthetic shape-memory polymer fibers; the source gives no
  organism)
structure: Continuous printed fibers of a shape-memory blend, 30 wt% thermoplastic
  poly(epsilon-caprolactone) in 70% soft thermoplastic elastomeric polyurethane, laid
  down by FDM at a mean diameter of 340 micrometres and by melt electrowriting at
  40 micrometres, including tubes written straight onto a cylindrical collector.
function: No organism. The fibers keep a printed permanent shape, hold a deformed
  temporary shape at use temperature with about 95% shape fixity, and snap back when
  warmed with better than 84% recovery; the printed fibers also self-heal.
mechanism: 'FDM is treated as a fiber-deposition process, so a printed wall is a laid
  fiber whose diameter sets the heat and chain-relaxation path: the 40 micrometre
  fibers recovered 1.5 times faster than the 340 micrometre FDM fibers of the same
  ink. Crystallisable caprolactone domains lock strain in the soft polyurethane matrix
  when cool and release it above the transition temperature, which is what switches
  both shape and bending stiffness of the fiber. For a brick this means writing a
  fiber mat or tuft whose individual fibers stay in the 40 to 340 micrometre band
  and then heat-setting a temporary lay of the bristles.'
bio_scale_mm:
- 0.04
- 0.34
print_scale_mm:
- 15.0
- 60.0
fdm_evidence:
- Shape-memory polymer fibers, 30 wt% poly(epsilon-caprolactone) / 70% soft TPU blend,
  mean fiber diameter 340 micrometres, FDM 4D printing, Tandon 2024
other_print_evidence:
- Melt electrowriting of the same blend into 40 micrometre fibers and tubular constructs
  on a cylindrical collector, Tandon 2024
actuation:
- other
- passive
parameters:
- name: printed fiber diameter
  min: 0.04
  max: 0.34
  unit: mm
  note: MEW 40 micrometres versus FDM 340 micrometres, same ink; diameter sets recovery
    rate (Tandon 2024)
- name: caprolactone fraction
  min: 30
  max: 30
  unit: wt%
  note: switching phase in the blend used for both processes (Tandon 2024)
- name: soft TPU fraction
  min: 70
  max: 70
  unit: wt%
  note: elastomer matrix of the same blend (Tandon 2024)
- name: shape fixity
  min: 95
  max: 95
  unit: '%'
  note: mean reported for both FDM and MEW fibers
- name: shape recovery
  min: 84
  max: null
  unit: '%'
  note: reported as better than 84%
- name: recovery rate ratio
  min: 1.5
  max: 1.5
  unit: x
  note: MEW fibers recover 1.5 times faster than FDM fibers, a pure scaling effect
- name: actuation temperature
  min: null
  max: null
  unit: C
  note: temperature is the stated stimulus but the value is not in the abstract; a
    template needs the blend's transition measured
- name: tuft or mat thickness
  min: null
  max: null
  unit: mm
  note: not reported; proposed by stacking laid fibers
references:
- doi: 10.1002/admt.202400466
  arxiv: null
  title: Performance Comparison of Shape Memory Polymer Structures Printed by Fused
    Deposition Modeling and Melt Electrowriting
  year: 2024
  resolved: true
tags:
- brush
- conform
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'This is the only hit that touches the seed''s real interest, and only as a
  process statement: FDM lays roughly 340 micrometre fibers, so a 5 to 150 mm hair
  or bristle brick printed this way is coarse and stubby, while fine setae need non-FDM
  writing (hence MEW in other_print_evidence). No library brick covers a thermally
  re-shapable print, so it also speaks to the stiffness-switching class and, as a
  fiber, to the pad_bristle family; no hair array is demonstrated in the source. Main
  doubt: the shape-memory behaviour comes from a specific caprolactone/TPU blend rather
  than commodity TPU, PETG or PLA, so confidence that a plain-filament print reproduces
  the mechanism is low; I read only the abstract, and the stent-oriented tube work
  is not a gripper use.'
provenance:
  query: printed hair structures fused deposition modeling TPU
  seed: t011
  source: s2
  worker: t011
  batch: 2
---

# Printed shape-memory elastomer fiber

Organism: None reported (synthetic shape-memory polymer fibers; the source gives no organism).

Structure. Continuous printed fibers of a shape-memory blend, 30 wt% thermoplastic poly(epsilon-caprolactone) in 70% soft thermoplastic elastomeric polyurethane, laid down by FDM at a mean diameter of 340 micrometres and by melt electrowriting at 40 micrometres, including tubes written straight onto a cylindrical collector.

Function. No organism. The fibers keep a printed permanent shape, hold a deformed temporary shape at use temperature with about 95% shape fixity, and snap back when warmed with better than 84% recovery; the printed fibers also self-heal.

Mechanism. FDM is treated as a fiber-deposition process, so a printed wall is a laid fiber whose diameter sets the heat and chain-relaxation path: the 40 micrometre fibers recovered 1.5 times faster than the 340 micrometre FDM fibers of the same ink. Crystallisable caprolactone domains lock strain in the soft polyurethane matrix when cool and release it above the transition temperature, which is what switches both shape and bending stiffness of the fiber. For a brick this means writing a fiber mat or tuft whose individual fibers stay in the 40 to 340 micrometre band and then heat-setting a temporary lay of the bristles.

Scale: organism 0.04 to 0.34 mm; proposed brick 15 to 60 mm.

FDM evidence:
- Shape-memory polymer fibers, 30 wt% poly(epsilon-caprolactone) / 70% soft TPU blend, mean fiber diameter 340 micrometres, FDM 4D printing, Tandon 2024

Other print evidence (not FDM):
- Melt electrowriting of the same blend into 40 micrometre fibers and tubular constructs on a cylindrical collector, Tandon 2024

References:
- Performance Comparison of Shape Memory Polymer Structures Printed by Fused Deposition Modeling and Melt Electrowriting (2024), doi:10.1002/admt.202400466

Notes. This is the only hit that touches the seed's real interest, and only as a process statement: FDM lays roughly 340 micrometre fibers, so a 5 to 150 mm hair or bristle brick printed this way is coarse and stubby, while fine setae need non-FDM writing (hence MEW in other_print_evidence). No library brick covers a thermally re-shapable print, so it also speaks to the stiffness-switching class and, as a fiber, to the pad_bristle family; no hair array is demonstrated in the source. Main doubt: the shape-memory behaviour comes from a specific caprolactone/TPU blend rather than commodity TPU, PETG or PLA, so confidence that a plain-filament print reproduces the mechanism is low; I read only the abstract, and the stent-oriented tube work is not a gripper use.
