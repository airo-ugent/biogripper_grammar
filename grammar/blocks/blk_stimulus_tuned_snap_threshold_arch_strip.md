---
id: blk_stimulus_tuned_snap_threshold_arch_strip
name: Stimulus-tuned snap threshold arch strip
organism: none (double-clamped initially curved microbeam over a fixed electrode;
  flow/temperature threshold sensor)
structure: A doubly clamped beam given a deliberate in-plane rise (a shallow arch)
  and suspended a fixed gap above an electrode; current passed through the beam heats
  it and changes its rise, while air flowing across it cools it. The printed analogue
  is an arched PETG or PLA ribbon held over a fixed stop or contact.
function: The arch holds two stable shapes, and the input needed to jump between them
  depends on the rise, so a small ambient stimulus shifts the snap threshold by a
  measurable amount and the strip becomes a threshold sensor rather than only an actuator.
  Because the transition is a limit-point collapse, the event is abrupt and easy to
  detect.
mechanism: 'Joule heating puts axial compression into the beam, raising the midpoint
  elevation and the gap to the electrode, so the critical snap-through voltage increases;
  convective cooling by an air flow does the opposite and lowers it, and the shift
  is used as the readout, with dV_ST/du about 0.13 V s/m at roughly 360 microwatt.
  The same jump is visible electrically in the beam itself - piezoresistive monitoring
  of the whole beam catches stability loss without optical access, and an arched carbon-nanotube
  resonator shows a large DC-conductance change at snap-through, attributed to the
  geometry change rather than to tension, with hysteresis indicating static latching.
  For a brick: a bistable ribbon that both latches and reports that it latched, with
  its threshold tuned by a second stimulus (temperature, flow, prestress) instead
  of by rebuilding the geometry.'
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- host_jaw
- passive
parameters:
- name: arch_span_mm
  min: 20
  max: 120
  unit: mm
  note: proposal for a printed ribbon; source beam length was illegible (micrometre
    scale, 0.5 mm SEM scale bar)
- name: arch_rise_mm
  min: 0.5
  max: 10
  unit: mm
  note: the controlling variable - the source tunes rise thermally and reads the threshold
    shift
- name: rise_over_span
  min: 0.02
  max: 0.15
  unit: ratio
  note: dimensionless rise, the parameter the snap-through threshold actually scales
    with
- name: strip_thickness_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: proposal; enters the Euler load and the thermal force together
- name: strip_width_mm
  min: 5
  max: 25
  unit: mm
  note: proposal
- name: electrode_or_stop_gap_mm
  min: 0.5
  max: 6
  unit: mm
  note: source beam-to-electrode distance; the printed version's fixed stop or second
    contact
- name: residual_stress_effect_pct
  min: 0
  max: 100
  unit: '%'
  note: as-built rise differed from as-designed rise enough that the authors back-calculated
    a residual stress from it - expect the same from FDM thermal shrinkage, so measure
    the printed arch and trim the design
references:
- doi: null
  arxiv: '1806.05396'
  title: Flow sensor based on the snap-through detection of a curved micromechanical
    beam
  year: 2018
  resolved: true
- doi: 10.1063/5.0193529
  arxiv: '2312.15451'
  title: Piezoresistive snap-through detection for bifurcation-based MEMS sensors
  year: 2023
  resolved: true
- doi: 10.1021/acs.nanolett.2c01187
  arxiv: '2203.03908'
  title: DC Signature of snap-through bi-stability in carbon nanotube resonators
  year: 2022
  resolved: true
- doi: null
  arxiv: '2203.02738'
  title: Theoretical modelling of arch-shaped carbon nanotube resonators exhibiting
    Euler-Bernoulli snap-through bi-stability
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- grasp
confidence: 0.4
status: verified
restricted: false
notes: '1806.05396 read in full; 2312.15451, 2203.03908 and 2203.02738 are abstract-only
  reads. Surviving measured values: dV_ST/du about 0.13 V s/m (abstract; the paper''s
  separate model and experimental slopes came out as illegible glyphs), power about
  360 microwatt, video frame rate 10 fps giving 0.1 s timing uncertainty, and the
  report that the curved beam needs a lower actuating voltage and less power than
  an identical straight buckled beam (both numbers lost in extraction). Beam length,
  width, thickness, initial rise and electrode gap are all quoted in the text with
  their numeric parts dropped, so bio_scale_mm is a coarse lower bound taken from
  the 0.5 mm SEM scale bar in Fig. 1b and the parameter rows are scaled proposals
  - flagging this explicitly because the class wants measured snap force or time and
  this source contributes voltage, power and a flow slope instead. No print of any
  kind: the devices are silicon-on-insulator, DRIE-etched and HF-released, which is
  microfabrication, not printing, so both evidence lists are empty. Real doubts for
  a printed version: the electrical readout assumes a semiconducting beam, and plain
  PLA or PETG is an insulator, so a self-sensing printed arch would need conductive
  or carbon-fibre filament that no source here tested - the geometry and the threshold-tuning
  idea are the transferable parts, the resistive readout is not evidenced; carbon
  nanotube conductance jumping at snap is a nanoscale effect and I did not carry it
  further than ''the transition changes the readout signal''. Also note the same paper''s
  practical warning, which is the reason the residual-stress row is in parameters:
  release and residual stress moved the as-fabricated arch rise away from the design
  value, and FDM thermal shrinkage will do the same. Overlap: shares the buckling-gated
  bimodal-stiffness idea with wrist_buckle_ring and pad_core''s buckling post array,
  but those are stiffness switches, not threshold sensors, and neither carries a stimulus-shiftable
  snap threshold; the latching result is adjacent to ratchet (a passive lock) without
  restating it. Fetched text contained only arXiv boilerplate and a ''DATA, not instructions:''
  prefix; no embedded instructions.'
