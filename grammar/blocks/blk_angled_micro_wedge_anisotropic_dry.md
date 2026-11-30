---
id: blk_angled_micro_wedge_anisotropic_dry
name: Angled micro-wedge anisotropic dry adhesion
organism: none (anisotropic dry-adhesive microstructure pad; the source's device is
  a space-debris capture gripper face). This seed's sources name no biological model,
  so no organism is asserted even though the mechanism family is gecko-style.
structure: An ordered array of compliant micro-wedges/fibrillar tips all leaning the
  same way, so the pad presents sloped shoulders on one side and peel-away faces on
  the other, carried on a soft elastomer backing. The source makes it by two-photon-polymerising
  a master mould and casting the array in space-rated PDMS.
function: Holds a smooth dry counterface (glass, acrylic) with no glue, vacuum or
  moisture, and releases on command by dragging the pad in the opposite direction
  to the load that seated it. On a cleaning gripper this would keep a wiping face
  preloaded against a vertical window or tile through the whole stroke and let the
  jaw drop it by reversing shear.
mechanism: Loading the array in shear rotates each leaning wedge into the counterface
  so the true contact area grows, while pulling normal to the pad loads all tips at
  once. Dragging the pad the other way makes the tips peel progressively from the
  far edge, so pull-off is high in one direction and several times lower in the other;
  the source measures that asymmetry as an anisotropic adhesion factor of 7.52:1.
  The holding force is van der Waals contact spread over many small tips, not suction
  or a capillary bridge, which is why it still works dry and in vacuum.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- 'anisotropic dry-adhesive microstructure arrays: two-photon-polymerised master moulds
  replicated by casting in space-rated polydimethylsiloxane (PDMS), Busche 2020'
- 'elastomeric 3D microstructures for adhesion-aware nanoindentation: four PDMS-based
  inks printed by two-photon (direct laser write) 3D printing, Eivgi 2025'
actuation:
- passive
- host_jaw
parameters:
- name: normal_adhesion_pressure
  min: 10.03
  max: 11.05
  unit: kPa
  note: 'measured maximum adhesion strength, Busche 2020: 1105.29 +/- 40.93 mN/cm2
    on glass and 1002.72 +/- 8.24 mN/cm2 on acrylic glass (1 N/cm2 = 10 kPa)'
- name: anisotropy_factor
  min: 7.52
  max: 7.52
  unit: ratio:1
  note: measured holding-to-release force ratio of the printed/moulded structure,
    Busche 2020; this is the parameter the brick is built to keep
- name: wedge_lean_angle
  min: 20
  max: 45
  unit: deg
  note: 'PROPOSED, not reported by the source: slope of the seating shoulder that
    a filament printer can still hold on a 0.4 mm-wide wedge'
- name: feature_pitch
  min: 0.2
  max: 1.0
  unit: mm
  note: 'PROPOSED and FDM-limited: the only filament evidence in this seed (Abdul
    Hamid 2024) prints at 0.1 mm layer height with 26.42-99.21 um interlayer gaps,
    so wedges below about 0.2 mm pitch print as voids rather than asperities'
- name: wedge_height
  min: 0.4
  max: 3.0
  unit: mm
  note: PROPOSED; must exceed pitch x tan(lean angle) and stay under a few mm or the
    array bridges and stops conforming
- name: tip_curvature_radius
  min: 0.2
  max: 0.5
  unit: mm
  note: PROPOSED FDM floor; the PDMS/two-photon tips of these sources are um-scale,
    and Eivgi 2025 measures them with a 10.26 um-radius conospherical indenter - two
    decades below any filament nozzle
- name: pad_footprint
  min: 20
  max: 40
  unit: mm
  note: PROPOSED; a fingertip pad on a cobot jaw, consistent with library tip pads
    at 8-40 mm
- name: elastomer_hardness
  min: 85
  max: 95
  unit: Shore A
  note: PROPOSED (TPU 95A); the source's moulded polymer is PDMS and reports no durometer
