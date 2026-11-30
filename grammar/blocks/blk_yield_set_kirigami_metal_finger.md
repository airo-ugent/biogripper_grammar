---
id: blk_yield_set_kirigami_metal_finger
name: Yield-set kirigami metal finger
organism: 'none (engineering: plastically yielded aluminium kirigami constraint layer)'
structure: A thin metal sheet cut into a kirigami lattice of long parallel supports
  linked by a few short cross members, bonded into the outer bending face of a soft
  finger so it acts as a constant-curvature spine. Xiao et al. build three such fingers
  plus a motorised press and call the assembly CSSPD.
function: It lets a soft finger hold any bent shape and keep squeezing with no power
  input, and adds enough stiffness that the object stays put under high acceleration;
  the authors also perch the gripper on a tree branch for a long time with zero power.
  Returning to straight is an active step, never a passive one.
mechanism: Bending pushes the outer metal fibre past its yield point, so dislocation
  slip keeps most of the strain after the load is removed and freezes in a single
  constant-curvature arc whose holding load is set by how far the finger was driven.
  The hyperelastic wall plus a pre-stretched bottom layer absorb the small elastic
  spring-back that remains, and a tendon retraction pulls the finger flat and re-straightens
  the sheet. Unlike snap-through or ratchet locks, the stable curvatures form a continuum,
  so the finger can be set to any object size rather than to a finite list of states.
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 50.0
- 140.0
fdm_evidence: []
other_print_evidence:
- 'CSSPD gripper (Xiao 2026, arXiv 2607.15659): three continuously stable soft fingers
  with an embedded kirigami metal layer built and tested, 16 N passive holding force
  without energy input and stable under 400 m/s2 pulsed acceleration; sheet cutting
  and finger fabrication process not stated in the text available'
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: metal_thickness_t_m
  min: 0.1
  max: 0.5
  unit: mm
  note: 'the main knob: thicker sheet means a bigger plastic zone and needs more driving
    force (source states the trend, no value)'
- name: support_width_w_m
  min: 1
  max: 10
  unit: mm
  note: width of one long support; total layer width equals the sum of long-support
    widths (source definition)
- name: constant_layer_length_h
  min: 10
  max: 80
  unit: mm
  note: h, length of the constant layer in Fig. 2B; source's model says only layer
    length and width govern performance
- name: short_support_share
  min: 0
  max: 20
  unit: percent
  note: source uses mostly long supports with a few short ones for reliability; short
    supports cause uneven deformation
- name: set_bending_angle
  min: 0
  max: 180
  unit: deg
  note: theta, the curvature written in plastically; a continuum of stable values
- name: prestretch_wall_thickness
  min: 0.5
  max: 4
  unit: mm
  note: t_s1 and t_s2, the bottom rectangular pre-stretch layers named in Fig. 3
- name: segment_spacing_t_s3
  min: 0.5
  max: 5
  unit: mm
  note: gap between segments in the constant layer; named, not valued
- name: yield_offset_strain
  min: 0.2
  max: 0.2
  unit: percent
  note: source adopts the 0.2 percent offset convention as epsilon_yield; bilinear
    isotropic hardening assumed
references:
- doi: 10.48550/arxiv.2607.15659
  arxiv: '2607.15659'
  title: Continuously Stable Structure through Plastic Deformation
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- grasp
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the library has two zero-power hold bricks, `ratchet` (avian tendon
  lock) and `tip_bistable` (Venus flytrap snap-through), plus `jamming_string`, and
  both ratchet and flytrap give a finite/discrete set of states; a CONTINUOUS set
  of power-free curvatures is the gap this card fills. It is also a sibling of `flexure`
  in that it is a monolithic constraint layer, but flexure springs back elastically.
  DEVIATION FROM CRITERIA: the published driver is pneumatic (recorded truthfully
  per the brief); criterion 2 excludes it, so a tendon-only variant has to reach the
  sheet''s yield moment, which means dropping t_m or narrowing w_m, and that is untested.
  CONFIDENCE 0.55: the printed part is easy (TPU finger with a laser-cut or scissors-cut
  aluminium shim bonded in, printed pocket to locate it), but repeated yield cycling
  is where a printed skin or bonded interface will fail, and the source gives no fatigue
  life. bio_scale_mm is NOT an animal size (no organism): lower bound is the 25 mm
  scale bar in Fig. 1A, upper bound is my extrapolation to a full finger length.'
provenance:
  query: kirigami gripper grasp
  seed: s194
  source: s2
  worker: s194
  batch: 1
---

# Yield-set kirigami metal finger

Organism: none (engineering: plastically yielded aluminium kirigami constraint layer).

Structure. A thin metal sheet cut into a kirigami lattice of long parallel supports linked by a few short cross members, bonded into the outer bending face of a soft finger so it acts as a constant-curvature spine. Xiao et al. build three such fingers plus a motorised press and call the assembly CSSPD.

Function. It lets a soft finger hold any bent shape and keep squeezing with no power input, and adds enough stiffness that the object stays put under high acceleration; the authors also perch the gripper on a tree branch for a long time with zero power. Returning to straight is an active step, never a passive one.

Mechanism. Bending pushes the outer metal fibre past its yield point, so dislocation slip keeps most of the strain after the load is removed and freezes in a single constant-curvature arc whose holding load is set by how far the finger was driven. The hyperelastic wall plus a pre-stretched bottom layer absorb the small elastic spring-back that remains, and a tendon retraction pulls the finger flat and re-straightens the sheet. Unlike snap-through or ratchet locks, the stable curvatures form a continuum, so the finger can be set to any object size rather than to a finite list of states.

Scale: organism 25 to 60 mm; proposed brick 50 to 140 mm.

Other print evidence (not FDM):
- CSSPD gripper (Xiao 2026, arXiv 2607.15659): three continuously stable soft fingers with an embedded kirigami metal layer built and tested, 16 N passive holding force without energy input and stable under 400 m/s2 pulsed acceleration; sheet cutting and finger fabrication process not stated in the text available

References:
- Continuously Stable Structure through Plastic Deformation (2026), doi:10.48550/arxiv.2607.15659

Notes. OVERLAP: the library has two zero-power hold bricks, `ratchet` (avian tendon lock) and `tip_bistable` (Venus flytrap snap-through), plus `jamming_string`, and both ratchet and flytrap give a finite/discrete set of states; a CONTINUOUS set of power-free curvatures is the gap this card fills. It is also a sibling of `flexure` in that it is a monolithic constraint layer, but flexure springs back elastically. DEVIATION FROM CRITERIA: the published driver is pneumatic (recorded truthfully per the brief); criterion 2 excludes it, so a tendon-only variant has to reach the sheet's yield moment, which means dropping t_m or narrowing w_m, and that is untested. CONFIDENCE 0.55: the printed part is easy (TPU finger with a laser-cut or scissors-cut aluminium shim bonded in, printed pocket to locate it), but repeated yield cycling is where a printed skin or bonded interface will fail, and the source gives no fatigue life. bio_scale_mm is NOT an animal size (no organism): lower bound is the 25 mm scale bar in Fig. 1A, upper bound is my extrapolation to a full finger length.
