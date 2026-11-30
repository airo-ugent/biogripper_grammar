---
id: blk_crease_augmented_bistable_snap_ribbon
name: Crease-augmented bistable snap ribbon
organism: none (pre-creased elastic strip, clamped and rotated at both ends)
structure: A slender elastic ribbon, clamped at both ends across a fixed gap, carrying
  one localized plastically induced crease at mid-span whose width is much smaller
  than the span. The crease acts as a step-like natural curvature, so the device behaves
  as two matched elastica joined by a hinge that keeps its angle through the motion.
function: 'Not biological: it is a fast programmable snapping actuator. The ribbon
  loads quasistatically while its ends rotate, then dumps almost all stored bending
  energy in one short high-speed jump, which a gripper brick could use as an impulsive
  kick or a latching toggle without any impact-geared motor.'
mechanism: 'Rotating the clamps pushes the arch through a snap-through instability;
  the crease skews the otherwise symmetric energy landscape, raising the bending-energy
  difference between the two stable states, so the released energy converts nearly
  entirely into kinetic energy and the fold is the fastest point of the ribbon. The
  loop is asymmetric: snapping toward the fold direction gives a large discontinuous
  jump, the reverse path is smoother with a smaller jump. Above a critical end gap
  that depends only on the crease angle, bistability and hysteresis vanish and the
  fold height varies continuously with clamp angle, so the same strip is either a
  latch or a spring.'
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
- passive
parameters:
- name: span_length_mm
  min: 40
  max: 120
  unit: mm
  note: proposed brick size; source ribbon length numeral was dropped by the text
    extraction, only its statement that the strip is longer than the cm-scale critical
    origami length survives
- name: strip_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: source varied PET film thickness from 80 to 250 um to avoid plasticity; my
    printed range is the FDM floor (one wall) up to a self-supporting snap wall, and
    the source's own speed gauge scales roughly with thickness at fixed span
- name: crease_angle_deg
  min: 30
  max: 150
  unit: deg
  note: proposed sweep; source tests four crease angles (values lost in extraction)
    and tighter folds terminate the snapping branch at smaller gaps, wider folds snap
    over a broader gap range
- name: end_gap_to_span_ratio
  min: 0.4
  max: 0.9
  unit: dimensionless
  note: proposed; snapping exists only below a crease-dependent threshold gap, and
    widening the gap drops stored bending energy quadratically and snap speed linearly
- name: crease_width_over_span
  min: 0.0
  max: 0.05
  unit: dimensionless
  note: the speed augmentation needs a crease narrow compared with the span; a printed
    hinge line or a pre-folded and set crease both qualify, but the span must stay
    above the critical origami length so the facets stay rigid and the fold stays
    intact over repeated actuation
- name: clamp_angle_at_snap_deg
  min: null
  max: null
  unit: deg
  note: reported as master curves of snap angle versus gap for each crease angle;
    numerals are graphical and absent from the extracted text
- name: material
  min: null
  max: null
  unit: '-'
  note: PETG or PLA printed equivalent of the source's PET film; the source used PET
    film and never printed or moulded its strips
references:
- doi: null
  arxiv: '2410.02402'
  title: Augmented snap-through instability of folded strips
  year: 2024
  resolved: true
tags:
- lock
- stiffen
- capture
- reach
confidence: 0.72
status: verified
restricted: false
notes: 'OVERLAP: adds a control knob (one localized crease plus end gap) that tip_bistable
  does not carry, and it is not one of the four excluded snap mechanisms (hummingbird-jaw
  PVC clamp, spherical rim, anemone pin dome, helical origami coil); it is a structural
  sibling of wrist_waterbomb (crease-based energy storage) and could double as a return_strip
  antagonist. MEASURED VALUES from the source, as demanded by the class brief: strip
  thickness 80-250 um (PET, chosen to avoid plasticity); snap threshold and speed
  are reported as curves only. NO snap force in N and NO snap time in ms are recoverable:
  the arXiv HTML extraction dropped every inline math numeral from this text (e.g.
  ''the fold reaches m/s'' with the value missing), so the fold-versus-flat speed
  ratio, the four crease angles and the gap ratios are all lost - treat this card
  as mechanism-plus-design-rule, not as a force budget, and re-pull from the PDF or
  SI if the synthesis pass needs numbers. PRINT SCALE CHOICE: 40-120 mm span, matching
  the library''s fin_ray segment length range and a cobot fingertip-to-palm distance,
  with 1 wall = 0.8 mm as the printable minimum for a strip that must survive cycling.
  FDM EVIDENCE: none - the source clamps commercial PET film, so both evidence lists
  are empty by the brief''s rule. DOUBT: in PETG a printed or set crease may creep
  and blunt, and the source deliberately stayed thin to avoid plasticity, which is
  exactly the regime a stiffer printed ribbon leaves.'
provenance:
  query: bistable strip snapping
  seed: s001
  source: arxiv
  worker: s001
  batch: 4
---

# Crease-augmented bistable snap ribbon

Organism: none (pre-creased elastic strip, clamped and rotated at both ends).

Structure. A slender elastic ribbon, clamped at both ends across a fixed gap, carrying one localized plastically induced crease at mid-span whose width is much smaller than the span. The crease acts as a step-like natural curvature, so the device behaves as two matched elastica joined by a hinge that keeps its angle through the motion.

Function. Not biological: it is a fast programmable snapping actuator. The ribbon loads quasistatically while its ends rotate, then dumps almost all stored bending energy in one short high-speed jump, which a gripper brick could use as an impulsive kick or a latching toggle without any impact-geared motor.

Mechanism. Rotating the clamps pushes the arch through a snap-through instability; the crease skews the otherwise symmetric energy landscape, raising the bending-energy difference between the two stable states, so the released energy converts nearly entirely into kinetic energy and the fold is the fastest point of the ribbon. The loop is asymmetric: snapping toward the fold direction gives a large discontinuous jump, the reverse path is smoother with a smaller jump. Above a critical end gap that depends only on the crease angle, bistability and hysteresis vanish and the fold height varies continuously with clamp angle, so the same strip is either a latch or a spring.

Scale: organism 10 to 100 mm; proposed brick 40 to 120 mm.

References:
- Augmented snap-through instability of folded strips (2024), arXiv:2410.02402

Notes. OVERLAP: adds a control knob (one localized crease plus end gap) that tip_bistable does not carry, and it is not one of the four excluded snap mechanisms (hummingbird-jaw PVC clamp, spherical rim, anemone pin dome, helical origami coil); it is a structural sibling of wrist_waterbomb (crease-based energy storage) and could double as a return_strip antagonist. MEASURED VALUES from the source, as demanded by the class brief: strip thickness 80-250 um (PET, chosen to avoid plasticity); snap threshold and speed are reported as curves only. NO snap force in N and NO snap time in ms are recoverable: the arXiv HTML extraction dropped every inline math numeral from this text (e.g. 'the fold reaches m/s' with the value missing), so the fold-versus-flat speed ratio, the four crease angles and the gap ratios are all lost - treat this card as mechanism-plus-design-rule, not as a force budget, and re-pull from the PDF or SI if the synthesis pass needs numbers. PRINT SCALE CHOICE: 40-120 mm span, matching the library's fin_ray segment length range and a cobot fingertip-to-palm distance, with 1 wall = 0.8 mm as the printable minimum for a strip that must survive cycling. FDM EVIDENCE: none - the source clamps commercial PET film, so both evidence lists are empty by the brief's rule. DOUBT: in PETG a printed or set crease may creep and blunt, and the source deliberately stayed thin to avoid plasticity, which is exactly the regime a stiffer printed ribbon leaves.