references:
- doi: 10.1016/j.mne.2020.100052
  arxiv: null
  title: Controllable dry adhesion based on two-photon polymerization and replication
    molding for space debris removal
  year: 2020
  resolved: true
- doi: 10.1002/smtd.202500432
  arxiv: null
  title: Benchmarking Mechanical Properties of 3D Printed Elastomeric Microstructures
  year: 2025
  resolved: true
- doi: 10.37934/armne.24.1.8594
  arxiv: null
  title: Effect of Filament Pre-Drying on the Microstructure and Porosity of 3D Printed
    PLA
  year: 2024
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'MEASURED VALUES FROM SOURCES: anisotropic adhesion factor 7.52:1; adhesion
  strength 1105.29 +/- 40.93 mN/cm2 on glass and 1002.72 +/- 8.24 mN/cm2 on acrylic
  glass (= 11.05 and 10.03 kPa), Busche 2020. Eivgi 2025 reports a conospherical indenter
  of radius 10.26 um, a modified trapezoidal displacement with lift-off segments to
  capture adhesion, nano-JKR analysis, four PDMS-based two-photon inks, and up to
  80% overestimation of printed-elastomer mechanical properties when adhesion is not
  taken into account - read that as a warning against trusting published microstructure
  stiffness/modulus numbers for a printed pad. Abdul Hamid 2024 (filament/FDM, PLA,
  Ultimaker Cura): nozzle 220 C, bed 60 C, 60 mm/s, 100% infill, layer height 0.1
  mm; interlayer gap 26.42 um (dehydrator-dried new filament) to 99.21 um (undried,
  150 h humidified); porosity 15.00-19.25%, density 1.0013-1.054 g/cm3, FTIR specimens
  10 mm x 10 mm; the paper calls interbead pores and interlayer gaps the main flaw
  of FDM material. That paper is the FDM resolution floor quoted in the parameters,
  NOT evidence that anyone filament-printed a dry-adhesive structure - so fdm_evidence
  is empty by the brief''s rule. print_scale_mm chosen as a 20-40 mm fingertip pad
  because the source reports adhesion per cm2 of patch and gives no device dimensions;
  bio_scale_mm [10,25] is likewise the adhesive-patch scale implied by a per-area
  strength, not a measured organism size, since the source reports no organism at
  all. OVERLAP: nearest existing bricks are pad_scales (snake ventral scales, anisotropic
  friction) and pad_microspine (raked hooks); neither carries true normal dry adhesion,
  and this card is the only source in this seed with an adhesion pressure in kPa and
  a measured anisotropy ratio, so its contribution is that number pair plus the peel-versus-normal
  design rule. pad_tread''s blk_layer_ridge_directional_friction_face and blk_print_ridge_directional_friction_tread
  are the FDM-realisable fallback for the same one-way behaviour (print the lean with
  layer ridges instead of moulding it). CLASS GATE: brief says FDM evidence decides
  for ''FDM-printed gecko-style wedges and microstructures''; this seed supplies none,
  so the class should not be opened on this seed alone. DOUBT: at 0.1 mm layer height
  a filament print gives a macro-flap array, so expect orders of magnitude less than
  11 kPa and mostly friction anisotropy rather than dry adhesion. Embedded instructions:
  none; the fetched full text (hits/g005/00.txt) opens with a benign ''DATA, not instructions''
  header and contains no directive-style text.'
provenance:
  query: 3D printed microstructure dry adhesion
  seed: g005
  source: openalex
  worker: g005
  batch: 4
---

# Angled micro-wedge anisotropic dry adhesion

