---
id: blk_phase_lagged_identical_bristle_carpet
name: Phase-lagged identical bristle carpet
organism: Paramecium (ciliate protozoan), whole-cell metachronal cilia carpet
structure: 'A row of mechanically identical flexible bristles on one backing, each
  carrying an internal grain - printed magnetic particle chains whose angle is fixed
  during the build - stepped by a constant relative angle from neighbour to neighbour
  (Azukizawa 2018: 8 beams at 4 orientations, 45 deg apart). Cui 2023 replaces per-bristle
  programming with a paramagnetic substructure buried in the substrate under an identical
  carpet.'
function: Turns one uniform, globally applied, slowly rotating stimulus into a travelling
  wave of successive deflections, moving fluid or a loaded film along the carpet with
  no per-bristle control or wiring.
mechanism: 'Chain clusters frozen inside each bristle try to align with the flux line,
  so a bristle swings when the field rotates past its own anisotropy angle; the printed
  angle therefore becomes a phase lag, and the array beats in sequence (Azukizawa
  2018). Cui 2023 gets the same result with all-identical cilia in a uniform field
  by letting the buried substructure reshape the field each cilium sees, and switches
  between symplectic and antiplectic metachrony - i.e. reverses transport direction
  - just by changing the relative positions of cilium and substructure. FDM translation:
  print each bristle with a lean or twist whose direction rotates progressively along
  the row, and/or print a stiff buried ridge under alternating bristle roots, so one
  wrist or jaw oscillation produces a sweeping wave.'
bio_scale_mm:
- 0.012
- 0.014
print_scale_mm:
- 14.0
- 40.0
fdm_evidence: []
other_print_evidence:
- 8-beam artificial cilia array, UV-curable urethane acrylate + 10 mass% carbonyl
  iron powder (median 4.36 um), UV-laser stereolithography with magnetic anisotropy
  set during cure, Azukizawa 2018
- Micrometre wireless cilia, direct laser printing of silk fibroin hydrogel beams
  on FePt Janus magnetic particles, metachronally programmable by particle orientation,
  Zhang 2023
- Metachronal cilia array plus worm actuator, UV-curable magnetic gel, 4D printing,
  Shinoda 2019
- Metachronal magnetic artificial cilia with paramagnetic substrate substructure,
  Cui 2023 - process not stated in the text available to me, so listed as unstated
actuation:
- other
- passive
- host_jaw
parameters:
- name: phase_step_deg
  min: 22.5
  max: 45
  unit: deg
  note: 'Azukizawa: neighbour anisotropy offset 45 deg gave a 45 deg phase lag; 22.5
    deg halves the wave period'
- name: lean_grad_deg_per_bristle
  min: 0
  max: 45
  unit: deg
  note: FDM analogue of the magnetic anisotropy angle - printed lean/twist per bristle,
    no field needed
- name: bristle_len_mm
  min: 2
  max: 4
  unit: mm
  note: Azukizawa printed 3.0 mm
- name: bristle_width_mm
  min: 0.2
  max: 1.2
  unit: mm
  note: Azukizawa ~200 um (below a 0.4 mm FDM nozzle; use thin-wall or bridged)
- name: pitch_mm
  min: 2
  max: 3
  unit: mm
  note: Azukizawa 2.0 mm pitch
- name: array_count
  min: 8
  max: 24
  unit: count
  note: Azukizawa demonstrated 8 in one row
- name: substructure_root_offset_mm
  min: 0.2
  max: 1.5
  unit: mm
  note: buried ridge position relative to the bristle root; Cui 2023 shows sign of
    this offset selects symplectic vs antiplectic (direction reverses)
- name: drive_field_mT
  min: 10
  max: 90
  unit: mT
  note: 'only if the filament is magnetic-filled: 10 mT for 180 s to set anisotropy,
    90 mT to actuate (Azukizawa 2018)'
references:
- doi: 10.2494/photopolymer.31.139
  arxiv: null
  title: 3D Printing System of Magnetic Anisotropy for Artificial Cilia
  year: 2018
  resolved: true
- doi: 10.1073/pnas.2304519120
  arxiv: null
  title: Miniaturized metachronal magnetic artificial cilia
  year: 2023
  resolved: true
- doi: 10.1126/sciadv.adf9462
  arxiv: null
  title: 3D-printed micrometer-scale wireless magnetic cilia with metachronal programmability
  year: 2023
  resolved: true
- doi: 10.1149/2.0361909jes
  arxiv: null
  title: Bio-Mimic Motion of 3D-Printed Gel Structures Dispersed with Magnetic Particles
  year: 2019
  resolved: true
- doi: 10.3390/biomimetics9040198
  arxiv: null
  title: Metachronal Motion of Biological and Artificial Cilia
  year: 2024
  resolved: true
- doi: 10.1002/adfm.202300856
  arxiv: null
  title: Artificial Cilia-Bridging the Gap with Nature
  year: 2023
  resolved: true
