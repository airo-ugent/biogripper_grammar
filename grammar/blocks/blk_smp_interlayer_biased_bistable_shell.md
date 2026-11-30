---
id: blk_smp_interlayer_biased_bistable_shell
name: SMP-interlayer biased bistable shell
organism: none (cross-ply bistable shell with a printed shape-memory polymer interlayer)
structure: 'A [0/SMP/90]T shell: a printed shape-memory polymer strip of width w sandwiched
  between two carbon-fibre prepreg plies over a 100 mm x 100 mm planform, co-cured
  in an autoclave so the thermal mismatch locks in anticlastic curvature.'
function: 'Snaps between curled and反-curled stable states; driving it back to the
  curled state grips an object. Design intent is asymmetric effort: hard to snap open,
  easy to snap back, so stiffness in the holding state is kept while the trigger load
  drops.'
mechanism: 'Cooling from the 150 degC cure to 25 degC stores bending strain that the
  laminate releases into two curved equilibria. Warming above the SMP glass transition
  (40-50 degC) collapses its stiffness by more than an order of magnitude, so the
  SMP ply recovers its programmed temporary strain and re-biases the laminate pre-stress:
  snap-through load rises and snap-back load falls. A pneumatic pusher supplies the
  cheap snap-back that closes the grip, and a viscoelastic finite-element model of
  the layup reproduces the load-displacement curves.'
bio_scale_mm:
- 100.0
- 100.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence:
- SMP-7 shape memory polymer interlayer sheet printed on a single-nozzle 3D printer
  (COMBOT-200) sliced in Simplify3D, printing process not stated as fused filament,
  Zhang 2023
- Host [0/SMP/90]T laminate laid up on a mould and autoclave-cured from T700 carbon-fibre
  prepreg, not a print, Zhang 2023
actuation:
- pneumatic
- other
parameters:
- name: laminate_side
  min: 100
  max: 100
  unit: mm
  note: carbon-fibre prepreg size as built
- name: smp_interlayer_width
  min: null
  max: null
  unit: mm
  note: designed as width w of the printed SMP strip; the value is in a figure that
    did not survive the truncated text file
- name: glass_transition
  min: 40
  max: 50
  unit: degC
  note: 'SMP-7 by DMA: storage modulus falls sharply from 40 degC, loss-modulus peak
    at 50 degC'
- name: storage_modulus
  min: 10
  max: 1300
  unit: MPa
  note: 1300 MPa at room temperature, below 100 MPa at 80 degC, below 10 MPa at 130
    degC
- name: relaxation_modulus_35C
  min: 1118
  max: 1382
  unit: MPa
  note: 0.1% strain held 1500 s, glassy state
- name: relaxation_modulus_45C
  min: 484
  max: 1196
  unit: MPa
  note: 'same test in the rubbery state: about 60% of the modulus gone'
- name: cure_temperature_and_dwell
  min: 150
  max: 150
  unit: degC
  note: 3 h hold, then natural cool to 25 degC sets the pre-strain
- name: snap_load_asymmetry
  min: null
  max: null
  unit: N
  note: direction only in the accessible text (snap-through up, snap-back down); the
    magnitudes are figure data I could not read
references:
- doi: 10.21203/rs.3.rs-3145797/v1
  arxiv: null
  title: Experimental Study and Numerical Simulation of Morphing Characteristics of
    Bistable Laminates Embedded with 4D Printed Shape Memory Polymers
  year: 2023
  resolved: true
- doi: 10.3390/app10093020
  arxiv: null
  title: 'Control-Based 4D Printing: Adaptive 4D-Printed Systems'
  year: 2020
  resolved: true
