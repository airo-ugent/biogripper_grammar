---
id: blk_prebuckled_sheet_near_boundary_wave_pump
name: Prebuckled sheet near-boundary wave pump
organism: Achatina fulica (giant African land snail) pedal-wave unit, replicated as
  a magnetic soft-composite sheet by Liu 2026
structure: One pedal-wave period built as a thin rectangular elastic sheet (12 mm
  long, 3 mm wide, 0.15 mm thick) with NdFeB microparticles programmed into a harmonic
  magnetisation profile, its ends clamped a little closer than its own length so it
  rests as a constant-curvature arc a fraction of a millimetre above the surface.
  Several units sit side by side on a stiffer, prestretched frame with longitudinal
  ridges.
function: Swept by a rotating field the arc turns into a travelling wave that pumps
  a thin liquid layer along an open surface or along the inside of a tube, moving
  fluid with no channel, seal or check valve; pressed against a lubricated wall the
  same sheet gives the adhesive crawling mode. For a gripper this is a wiping face
  that continually moves the fluid it is dragging instead of leaving it pooled.
mechanism: The travelling trough squeezes fluid ahead of it and lets it refill behind,
  and rectification comes from coupling that lubrication pressure to hydrostatic pressure
  - a reciprocal heave would be time-reversible, so the phase travel along the sheet
  is what makes the flow one-way. A half-period profile dwells about 0.476 of each
  cycle near its extremes and snaps between them, breaking continuous propagation,
  while one or two periods over the span cut the dwell to about 0.024 of a cycle and
  give a smooth travelling wave. The frame must be stiffer than the sheet (4.48 MPa
  against 1.29 MPa, with longitudinal ridges carrying the tension) or the whole structure
  bends instead of pumping, and stacking units with tuned spatial plus temporal phase
  multiplies the flow.
bio_scale_mm:
- 30.0
- 100.0
print_scale_mm:
- 12.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 'Undulatory unit and soft frame: polymer matrix loaded with NdFeB microparticles
  plus a stiffer ridged frame, built and assembled by mechanically guided 3D assembly;
  fabrication process not stated in the fetched excerpt (Liu 2026)'
actuation:
- other
- pneumatic
- servo
parameters:
- name: unit length L
  min: 12
  max: 60
  unit: mm
  note: 12 mm as built by Liu 2026; 60 mm is a fingertip-length array
- name: unit width w
  min: 3
  max: 30
  unit: mm
  note: 3 mm as built (Liu 2026)
- name: sheet thickness t
  min: 0.15
  max: 1.2
  unit: mm
  note: 0.15 mm as built; Liu 2026 sweeps t and reports wave amplitude and trough
    travel against it. FDM realistically starts near 0.4 mm, so a printed brick trades
    thickness for drive amplitude
- name: clamped span l (arc prebuckle)
  min: 11.3
  max: 55
  unit: mm
  note: must stay shorter than L; (L-l)/L = 5.8% in Liu 2026
- name: gap height H above the substrate
  min: 0.75
  max: 3
  unit: mm
  note: Liu 2026 actuates units at several H and reports amplitude and trough travel
    distance vs H; only the 0.75 mm value is in the text I read
- name: wave periods per unit
  min: 1
  max: 2
  unit: '-'
  note: half-period profile dwells 0.476 T near extremes, one period only 0.024 T
    (Liu 2026)
- name: frame-to-sheet stiffness ratio
  min: 3
  max: 4
  unit: '-'
  note: 4.48 MPa frame against 1.29 MPa sheet; achievable in one print by swapping
    solid TPU for low-infill TPU
- name: drive frequency
  min: 1
  max: 5
  unit: Hz
  note: 2 Hz at 70 mT rotating field in Liu 2026