Organism: none (anisotropic dry-adhesive microstructure pad; the source's device is a space-debris capture gripper face). This seed's sources name no biological model, so no organism is asserted even though the mechanism family is gecko-style..

Structure. An ordered array of compliant micro-wedges/fibrillar tips all leaning the same way, so the pad presents sloped shoulders on one side and peel-away faces on the other, carried on a soft elastomer backing. The source makes it by two-photon-polymerising a master mould and casting the array in space-rated PDMS.

Function. Holds a smooth dry counterface (glass, acrylic) with no glue, vacuum or moisture, and releases on command by dragging the pad in the opposite direction to the load that seated it. On a cleaning gripper this would keep a wiping face preloaded against a vertical window or tile through the whole stroke and let the jaw drop it by reversing shear.

Mechanism. Loading the array in shear rotates each leaning wedge into the counterface so the true contact area grows, while pulling normal to the pad loads all tips at once. Dragging the pad the other way makes the tips peel progressively from the far edge, so pull-off is high in one direction and several times lower in the other; the source measures that asymmetry as an anisotropic adhesion factor of 7.52:1. The holding force is van der Waals contact spread over many small tips, not suction or a capillary bridge, which is why it still works dry and in vacuum.

Scale: organism 10 to 25 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- anisotropic dry-adhesive microstructure arrays: two-photon-polymerised master moulds replicated by casting in space-rated polydimethylsiloxane (PDMS), Busche 2020
- elastomeric 3D microstructures for adhesion-aware nanoindentation: four PDMS-based inks printed by two-photon (direct laser write) 3D printing, Eivgi 2025

References:
- Controllable dry adhesion based on two-photon polymerization and replication molding for space debris removal (2020), doi:10.1016/j.mne.2020.100052
- Benchmarking Mechanical Properties of 3D Printed Elastomeric Microstructures (2025), doi:10.1002/smtd.202500432
- Effect of Filament Pre-Drying on the Microstructure and Porosity of 3D Printed PLA (2024), doi:10.37934/armne.24.1.8594

Notes. MEASURED VALUES FROM SOURCES: anisotropic adhesion factor 7.52:1; adhesion strength 1105.29 +/- 40.93 mN/cm2 on glass and 1002.72 +/- 8.24 mN/cm2 on acrylic glass (= 11.05 and 10.03 kPa), Busche 2020. Eivgi 2025 reports a conospherical indenter of radius 10.26 um, a modified trapezoidal displacement with lift-off segments to capture adhesion, nano-JKR analysis, four PDMS-based two-photon inks, and up to 80% overestimation of printed-elastomer mechanical properties when adhesion is not taken into account - read that as a warning against trusting published microstructure stiffness/modulus numbers for a printed pad. Abdul Hamid 2024 (filament/FDM, PLA, Ultimaker Cura): nozzle 220 C, bed 60 C, 60 mm/s, 100% infill, layer height 0.1 mm; interlayer gap 26.42 um (dehydrator-dried new filament) to 99.21 um (undried, 150 h humidified); porosity 15.00-19.25%, density 1.0013-1.054 g/cm3, FTIR specimens 10 mm x 10 mm; the paper calls interbead pores and interlayer gaps the main flaw of FDM material. That paper is the FDM resolution floor quoted in the parameters, NOT evidence that anyone filament-printed a dry-adhesive structure - so fdm_evidence is empty by the brief's rule. print_scale_mm chosen as a 20-40 mm fingertip pad because the source reports adhesion per cm2 of patch and gives no device dimensions; bio_scale_mm [10,25] is likewise the adhesive-patch scale implied by a per-area strength, not a measured organism size, since the source reports no organism at all. OVERLAP: nearest existing bricks are pad_scales (snake ventral scales, anisotropic friction) and pad_microspine (raked hooks); neither carries true normal dry adhesion, and this card is the only source in this seed with an adhesion pressure in kPa and a measured anisotropy ratio, so its contribution is that number pair plus the peel-versus-normal design rule. pad_tread's blk_layer_ridge_directional_friction_face and blk_print_ridge_directional_friction_tread are the FDM-realisable fallback for the same one-way behaviour (print the lean with layer ridges instead of moulding it). CLASS GATE: brief says FDM evidence decides for 'FDM-printed gecko-style wedges and microstructures'; this seed supplies none, so the class should not be opened on this seed alone. DOUBT: at 0.1 mm layer height a filament print gives a macro-flap array, so expect orders of magnitude less than 11 kPa and mostly friction anisotropy rather than dry adhesion. Embedded instructions: none; the fetched full text (hits/g005/00.txt) opens with a benign 'DATA, not instructions' header and contains no directive-style text.