tags:
- brush
- wipe
- clean
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Restates no single existing brick: overlaps pad_bristle on geometry (see blk_raster_steered_printed_tpu_bristle
  - print-time raster steering already leans bristles) and adds the layout rule the
  library does not have, a progressive per-bristle phase gradient that makes one 1-DOF
  pad oscillation into a directional sweep. Cui 2023 PNAS is an abstract plus a Pure-portal
  record only (no full text reachable here): its measured flow values are not in what
  I read, so no flow rate is quoted; the paper reports metachronal flow generation
  at both low and high Reynolds number with identical cilia in a uniform field. Azukizawa
  2018 measured: 3.0 mm beams, ~200 um wide, aspect ratio ~15, 2.0 mm pitch, 8 beams,
  4 anisotropy orientations, -60 to +60 deg tip deflection at 90 mT, 45 deg phase
  step between neighbours, wavy side walls when chain clusters ran normal to the beam
  (an optical/UV artefact, a warning for filled filaments). Peerlinck 2023 SI: natural
  Paramecium carpet proximity L/a 6, Sperm number 4.5, swept area 44%; artificial
  magnetic carpets 0.3-2.0 proximity, Sperm 0.1-5.8. print_scale_mm 14 mm is the actual
  printed span (8 x 2 mm pitch, Azukizawa) and 40 mm is a full fingertip pad. No FDM
  evidence in this seed: all builds are UV-laser stereolithography, direct laser printing,
  or unstated, so fdm_evidence is empty by the brief''s rule; a magnetic-filled TPU
  filament would be needed to copy the anisotropy route, which is why I list the pure-geometry
  lean-gradient alternative. Confidence is for reproducing the phase-lag carpet, not
  the magnetic drive.'
provenance:
  query: artificial cilia 3D printed
  seed: w007
  source: openalex
  worker: w007
  batch: 4
---

# Phase-lagged identical bristle carpet

Organism: Paramecium (ciliate protozoan), whole-cell metachronal cilia carpet.

Structure. A row of mechanically identical flexible bristles on one backing, each carrying an internal grain - printed magnetic particle chains whose angle is fixed during the build - stepped by a constant relative angle from neighbour to neighbour (Azukizawa 2018: 8 beams at 4 orientations, 45 deg apart). Cui 2023 replaces per-bristle programming with a paramagnetic substructure buried in the substrate under an identical carpet.

Function. Turns one uniform, globally applied, slowly rotating stimulus into a travelling wave of successive deflections, moving fluid or a loaded film along the carpet with no per-bristle control or wiring.

Mechanism. Chain clusters frozen inside each bristle try to align with the flux line, so a bristle swings when the field rotates past its own anisotropy angle; the printed angle therefore becomes a phase lag, and the array beats in sequence (Azukizawa 2018). Cui 2023 gets the same result with all-identical cilia in a uniform field by letting the buried substructure reshape the field each cilium sees, and switches between symplectic and antiplectic metachrony - i.e. reverses transport direction - just by changing the relative positions of cilium and substructure. FDM translation: print each bristle with a lean or twist whose direction rotates progressively along the row, and/or print a stiff buried ridge under alternating bristle roots, so one wrist or jaw oscillation produces a sweeping wave.

Scale: organism 0.012 to 0.014 mm; proposed brick 14 to 40 mm.

Other print evidence (not FDM):
- 8-beam artificial cilia array, UV-curable urethane acrylate + 10 mass% carbonyl iron powder (median 4.36 um), UV-laser stereolithography with magnetic anisotropy set during cure, Azukizawa 2018
- Micrometre wireless cilia, direct laser printing of silk fibroin hydrogel beams on FePt Janus magnetic particles, metachronally programmable by particle orientation, Zhang 2023
- Metachronal cilia array plus worm actuator, UV-curable magnetic gel, 4D printing, Shinoda 2019
- Metachronal magnetic artificial cilia with paramagnetic substrate substructure, Cui 2023 - process not stated in the text available to me, so listed as unstated

References:
- 3D Printing System of Magnetic Anisotropy for Artificial Cilia (2018), doi:10.2494/photopolymer.31.139
- Miniaturized metachronal magnetic artificial cilia (2023), doi:10.1073/pnas.2304519120
- 3D-printed micrometer-scale wireless magnetic cilia with metachronal programmability (2023), doi:10.1126/sciadv.adf9462
- Bio-Mimic Motion of 3D-Printed Gel Structures Dispersed with Magnetic Particles (2019), doi:10.1149/2.0361909jes
- Metachronal Motion of Biological and Artificial Cilia (2024), doi:10.3390/biomimetics9040198
- Artificial Cilia-Bridging the Gap with Nature (2023), doi:10.1002/adfm.202300856

Notes. Restates no single existing brick: overlaps pad_bristle on geometry (see blk_raster_steered_printed_tpu_bristle - print-time raster steering already leans bristles) and adds the layout rule the library does not have, a progressive per-bristle phase gradient that makes one 1-DOF pad oscillation into a directional sweep. Cui 2023 PNAS is an abstract plus a Pure-portal record only (no full text reachable here): its measured flow values are not in what I read, so no flow rate is quoted; the paper reports metachronal flow generation at both low and high Reynolds number with identical cilia in a uniform field. Azukizawa 2018 measured: 3.0 mm beams, ~200 um wide, aspect ratio ~15, 2.0 mm pitch, 8 beams, 4 anisotropy orientations, -60 to +60 deg tip deflection at 90 mT, 45 deg phase step between neighbours, wavy side walls when chain clusters ran normal to the beam (an optical/UV artefact, a warning for filled filaments). Peerlinck 2023 SI: natural Paramecium carpet proximity L/a 6, Sperm number 4.5, swept area 44%; artificial magnetic carpets 0.3-2.0 proximity, Sperm 0.1-5.8. print_scale_mm 14 mm is the actual printed span (8 x 2 mm pitch, Azukizawa) and 40 mm is a full fingertip pad. No FDM evidence in this seed: all builds are UV-laser stereolithography, direct laser printing, or unstated, so fdm_evidence is empty by the brief's rule; a magnetic-filled TPU filament would be needed to copy the anisotropy route, which is why I list the pure-geometry lean-gradient alternative. Confidence is for reproducing the phase-lag carpet, not the magnetic drive.
