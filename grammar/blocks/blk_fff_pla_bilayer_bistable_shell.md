---
id: blk_fff_pla_bilayer_bistable_shell
name: FFF PLA bilayer bistable shell
organism: none (FFF-printed PLA bilayer shell laminate)
structure: Two PLA plies deposited in one Fused Filament Fabrication run at different
  print speeds, so each ply freezes in a different amount of extrusion draw. The mismatched
  pre-strain makes the flat sheet unstable and it rests curled in either of two anticlastic
  shapes.
function: Holds one of two shapes with no power and flips to the other by snap-through
  when pushed, which is the latching a gripper needs to keep a jaw open or closed
  without holding torque.
mechanism: 'Bistability comes from the energetic balance between induced and stored
  pre-strain, arising from entropic elasticity of amorphous chains stretched during
  extrusion. Printing speed is the primary knob and defines a specific bistability
  window, and the two plies need different speeds because the process is inherently
  asymmetric between layers. Cyclic testing shows the bistability is transient: viscoelastic
  stress relaxation decays the pre-strain on repeated actuation.'
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence:
- Bistable bilayer laminates printed by Fused Filament Fabrication with in-situ speed
  programming, PLA, Zhou 2026
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: print_speed
  min: null
  max: null
  unit: mm/s
  note: primary tuning factor and defines the bistability window; the window limits
    are not in the abstract I could read and must be measured on our machine
- name: speed_asymmetry_between_plies
  min: null
  max: null
  unit: '%'
  note: the two layers require differential speeds to reach equilibrium because of
    inherent process asymmetry; magnitude not reported in the abstract
- name: ply_thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: my proposal for a two-ply FFF snap shell; the source abstract gives no dimensions
- name: shell_span
  min: 40
  max: 100
  unit: mm
  note: proposed brick footprint, fingertip to finger segment
- name: stable_states
  min: 2
  max: 2
  unit: count
  note: two stable curved states
- name: cycle_life_before_bistability_decays
  min: null
  max: null
  unit: cycles
  note: cyclic tests confirmed transient bistability limited by viscoelastic stress
    relaxation; no count given in the abstract
- name: stabilisation
  min: null
  max: null
  unit: none
  note: in-situ printing parameters (temperature, cooling) set the internal energetic
    landscape; specifics behind the abstract
references:
- doi: 10.1080/17452759.2026.2618395
  arxiv: null
  title: Rationalising the onset of bistability in polylactic acid (PLA) bilayer laminates
    using Fused Filament Fabrication (FFF)
  year: 2026
  resolved: true
- doi: 10.3390/app10093020
  arxiv: null
  title: 'Control-Based 4D Printing: Adaptive 4D-Printed Systems'
  year: 2020
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.5
status: parked
restricted: false
notes: 'Overlap: restates the snap family of tip_bistable (flytrap snap), which I
  only card here because this source adds an FFF PLA build and a process-parameter
  design rule rather than a new organism. It is not one of the four forbidden snap
  mechanisms (hummingbird-jaw PVC clamp, snap-through spherical rim, sea-anemone bistable
  pin dome, push-triggered helical origami coil). MEASUREMENT GAP for this class:
  no snap force in N and no snap time in ms appear in the abstract I could read; the
  accessible numbers are qualitative (speed sets curvature, differential speeds per
  layer, bistability decays with cycling). bio_scale_mm 50-150 mm is my assumption
  for the specimen scale, not a reported size. print_scale_mm 40-100 mm chosen as
  a fingertip shell to a finger-segment shell so the same brick can be a latching
  fingertip or a two-state finger. The Zolfagharian 2020 review I read states that
  the snap-through energy sensitivity of 4D-printed bistable and multistable compliant
  mechanisms can be controlled by specific 3D-printing features, which is the general
  rule this paper makes concrete for PLA bilayers. Biggest risk for a cleaning gripper:
  relaxation-killed bistability after a few hundred wipe cycles; annealing or PETG
  may be needed, untested here.'
provenance:
  query: 4D printed bistable shell PLA
  seed: s009
  source: openalex
  worker: s009
  batch: 4
---

# FFF PLA bilayer bistable shell

Organism: none (FFF-printed PLA bilayer shell laminate).

Structure. Two PLA plies deposited in one Fused Filament Fabrication run at different print speeds, so each ply freezes in a different amount of extrusion draw. The mismatched pre-strain makes the flat sheet unstable and it rests curled in either of two anticlastic shapes.

Function. Holds one of two shapes with no power and flips to the other by snap-through when pushed, which is the latching a gripper needs to keep a jaw open or closed without holding torque.

Mechanism. Bistability comes from the energetic balance between induced and stored pre-strain, arising from entropic elasticity of amorphous chains stretched during extrusion. Printing speed is the primary knob and defines a specific bistability window, and the two plies need different speeds because the process is inherently asymmetric between layers. Cyclic testing shows the bistability is transient: viscoelastic stress relaxation decays the pre-strain on repeated actuation.

Scale: organism 50 to 150 mm; proposed brick 40 to 100 mm.

FDM evidence:
- Bistable bilayer laminates printed by Fused Filament Fabrication with in-situ speed programming, PLA, Zhou 2026

References:
- Rationalising the onset of bistability in polylactic acid (PLA) bilayer laminates using Fused Filament Fabrication (FFF) (2026), doi:10.1080/17452759.2026.2618395
- Control-Based 4D Printing: Adaptive 4D-Printed Systems (2020), doi:10.3390/app10093020

Notes. Overlap: restates the snap family of tip_bistable (flytrap snap), which I only card here because this source adds an FFF PLA build and a process-parameter design rule rather than a new organism. It is not one of the four forbidden snap mechanisms (hummingbird-jaw PVC clamp, snap-through spherical rim, sea-anemone bistable pin dome, push-triggered helical origami coil). MEASUREMENT GAP for this class: no snap force in N and no snap time in ms appear in the abstract I could read; the accessible numbers are qualitative (speed sets curvature, differential speeds per layer, bistability decays with cycling). bio_scale_mm 50-150 mm is my assumption for the specimen scale, not a reported size. print_scale_mm 40-100 mm chosen as a fingertip shell to a finger-segment shell so the same brick can be a latching fingertip or a two-state finger. The Zolfagharian 2020 review I read states that the snap-through energy sensitivity of 4D-printed bistable and multistable compliant mechanisms can be controlled by specific 3D-printing features, which is the general rule this paper makes concrete for PLA bilayers. Biggest risk for a cleaning gripper: relaxation-killed bistability after a few hundred wipe cycles; annealing or PETG may be needed, untested here.
