---
id: blk_iron_filament_printed_hair_bristle_array
name: Iron-filament printed hair bristle array
organism: None reported (the source prints hair structures as an object feature; no
  species or body part named, mammalian pelage is only my analogy)
structure: Slender printed hairs standing out of a surface, printed in iron-loaded
  and conductive composite filament on a fused-filament machine, then planted with
  their roots into cured soft craft resin.
function: Gives the printed object a brush-like tactile surface that registers being
  touched and can be drawn across the object by an external magnet array. The resin
  root lets a hair mat be attached to a curved or compliant body.
mechanism: Each hair is a cantilever whose resistance to bending scales steeply with
  its diameter, so one tuft can sweep into a gap and still fold flat on contact. Iron-loaded
  filament makes the same hair respond to magnets and conductive filament makes its
  deflection readable as touch, which a plain PLA hair cannot do. Potting the printed
  roots in soft resin turns the array into a replaceable skin rather than a rigid
  brush.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence:
- Hair/bristle structures printed on an FDM printer using conductive and magnetic
  iron filaments, with PLA as the conventional control filament, printability of each
  filament validated, Kamata 2023
other_print_evidence:
- Printed hairs planted into soft resin used for resin crafts (cast elastomeric backing
  around the printed roots), Kamata 2023
actuation:
- passive
- other
parameters:
- name: hair diameter
  min: null
  max: null
  unit: mm
  note: not in the abstract; governs cantilever stiffness, the main template knob
- name: hair length
  min: null
  max: null
  unit: mm
  note: not in the abstract; with diameter it sets reach into a corner versus buckling
    load
- name: hair spacing
  min: null
  max: null
  unit: per cm2
  note: not in the abstract
- name: root embedment depth in resin
  min: null
  max: null
  unit: mm
  note: not in the abstract; sets pull-out resistance of an individual bristle
- name: filament loading
  min: null
  max: null
  unit: null
  note: iron (magnetic) and conductive composite filaments; percentages not in the
    abstract
- name: backing
  min: null
  max: null
  unit: null
  note: soft craft resin potting layer, so a printed tuft can be grafted onto a compliant
    fingertip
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
- reach
- capture
confidence: 0.55
status: parked
restricted: false
notes: 'Overlaps pad_bristle (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft,
  blk_bristled_magnetic_fibre_probe_tip). New here: an FDM route to rooted bristles
  in iron-loaded filament, which makes the mat releasable and cleanable with a magnet
  array instead of a comb, plus the resin-potted root. Abstract only, no dimensions,
  so parameters are named rather than valued; confidence is low because free-standing
  FDM hairs usually need bridging, supports or a sacrificial tower and the abstract
  does not say how slender it got. No organism claimed by the source, so bio_scale_mm
  is my assumed tufted-patch scale for a demo object.'
provenance:
  query: 3D printed hook array fabric attachment
  seed: p009
  source: s2
  worker: p009
  batch: 3
---

# Iron-filament printed hair bristle array

Organism: None reported (the source prints hair structures as an object feature; no species or body part named, mammalian pelage is only my analogy).

Structure. Slender printed hairs standing out of a surface, printed in iron-loaded and conductive composite filament on a fused-filament machine, then planted with their roots into cured soft craft resin.

Function. Gives the printed object a brush-like tactile surface that registers being touched and can be drawn across the object by an external magnet array. The resin root lets a hair mat be attached to a curved or compliant body.

Mechanism. Each hair is a cantilever whose resistance to bending scales steeply with its diameter, so one tuft can sweep into a gap and still fold flat on contact. Iron-loaded filament makes the same hair respond to magnets and conductive filament makes its deflection readable as touch, which a plain PLA hair cannot do. Potting the printed roots in soft resin turns the array into a replaceable skin rather than a rigid brush.

Scale: organism 20 to 80 mm; proposed brick 30 to 80 mm.

FDM evidence:
- Hair/bristle structures printed on an FDM printer using conductive and magnetic iron filaments, with PLA as the conventional control filament, printability of each filament validated, Kamata 2023

Other print evidence (not FDM):
- Printed hairs planted into soft resin used for resin crafts (cast elastomeric backing around the printed roots), Kamata 2023

References:
- Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair (2023), doi:10.1145/3586182.3615823

Notes. Overlaps pad_bristle (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft, blk_bristled_magnetic_fibre_probe_tip). New here: an FDM route to rooted bristles in iron-loaded filament, which makes the mat releasable and cleanable with a magnet array instead of a comb, plus the resin-potted root. Abstract only, no dimensions, so parameters are named rather than valued; confidence is low because free-standing FDM hairs usually need bridging, supports or a sacrificial tower and the abstract does not say how slender it got. No organism claimed by the source, so bio_scale_mm is my assumed tufted-patch scale for a demo object.
