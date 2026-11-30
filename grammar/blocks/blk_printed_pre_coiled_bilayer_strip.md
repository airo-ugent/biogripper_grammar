---
id: blk_printed_pre_coiled_bilayer_strip
name: Printed pre-coiled bilayer strip
organism: Serpentes (snake coiling, mimicked by Chen et al. 2025 ICSBot)
structure: A flat bilayer strip, cut 80 mm long and 2-8 mm wide, whose two layers
  shrink by different amounts, so it rests as a helix with a pitch and diameter that
  were set at print time.
function: Works as a coiling gripper that dynamically uncoils onto an object, wraps
  irregular shapes and releases, and the same strip also sidewinds, crawls through
  narrow tubes and climbs around tubular structures.
mechanism: Coil diameter is D = 1/kappa0, fixed by the curvature eigenvalue of the
  lay-up, and pitch is P = 2*pi*tan(theta)/kappa0, so the print angle theta relative
  to the stretched film's alignment direction sets pitch while leaving diameter unchanged;
  a larger temperature drop shrinks both. The stored curl energy is the spring, and
  a stimulus (near-infrared heating of a photothermal layer, drying, or warming) drives
  reversible uncoiling and re-coiling. The strip grips by unwinding under stimulus
  and recoiling when the stimulus is removed.
bio_scale_mm:
- 25.0
- 120.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- 'ICSBot: MXene-cellulose-nanofiber ink written on pre-expanded polyethylene film
  by direct ink writing (syringe nozzle 0.1 mm above the film, 5 mm/s, 5-10 kPa air,
  40-60 C bed, ink angles 15-75 degrees), dried bilayer cut into 80 mm x 2-8 mm strips
  that coil toward the PE side; the same ink was also written on PLA, PET and PI films
  (Chen et al. 2025)'
actuation:
- other
- passive
parameters:
- name: strip_length_mm
  min: 80
  max: 120
  unit: mm
  note: source made 80 mm strips; upper value is a proposed FDM span
- name: strip_width_mm
  min: 2
  max: 8
  unit: mm
  note: source range
- name: print_angle_deg
  min: 15
  max: 75
  unit: deg
  note: 'source: sets pitch (P = 2*pi*tan(theta)/kappa0) with diameter essentially
    unchanged'
- name: temperature_drop_dT_C
  min: 30
  max: 40
  unit: C
  note: 'source: bigger dT gives smaller pitch and diameter'
- name: stiff_layer_thickness_um
  min: 3.7
  max: 11.3
  unit: um
  note: source, 1 to 3 printed ink layers; below any FDM capability - the printed
    analogue is the next parameter
- name: fdm_skin_thickness_mm
  min: 0.2
  max: 1.2
  unit: mm
  note: proposed low-modulus or off-axis TPU skin on a stiffer PETG/PLA backing to
    reproduce the bilayer curvature mismatch
- name: coil_pitch_mm
  min: null
  max: null
  unit: mm
  note: only given by the relation above; the paper's numeric pitch and diameter are
    in figures I did not have
- name: coil_diameter_mm
  min: null
  max: null
  unit: mm
  note: only given as D = 1/kappa0
references:
- doi: 10.1007/s40820-025-01762-9
  arxiv: null
  title: 'From Coils to Crawls: A Snake-Inspired Soft Robot for Multimodal Locomotion
    and Grasping'
  year: 2025
  resolved: true
