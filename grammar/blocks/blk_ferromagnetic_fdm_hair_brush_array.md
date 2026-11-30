---
id: blk_ferromagnetic_fdm_hair_brush_array
name: Ferromagnetic FDM hair brush array
organism: none (printed hair array on an interactive object / magnet-driven brush)
structure: Bundles of FDM-printed hair planted into a soft resin backing, printed
  from conductive and from magnetic iron-filled filament instead of the usual plain
  PLA, so the bristles are themselves electrically conductive and responsive to a
  magnet array.
function: 'An engineered ''fur'' layer: it changes how an object feels, switches when
  a hair is touched (a proximity/contact sensor over the whole hairy area), and can
  be swept or clumped by an external magnet array. No biological model is claimed
  by the source.'
mechanism: Continuous fine printed hairs act as compliant cantilevers planted only
  at their base in a soft substrate, so they bend and recover under light contact;
  because the filament is iron-filled and conductive, deflecting or bridging hairs
  changes the electrical path for sensing, and an applied magnetic field pulls the
  hairs so the array can be reconfigured or driven without a motor in the head.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence:
- Hair structures printed on an FDM printer with conductive and magnetic iron filaments,
  plus PLA as the conventional hair material, printability of each filament validated,
  Kamata et al. 2023
other_print_evidence:
- Printed hair arrays planted/embedded in the soft resin used for resin crafts (resin
  backing, not a printed hair), Kamata et al. 2023
actuation:
- other
- passive
parameters:
- name: hair_dia_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; expect extrusion-width scale, needs the PDF
    or a test print
- name: hair_length_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: hair_pitch_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed template sweep only, set by FDM feature width; no pitch in the source
- name: backing_softness
  min: null
  max: null
  unit: shore
  note: '''soft resin used for resin crafts'', grade not stated; a soft backing is
    what lets the hairs bend at the root'
- name: filament_function
  min: null
  max: null
  unit: categorical
  note: plain PLA vs conductive vs ferromagnetic iron filament - the paper's own comparison
    axis
references:
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: 'Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair'
  year: 2023
  resolved: true
tags:
- brush
- clean
- conform
- capture
confidence: 0.5
status: parked
restricted: false
notes: 'Overlap: pad_bristle (blk_tapered_rooted_hair_bristle_array, blk_drag_strung_single_root_bristle_field)
  - the new content is that the bristles are functional material (conductive, iron-filled)
  and can be driven by an external magnet array and read as a touch sensor, which
  no library bristle brick covers. Measured values: none reported in the abstract
  - no brushing force, no hair dimensions, no adhesion or peel figure, no cleaning
  fraction; the paper''s own validation is printability per filament plus demo applications
  (touch-detecting hairy devices, brushes attracted by magnet arrays, flexible attachment
  to skin). No full text was available for this hit, so all card content is abstract-level.
  print_scale_mm 20-45 mm chosen to match pad_bristle''s pad/strip footprint; bio_scale_mm
  is an assumed hair-array scale flagged as such. Doubt: iron-filled filament is heavy
  and abrasive at a free hair tip and the authors embed the roots in resin, which
  is not an all-FDM brick - a TPU-rooted variant would have to be proven separately,
  hence the modest confidence.'
provenance:
  query: 3D printed hair-like structures fused deposition
  seed: w017
  source: openalex
  worker: w017
  batch: 4
---

# Ferromagnetic FDM hair brush array

Organism: none (printed hair array on an interactive object / magnet-driven brush).

Structure. Bundles of FDM-printed hair planted into a soft resin backing, printed from conductive and from magnetic iron-filled filament instead of the usual plain PLA, so the bristles are themselves electrically conductive and responsive to a magnet array.

Function. An engineered 'fur' layer: it changes how an object feels, switches when a hair is touched (a proximity/contact sensor over the whole hairy area), and can be swept or clumped by an external magnet array. No biological model is claimed by the source.

Mechanism. Continuous fine printed hairs act as compliant cantilevers planted only at their base in a soft substrate, so they bend and recover under light contact; because the filament is iron-filled and conductive, deflecting or bridging hairs changes the electrical path for sensing, and an applied magnetic field pulls the hairs so the array can be reconfigured or driven without a motor in the head.

Scale: organism 1 to 20 mm; proposed brick 20 to 45 mm.

FDM evidence:
- Hair structures printed on an FDM printer with conductive and magnetic iron filaments, plus PLA as the conventional hair material, printability of each filament validated, Kamata et al. 2023

Other print evidence (not FDM):
- Printed hair arrays planted/embedded in the soft resin used for resin crafts (resin backing, not a printed hair), Kamata et al. 2023

References:
- Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair (2023), doi:10.1145/3586182.3615823

Notes. Overlap: pad_bristle (blk_tapered_rooted_hair_bristle_array, blk_drag_strung_single_root_bristle_field) - the new content is that the bristles are functional material (conductive, iron-filled) and can be driven by an external magnet array and read as a touch sensor, which no library bristle brick covers. Measured values: none reported in the abstract - no brushing force, no hair dimensions, no adhesion or peel figure, no cleaning fraction; the paper's own validation is printability per filament plus demo applications (touch-detecting hairy devices, brushes attracted by magnet arrays, flexible attachment to skin). No full text was available for this hit, so all card content is abstract-level. print_scale_mm 20-45 mm chosen to match pad_bristle's pad/strip footprint; bio_scale_mm is an assumed hair-array scale flagged as such. Doubt: iron-filled filament is heavy and abrasive at a free hair tip and the authors embed the roots in resin, which is not an all-FDM brick - a TPU-rooted variant would have to be proven separately, hence the modest confidence.
