---
id: blk_cat_tongue_apical_grooved_edge
name: Cat tongue apical grooved edge
organism: Felis catus (domestic cat), lingual apex and middle groove
structure: A small, rounded, flattened tongue apex split by a central depression -
  the middle groove - into two equal halves, with giant fungiform domes at the central
  edge of the apex right where the groove begins, giving a sesame-like cluster. The
  ventral face of the apex is smooth and papilla-free.
function: The apex is the leading edge of the tongue as it is pushed into food and
  into gaps. The source reports the groove only as a midline depression and suggests
  the giant anterior domes compensate for the papilla-free ventral surface of the
  apex.
mechanism: A midline slot turns a continuous soft edge into two independent lobes
  that can spread over or close around a ridge, so a flat lip can match both convex
  and concave curvature without a hinge, and the slot drains liquid and loosened debris
  out of the contact zone instead of letting it ride ahead of the face. Printed as
  a 1-2 mm slot down the middle of a soft TPU wiping lip with a few coarse domes at
  its front.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: groove_width_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: the printed slot that replaces the biological midline depression
- name: groove_depth_fraction
  min: 0.3
  max: 0.7
  unit: fraction of lip thickness
  note: the source's dog comparison says the groove is shallow rostrally and deep
    caudally, so depth grading along the groove is a real variable worth spanning
- name: lip_thickness_mm
  min: 2
  max: 6
  unit: mm
  note: proposed
- name: lobe_tip_radius_mm
  min: 1
  max: 4
  unit: mm
  note: rounded half-apex that the slot leaves on each side
- name: leading_dome_d_mm
  min: 1.5
  max: 4
  unit: mm
  note: coarse stand-in for the giant fungiform cluster
- name: leading_dome_count
  min: 2
  max: 6
  unit: domes
  note: the source describes a cluster at the start of the groove but gives no count
- name: material
  min: null
  max: null
  unit: null
  note: tpu95a|petg|pla; no source printed it
references:
- doi: 10.30526/37.1.3274
  arxiv: null
  title: Morphological Features of Tongue in Domestic Cat Felis Catus
  year: 2024
  resolved: true
tags:
- conform
- wipe
- clean
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: pad_tread (grooved faces for true contact and drainage) and pad_plain/pad_core
  for the pad body; distinct from them because the feature is a through-slot in the
  leading edge, not a surface texture. The middle groove, its bisecting of the apex,
  and the giant fungiform cluster at its start are source-reported; the lobe-spreading,
  curvature-matching and drainage mechanism is my inference, and no millimetre value
  in this card comes from the source. No FDM evidence and no wiping measurement, so
  it is a template candidate for curved-surface wiping. print_scale_mm [12,30] is
  a fingertip wiping lip that still leaves room for a 2-6 mm thick slanted edge.'
provenance:
  query: cat tongue papillae printed
  seed: w015
  source: s2
  worker: w015
  batch: 4
---

# Cat tongue apical grooved edge

Organism: Felis catus (domestic cat), lingual apex and middle groove.

Structure. A small, rounded, flattened tongue apex split by a central depression - the middle groove - into two equal halves, with giant fungiform domes at the central edge of the apex right where the groove begins, giving a sesame-like cluster. The ventral face of the apex is smooth and papilla-free.

Function. The apex is the leading edge of the tongue as it is pushed into food and into gaps. The source reports the groove only as a midline depression and suggests the giant anterior domes compensate for the papilla-free ventral surface of the apex.

Mechanism. A midline slot turns a continuous soft edge into two independent lobes that can spread over or close around a ridge, so a flat lip can match both convex and concave curvature without a hinge, and the slot drains liquid and loosened debris out of the contact zone instead of letting it ride ahead of the face. Printed as a 1-2 mm slot down the middle of a soft TPU wiping lip with a few coarse domes at its front.

Scale: organism 10 to 25 mm; proposed brick 12 to 30 mm.

References:
- Morphological Features of Tongue in Domestic Cat Felis Catus (2024), doi:10.30526/37.1.3274

Notes. Overlap: pad_tread (grooved faces for true contact and drainage) and pad_plain/pad_core for the pad body; distinct from them because the feature is a through-slot in the leading edge, not a surface texture. The middle groove, its bisecting of the apex, and the giant fungiform cluster at its start are source-reported; the lobe-spreading, curvature-matching and drainage mechanism is my inference, and no millimetre value in this card comes from the source. No FDM evidence and no wiping measurement, so it is a template candidate for curved-surface wiping. print_scale_mm [12,30] is a fingertip wiping lip that still leaves room for a 2-6 mm thick slanted edge.
