---
id: blk_laterally_driven_bristle_field_pump
name: Laterally driven bristle field pump
organism: 'none (device part: bristle field of a linear-drive powered brush head in
  contact with a surface)'
structure: A dense field of identical flexible filaments standing normal to a rigid
  head, driven side-to-side while pressed into a surface, so every filament is a preloaded
  bent cantilever whose tip is temporarily stuck at the contact.
function: Turns a purely horizontal drive into cleaning action that also lifts and
  re-lands the head, keeping the whole field in contact over a curved target instead
  of skimming it, and it does so at the 1-2.5 N loads an operator or a cobot applies.
mechanism: During half of each stroke the bristles bend and their tips hold by friction
  while the head keeps moving, storing elastic energy; when the drive reverses, that
  stored bend plus the friction reversal is released along the filament axis, so the
  head is pulled into a vertical translation of up to 250 um. The single-filament
  flexural model reproduced the measured force traces and the fast-video head motion,
  and the vertical signal in the FFT sits at the drive frequency and its harmonics
  rather than at a separate pumping frequency. The same discrete-flexible-filament
  picture with penalty contact predicts both normal and tangential interface forces
  from head motion alone, validated against load cells on a robot end-effector.
bio_scale_mm:
- 9.0
- 30.5
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: normal_contact_load_n
  min: 1.0
  max: 2.5
  unit: N
  note: brushing loads at which the vertical translation was measured; same window
    as the 2.5 N in Wüthrich 2026
- name: induced_normal_translation_mm
  min: 0.0
  max: 0.25
  unit: mm
  note: 250 um head lift per drive cycle, from high-speed video tracking
- name: drive_frequency_hz
  min: null
  max: null
  unit: Hz
  note: linear drive reported; value not given in the abstract, only that the normal
    signal is the drive frequency plus harmonics
- name: stroke_rate_cycles_per_min
  min: 60
  max: 70
  unit: cycles/min
  note: manual/simulator stroke rates in the companion brushing studies
- name: bristle_free_length_mm
  min: 9.0
  max: 11.5
  unit: mm
  note: sets the bending compliance that fixes the lift amplitude
- name: bristle_diameter_mm
  min: 0.17
  max: 0.2
  unit: mm
  note: commercial filament; a TPU print must sit at 0.6-1.2 mm
references:
- doi: 10.5545/sv-jme.2020.6665
  arxiv: null
  title: Bristle Motion, Forces, and Related Vertical Translation for a Novel Electric
    Toothbrush Design
  year: 2020
  resolved: true
- doi: 10.3390/machines11080783
  arxiv: null
  title: Numerical and Machine-Aided Experimental Models for Simulating the 3D Compliance
    of a Toothbrush
  year: 2023
  resolved: true
tags:
- brush
- wipe
- clean
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: adjacent to pad_bristle (blk_bristle_layout_switches_translation_to
  already claims a layout that converts translation into spin); this card adds the
  orthogonal case - lateral drive producing normal-direction motion - plus the only
  force/displacement numbers in the seed (1-2.5 N, 250 um) and a validated simulation
  route. Relevance for the library: an oscillating TPU bristle pad on a wiping fingertip
  would self-maintain normal contact over a curved surface, and Cirelli 2023 shows
  normal/tangential interface force can be predicted from head kinematics, i.e. a
  printed pad could be sized to a target force without a load cell. Cirelli 2023 method
  as reported: discrete flexible multibody model of every bristle, penalty contact,
  validated on a Universal Robot against end-effector load cells over a flat transparent
  target, including bristle displacement through sudden direction reversals; no numeric
  force or geometry values were visible in the abstract. Goldschmidtboeing 2020 method:
  single-filament analytical model, force measurement, high-speed video and FFT of
  head motion. Confidence 0.5: the pump amplitude depends on tip friction and filament
  set, which coarser printed bristles will reproduce only qualitatively. No printing
  of any kind in either source.'
provenance:
  query: 3D printed toothbrush bristles
  seed: w004
  source: openalex
  worker: w004
  batch: 4
---

# Laterally driven bristle field pump

Organism: none (device part: bristle field of a linear-drive powered brush head in contact with a surface).

Structure. A dense field of identical flexible filaments standing normal to a rigid head, driven side-to-side while pressed into a surface, so every filament is a preloaded bent cantilever whose tip is temporarily stuck at the contact.

Function. Turns a purely horizontal drive into cleaning action that also lifts and re-lands the head, keeping the whole field in contact over a curved target instead of skimming it, and it does so at the 1-2.5 N loads an operator or a cobot applies.

Mechanism. During half of each stroke the bristles bend and their tips hold by friction while the head keeps moving, storing elastic energy; when the drive reverses, that stored bend plus the friction reversal is released along the filament axis, so the head is pulled into a vertical translation of up to 250 um. The single-filament flexural model reproduced the measured force traces and the fast-video head motion, and the vertical signal in the FFT sits at the drive frequency and its harmonics rather than at a separate pumping frequency. The same discrete-flexible-filament picture with penalty contact predicts both normal and tangential interface forces from head motion alone, validated against load cells on a robot end-effector.

Scale: organism 9 to 30.5 mm; proposed brick 30 to 60 mm.

References:
- Bristle Motion, Forces, and Related Vertical Translation for a Novel Electric Toothbrush Design (2020), doi:10.5545/sv-jme.2020.6665
- Numerical and Machine-Aided Experimental Models for Simulating the 3D Compliance of a Toothbrush (2023), doi:10.3390/machines11080783

Notes. OVERLAP: adjacent to pad_bristle (blk_bristle_layout_switches_translation_to already claims a layout that converts translation into spin); this card adds the orthogonal case - lateral drive producing normal-direction motion - plus the only force/displacement numbers in the seed (1-2.5 N, 250 um) and a validated simulation route. Relevance for the library: an oscillating TPU bristle pad on a wiping fingertip would self-maintain normal contact over a curved surface, and Cirelli 2023 shows normal/tangential interface force can be predicted from head kinematics, i.e. a printed pad could be sized to a target force without a load cell. Cirelli 2023 method as reported: discrete flexible multibody model of every bristle, penalty contact, validated on a Universal Robot against end-effector load cells over a flat transparent target, including bristle displacement through sudden direction reversals; no numeric force or geometry values were visible in the abstract. Goldschmidtboeing 2020 method: single-filament analytical model, force measurement, high-speed video and FFT of head motion. Confidence 0.5: the pump amplitude depends on tip friction and filament set, which coarser printed bristles will reproduce only qualitatively. No printing of any kind in either source.
