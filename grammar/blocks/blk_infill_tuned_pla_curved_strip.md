---
id: blk_infill_tuned_pla_curved_strip
name: Infill-tuned PLA curved strip
organism: 'none (curved-axis bending beam: internal lattice inside a printed arch
  strip)'
structure: A gently curved bar printed in PLA with a solid skin over a low-to-medium
  density internal lattice; 27 specimens spanned three curvature radii (500, 750 and
  1000 mm), three infill patterns (grid, triangular and trihexagonal) and three densities
  (20%, 30% and 40%).
function: Dials how much load a curved strip takes and how far it may deflect before
  bottoming out, without changing its outer shape. For a brick it is the tuning knob
  behind a snap ribbon or a wiping strip that must follow a convex surface while keeping
  edge pressure.
mechanism: 'In ASTM three-point bending, raising infill density raises the maximum
  force capacity but reduces the displacement the beam tolerates, trading travel for
  rigidity at fixed geometry. Pattern splits the same mass differently: trihexagonal
  gave the highest displacement and so the best energy absorption, triangular gave
  the greatest rigidity with the least deformation, and grid sat in between with its
  displacement strongly dependent on curvature radius. Curvature itself shifts the
  balance, since straighter beams displaced less and were more stable while more curved
  beams deformed further.'
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence:
- Curved-axis three-point-bend specimens, PLA, fused filament fabrication, Arikan
  and Dogan 2025
other_print_evidence: []
actuation:
- passive
parameters:
- name: infill density
  min: 20
  max: 40
  unit: '%'
  note: the low-to-medium band where internal geometry dominates the response; higher
    density raises maximum force but cuts displacement tolerance
- name: infill pattern
  min: null
  max: null
  unit: enum
  note: grid | triangular | trihexagonal; trihexagonal for travel and energy absorption,
    triangular for rigidity, grid in between
- name: curvature radius, source specimens
  min: 500
  max: 1000
  unit: mm
  note: the three tested radii; more curved beams deformed further and were less stable
- name: curvature radius, proposed brick
  min: 50
  max: 200
  unit: mm
  note: proposed scale-down so one arc fits a fingertip or a finger link; the source
    built no gripper-sized specimen
- name: deflection tolerance
  min: null
  max: null
  unit: mm
  note: the reported response variable (displacement before failure) but no absolute
    values in the accessible abstract
- name: specimen count
  min: 27
  max: 27
  unit: count
  note: 3 radii x 3 patterns x 3 densities, three-point bending to ASTM, useful as
    the sweep size for a template test matrix
references:
- doi: 10.1108/rpj-04-2025-0144
  arxiv: null
  title: Multivariable assessment of ınfill strategies for enhanced mechanical properties
    in 3D-printed curved beams
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- wipe
confidence: 0.6
status: rejected
restricted: false
notes: 'Evidence level is abstract only (no text file supplied for this hit), so no
  force in newtons, stiffness in N/mm or displacement in mm can be recorded; the pattern-versus-density
  ranking is stated by the source as relative, not absolute, and the 500-1000 mm radii
  are far larger than any brick, which is why a separate proposed 50-200 mm radius
  parameter is given. PLA is the right filament for this class, and the finding matters
  because a ribbon''s snap force is set by stored strain, which sparse infill reduces
  at constant outer geometry: pattern and density give a two-axis re-tune without
  reprinting a profile. No bistability is claimed here; these beams bend and are not
  snap-through mechanisms, so this card is a print-parameter companion to the snap-ribbon
  cards rather than a snap mechanism in its own right, and a curator holding to one
  mechanism per card may fold it into the print-bias card instead of shipping it alone.
  Overlap: the library already carries infill as a knob on pad_plain (infill_pct 5-100)
  and on return_strip, but neither ties infill to a curved axis, which is the increment
  here; tip_bistable is untouched. Doubt: quasi-static three-point bending of gently
  curved bars at 20-40% infill is a long way from the cyclic snap-through duty of
  a gripper ribbon. bio_scale_mm mirrors print_scale_mm because organism is none and
  the source reports no gripper-sized part.'
provenance:
  query: fused filament bistable curved beam
  seed: s006
  source: s2
  worker: s006
  batch: 4
---

# Infill-tuned PLA curved strip

Organism: none (curved-axis bending beam: internal lattice inside a printed arch strip).

Structure. A gently curved bar printed in PLA with a solid skin over a low-to-medium density internal lattice; 27 specimens spanned three curvature radii (500, 750 and 1000 mm), three infill patterns (grid, triangular and trihexagonal) and three densities (20%, 30% and 40%).

Function. Dials how much load a curved strip takes and how far it may deflect before bottoming out, without changing its outer shape. For a brick it is the tuning knob behind a snap ribbon or a wiping strip that must follow a convex surface while keeping edge pressure.

Mechanism. In ASTM three-point bending, raising infill density raises the maximum force capacity but reduces the displacement the beam tolerates, trading travel for rigidity at fixed geometry. Pattern splits the same mass differently: trihexagonal gave the highest displacement and so the best energy absorption, triangular gave the greatest rigidity with the least deformation, and grid sat in between with its displacement strongly dependent on curvature radius. Curvature itself shifts the balance, since straighter beams displaced less and were more stable while more curved beams deformed further.

Scale: organism 40 to 100 mm; proposed brick 40 to 100 mm.

FDM evidence:
- Curved-axis three-point-bend specimens, PLA, fused filament fabrication, Arikan and Dogan 2025

References:
- Multivariable assessment of ınfill strategies for enhanced mechanical properties in 3D-printed curved beams (2025), doi:10.1108/rpj-04-2025-0144

Notes. Evidence level is abstract only (no text file supplied for this hit), so no force in newtons, stiffness in N/mm or displacement in mm can be recorded; the pattern-versus-density ranking is stated by the source as relative, not absolute, and the 500-1000 mm radii are far larger than any brick, which is why a separate proposed 50-200 mm radius parameter is given. PLA is the right filament for this class, and the finding matters because a ribbon's snap force is set by stored strain, which sparse infill reduces at constant outer geometry: pattern and density give a two-axis re-tune without reprinting a profile. No bistability is claimed here; these beams bend and are not snap-through mechanisms, so this card is a print-parameter companion to the snap-ribbon cards rather than a snap mechanism in its own right, and a curator holding to one mechanism per card may fold it into the print-bias card instead of shipping it alone. Overlap: the library already carries infill as a knob on pad_plain (infill_pct 5-100) and on return_strip, but neither ties infill to a curved axis, which is the increment here; tip_bistable is untouched. Doubt: quasi-static three-point bending of gently curved bars at 20-40% infill is a long way from the cyclic snap-through duty of a gripper ribbon. bio_scale_mm mirrors print_scale_mm because organism is none and the source reports no gripper-sized part.