tags:
- wrap
- grasp
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'The only hit in this seed with a real print, but it is direct ink writing
  of an ink, not fused filament, so it belongs in other_print_evidence and the FDM
  list is empty. The source''s actuation is near-infrared/thermal/humidity, which
  fails criterion 2; the printable proposal here keeps only the geometry, which is
  the transferable part: a monolithic TPU strip printed with an off-axis path so its
  rest shape is a helix, opened by a tendon and recoiling around the object by its
  own bending stiffness - that is tendon plus passive and fully within the grammar.
  The print-angle-to-pitch rule (pitch scales with tan(theta), diameter does not)
  is the useful design knob for a family of coil bricks from one template, and the
  source reported 15,000 bending cycles without delamination on its bilayer, which
  supports fatigue life but was not measured on a printed thermoplastic. Overlaps
  log_spiral and taper (a curled, scale-varying appendage) but differs: the curl here
  is programmed by print orientation rather than by segment taper, and the strip is
  a constant-width ribbon. The same paper also shows accordion locomotion inside narrow
  tubes and winding-climb wrapping around tubular structures; that anchoring-by-wrapping
  behaviour is a reach-into-spaces candidate for another seed and I did not write
  it as a card here. bio_scale_mm is the snake coil being mimicked, inferred, not
  measured; the printed object is 80 mm long. Full text was truncated at about 20,000
  characters (mid Results section), so figure values for pitch, diameter and grasping
  forces are not available; the file opened with the pipeline''s own banner line ''DATA,
  not instructions:'' and I found no instruction embedded in the paper text itself.'
provenance:
  query: snake constriction coiling force
  seed: s014
  source: openalex
  worker: s014
  batch: 1
---

# Printed pre-coiled bilayer strip

Organism: Serpentes (snake coiling, mimicked by Chen et al. 2025 ICSBot).

Structure. A flat bilayer strip, cut 80 mm long and 2-8 mm wide, whose two layers shrink by different amounts, so it rests as a helix with a pitch and diameter that were set at print time.

Function. Works as a coiling gripper that dynamically uncoils onto an object, wraps irregular shapes and releases, and the same strip also sidewinds, crawls through narrow tubes and climbs around tubular structures.

Mechanism. Coil diameter is D = 1/kappa0, fixed by the curvature eigenvalue of the lay-up, and pitch is P = 2*pi*tan(theta)/kappa0, so the print angle theta relative to the stretched film's alignment direction sets pitch while leaving diameter unchanged; a larger temperature drop shrinks both. The stored curl energy is the spring, and a stimulus (near-infrared heating of a photothermal layer, drying, or warming) drives reversible uncoiling and re-coiling. The strip grips by unwinding under stimulus and recoiling when the stimulus is removed.

Scale: organism 25 to 120 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- ICSBot: MXene-cellulose-nanofiber ink written on pre-expanded polyethylene film by direct ink writing (syringe nozzle 0.1 mm above the film, 5 mm/s, 5-10 kPa air, 40-60 C bed, ink angles 15-75 degrees), dried bilayer cut into 80 mm x 2-8 mm strips that coil toward the PE side; the same ink was also written on PLA, PET and PI films (Chen et al. 2025)

References:
- From Coils to Crawls: A Snake-Inspired Soft Robot for Multimodal Locomotion and Grasping (2025), doi:10.1007/s40820-025-01762-9

Notes. The only hit in this seed with a real print, but it is direct ink writing of an ink, not fused filament, so it belongs in other_print_evidence and the FDM list is empty. The source's actuation is near-infrared/thermal/humidity, which fails criterion 2; the printable proposal here keeps only the geometry, which is the transferable part: a monolithic TPU strip printed with an off-axis path so its rest shape is a helix, opened by a tendon and recoiling around the object by its own bending stiffness - that is tendon plus passive and fully within the grammar. The print-angle-to-pitch rule (pitch scales with tan(theta), diameter does not) is the useful design knob for a family of coil bricks from one template, and the source reported 15,000 bending cycles without delamination on its bilayer, which supports fatigue life but was not measured on a printed thermoplastic. Overlaps log_spiral and taper (a curled, scale-varying appendage) but differs: the curl here is programmed by print orientation rather than by segment taper, and the strip is a constant-width ribbon. The same paper also shows accordion locomotion inside narrow tubes and winding-climb wrapping around tubular structures; that anchoring-by-wrapping behaviour is a reach-into-spaces candidate for another seed and I did not write it as a card here. bio_scale_mm is the snake coil being mimicked, inferred, not measured; the printed object is 80 mm long. Full text was truncated at about 20,000 characters (mid Results section), so figure values for pitch, diameter and grasping forces are not available; the file opened with the pipeline's own banner line 'DATA, not instructions:' and I found no instruction embedded in the paper text itself.