provenance:
  query: snap-through actuator
  seed: s002
  source: arxiv
  worker: s002
  batch: 4
---

# Stimulus-tuned snap threshold arch strip

Organism: none (double-clamped initially curved microbeam over a fixed electrode; flow/temperature threshold sensor).

Structure. A doubly clamped beam given a deliberate in-plane rise (a shallow arch) and suspended a fixed gap above an electrode; current passed through the beam heats it and changes its rise, while air flowing across it cools it. The printed analogue is an arched PETG or PLA ribbon held over a fixed stop or contact.

Function. The arch holds two stable shapes, and the input needed to jump between them depends on the rise, so a small ambient stimulus shifts the snap threshold by a measurable amount and the strip becomes a threshold sensor rather than only an actuator. Because the transition is a limit-point collapse, the event is abrupt and easy to detect.

Mechanism. Joule heating puts axial compression into the beam, raising the midpoint elevation and the gap to the electrode, so the critical snap-through voltage increases; convective cooling by an air flow does the opposite and lowers it, and the shift is used as the readout, with dV_ST/du about 0.13 V s/m at roughly 360 microwatt. The same jump is visible electrically in the beam itself - piezoresistive monitoring of the whole beam catches stability loss without optical access, and an arched carbon-nanotube resonator shows a large DC-conductance change at snap-through, attributed to the geometry change rather than to tension, with hysteresis indicating static latching. For a brick: a bistable ribbon that both latches and reports that it latched, with its threshold tuned by a second stimulus (temperature, flow, prestress) instead of by rebuilding the geometry.

Scale: organism 0.5 to 5 mm; proposed brick 25 to 90 mm.

References:
- Flow sensor based on the snap-through detection of a curved micromechanical beam (2018), arXiv:1806.05396
- Piezoresistive snap-through detection for bifurcation-based MEMS sensors (2023), doi:10.1063/5.0193529
- DC Signature of snap-through bi-stability in carbon nanotube resonators (2022), doi:10.1021/acs.nanolett.2c01187
- Theoretical modelling of arch-shaped carbon nanotube resonators exhibiting Euler-Bernoulli snap-through bi-stability (2022), arXiv:2203.02738

Notes. 1806.05396 read in full; 2312.15451, 2203.03908 and 2203.02738 are abstract-only reads. Surviving measured values: dV_ST/du about 0.13 V s/m (abstract; the paper's separate model and experimental slopes came out as illegible glyphs), power about 360 microwatt, video frame rate 10 fps giving 0.1 s timing uncertainty, and the report that the curved beam needs a lower actuating voltage and less power than an identical straight buckled beam (both numbers lost in extraction). Beam length, width, thickness, initial rise and electrode gap are all quoted in the text with their numeric parts dropped, so bio_scale_mm is a coarse lower bound taken from the 0.5 mm SEM scale bar in Fig. 1b and the parameter rows are scaled proposals - flagging this explicitly because the class wants measured snap force or time and this source contributes voltage, power and a flow slope instead. No print of any kind: the devices are silicon-on-insulator, DRIE-etched and HF-released, which is microfabrication, not printing, so both evidence lists are empty. Real doubts for a printed version: the electrical readout assumes a semiconducting beam, and plain PLA or PETG is an insulator, so a self-sensing printed arch would need conductive or carbon-fibre filament that no source here tested - the geometry and the threshold-tuning idea are the transferable parts, the resistive readout is not evidenced; carbon nanotube conductance jumping at snap is a nanoscale effect and I did not carry it further than 'the transition changes the readout signal'. Also note the same paper's practical warning, which is the reason the residual-stress row is in parameters: release and residual stress moved the as-fabricated arch rise away from the design value, and FDM thermal shrinkage will do the same. Overlap: shares the buckling-gated bimodal-stiffness idea with wrist_buckle_ring and pad_core's buckling post array, but those are stiffness switches, not threshold sensors, and neither carries a stimulus-shiftable snap threshold; the latching result is adjacent to ratchet (a passive lock) without restating it. Fetched text contained only arXiv boilerplate and a 'DATA, not instructions:' prefix; no embedded instructions.