references:
- doi: 10.1126/sciadv.aea2598
  arxiv: null
  title: Bioinspired milliscale near-boundary undulatory motion for fluid transport
    and adhesive locomotion
  year: 2026
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Nearest existing bricks are blk_buckling_honeycomb_bimodal_stiffness and blk_constant_force_tapered_waterbomb_panel
  (both exploit thin-shell post-buckling for stiffness, not for pumping) and blk_propagating_bend_wave_to_the_tip
  (a bend wave down a chain, not a near-boundary film pump): the library has no fluid-film
  transport brick, which is the gap this card fills. bio_scale_mm [30, 100] is my
  estimate for a snail foot, since the source sizes the robot and not the animal;
  print_scale_mm [12, 60] uses Liu 2026''s own 12 mm unit as the floor and a fingertip-length
  array as the ceiling. Residual doubt: the only thing I can prove about the mechanism
  is from the introduction plus the waveform characterisation - the fetched excerpt
  stops before the pumping and robot results, and the fabrication route (cast magnetic
  elastomer, not filament) is not in the text I read, so no FDM claim is made. A printed
  version has to replace magnetic body torque with phased local forcing.'
provenance:
  query: snail foot adhesive locomotion pedal waves
  seed: b038
  source: s2
  worker: b038
  batch: 3
---

# Prebuckled sheet near-boundary wave pump

Organism: Achatina fulica (giant African land snail) pedal-wave unit, replicated as a magnetic soft-composite sheet by Liu 2026.

Structure. One pedal-wave period built as a thin rectangular elastic sheet (12 mm long, 3 mm wide, 0.15 mm thick) with NdFeB microparticles programmed into a harmonic magnetisation profile, its ends clamped a little closer than its own length so it rests as a constant-curvature arc a fraction of a millimetre above the surface. Several units sit side by side on a stiffer, prestretched frame with longitudinal ridges.

Function. Swept by a rotating field the arc turns into a travelling wave that pumps a thin liquid layer along an open surface or along the inside of a tube, moving fluid with no channel, seal or check valve; pressed against a lubricated wall the same sheet gives the adhesive crawling mode. For a gripper this is a wiping face that continually moves the fluid it is dragging instead of leaving it pooled.

Mechanism. The travelling trough squeezes fluid ahead of it and lets it refill behind, and rectification comes from coupling that lubrication pressure to hydrostatic pressure - a reciprocal heave would be time-reversible, so the phase travel along the sheet is what makes the flow one-way. A half-period profile dwells about 0.476 of each cycle near its extremes and snaps between them, breaking continuous propagation, while one or two periods over the span cut the dwell to about 0.024 of a cycle and give a smooth travelling wave. The frame must be stiffer than the sheet (4.48 MPa against 1.29 MPa, with longitudinal ridges carrying the tension) or the whole structure bends instead of pumping, and stacking units with tuned spatial plus temporal phase multiplies the flow.

Scale: organism 30 to 100 mm; proposed brick 12 to 60 mm.

Other print evidence (not FDM):
- Undulatory unit and soft frame: polymer matrix loaded with NdFeB microparticles plus a stiffer ridged frame, built and assembled by mechanically guided 3D assembly; fabrication process not stated in the fetched excerpt (Liu 2026)

References:
- Bioinspired milliscale near-boundary undulatory motion for fluid transport and adhesive locomotion (2026), doi:10.1126/sciadv.aea2598

Notes. Nearest existing bricks are blk_buckling_honeycomb_bimodal_stiffness and blk_constant_force_tapered_waterbomb_panel (both exploit thin-shell post-buckling for stiffness, not for pumping) and blk_propagating_bend_wave_to_the_tip (a bend wave down a chain, not a near-boundary film pump): the library has no fluid-film transport brick, which is the gap this card fills. bio_scale_mm [30, 100] is my estimate for a snail foot, since the source sizes the robot and not the animal; print_scale_mm [12, 60] uses Liu 2026's own 12 mm unit as the floor and a fingertip-length array as the ceiling. Residual doubt: the only thing I can prove about the mechanism is from the introduction plus the waveform characterisation - the fetched excerpt stops before the pumping and robot results, and the fabrication route (cast magnetic elastomer, not filament) is not in the text I read, so no FDM claim is made. A printed version has to replace magnetic body torque with phased local forcing.