tags:
- grasp
- lock
- stiffen
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'The transferable idea is not the carbon-fibre shell but the ASYMMETRIC SNAP
  LOADS: put a low-melting shape-memory ply off the neutral axis so the state you
  hold is hard to leave and the state you trigger is easy to enter. In our library
  that maps to a PLA/TPU or PETG/PLA bilayer with a printed SMP-equivalent ply, which
  no existing brick does. Overlap: same snap family as tip_bistable (flytrap snap)
  and the sea-anemone bistable pin dome in the library, but those give symmetric snap;
  this is the load-biasing rule, so it adds a new parameter rather than restating
  them. fdm_evidence is deliberately empty: the source says single-nozzle 3D printer
  and a slicer but never FDM, FFF or filament, so per the brief the print goes in
  other_print_evidence. MEASUREMENT GAP: the fetched full text (hits/s009/03.txt)
  is truncated at about 20,000 characters inside section 3.2, before the results,
  so no snap force in N and no snap time is available; the modulus and relaxation
  figures above are all the measured values I have. bio_scale_mm 100 x 100 mm is the
  laminate as built; print_scale_mm 50-100 mm scales it to a finger or fingertip shell.
  The 40-50 degC trigger is a caution: a warm, wet cleaning task could reach it.'
provenance:
  query: 4D printed bistable shell PLA
  seed: s009
  source: openalex
  worker: s009
  batch: 4
---

# SMP-interlayer biased bistable shell

Organism: none (cross-ply bistable shell with a printed shape-memory polymer interlayer).

Structure. A [0/SMP/90]T shell: a printed shape-memory polymer strip of width w sandwiched between two carbon-fibre prepreg plies over a 100 mm x 100 mm planform, co-cured in an autoclave so the thermal mismatch locks in anticlastic curvature.

Function. Snaps between curled and反-curled stable states; driving it back to the curled state grips an object. Design intent is asymmetric effort: hard to snap open, easy to snap back, so stiffness in the holding state is kept while the trigger load drops.

Mechanism. Cooling from the 150 degC cure to 25 degC stores bending strain that the laminate releases into two curved equilibria. Warming above the SMP glass transition (40-50 degC) collapses its stiffness by more than an order of magnitude, so the SMP ply recovers its programmed temporary strain and re-biases the laminate pre-stress: snap-through load rises and snap-back load falls. A pneumatic pusher supplies the cheap snap-back that closes the grip, and a viscoelastic finite-element model of the layup reproduces the load-displacement curves.

Scale: organism 100 to 100 mm; proposed brick 50 to 100 mm.

Other print evidence (not FDM):
- SMP-7 shape memory polymer interlayer sheet printed on a single-nozzle 3D printer (COMBOT-200) sliced in Simplify3D, printing process not stated as fused filament, Zhang 2023
- Host [0/SMP/90]T laminate laid up on a mould and autoclave-cured from T700 carbon-fibre prepreg, not a print, Zhang 2023

References:
- Experimental Study and Numerical Simulation of Morphing Characteristics of Bistable Laminates Embedded with 4D Printed Shape Memory Polymers (2023), doi:10.21203/rs.3.rs-3145797/v1
- Control-Based 4D Printing: Adaptive 4D-Printed Systems (2020), doi:10.3390/app10093020

Notes. The transferable idea is not the carbon-fibre shell but the ASYMMETRIC SNAP LOADS: put a low-melting shape-memory ply off the neutral axis so the state you hold is hard to leave and the state you trigger is easy to enter. In our library that maps to a PLA/TPU or PETG/PLA bilayer with a printed SMP-equivalent ply, which no existing brick does. Overlap: same snap family as tip_bistable (flytrap snap) and the sea-anemone bistable pin dome in the library, but those give symmetric snap; this is the load-biasing rule, so it adds a new parameter rather than restating them. fdm_evidence is deliberately empty: the source says single-nozzle 3D printer and a slicer but never FDM, FFF or filament, so per the brief the print goes in other_print_evidence. MEASUREMENT GAP: the fetched full text (hits/s009/03.txt) is truncated at about 20,000 characters inside section 3.2, before the results, so no snap force in N and no snap time is available; the modulus and relaxation figures above are all the measured values I have. bio_scale_mm 100 x 100 mm is the laminate as built; print_scale_mm 50-100 mm scales it to a finger or fingertip shell. The 40-50 degC trigger is a caution: a warm, wet cleaning task could reach it.
