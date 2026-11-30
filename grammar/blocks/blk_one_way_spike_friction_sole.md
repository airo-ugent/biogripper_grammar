---
id: blk_one_way_spike_friction_sole
name: One-way spike friction sole
organism: 'none (device part: asymmetric-friction spike pads replacing the clamping
  feet of a piezoelectric inchworm crawler)'
structure: Rows of angled hard spikes on the underside of the foot pads, pointing
  along the travel axis, so the sole is smooth one way and toothed the other.
function: Gives one small actuator a low-drag forward stroke and a high-friction anchoring
  stroke, removing the separate clamping components that an inchworm robot normally
  needs.
mechanism: 'Geometric asymmetry makes friction direction-dependent: with the motion
  the spikes bend flat and slide, against the motion they stand up and dig in, so
  the two stroke directions have very different friction coefficients. Zeng 2021 reports
  the clamping parts of an inchworm design being replaced outright by these spikes,
  and claims higher speed at higher resolution than an SMA-actuated inchworm equivalent,
  with all parts made by additive manufacturing.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Whole robot, including the spiked foot parts, built by 3D printing / additive manufacturing;
  the abstract names no specific process or material (Zeng 2021)
actuation:
- other
- passive
parameters:
- name: spike_rake
  min: 20
  max: 60
  unit: deg
  note: proposed; no spike angle given in the text I read
- name: spike_pitch
  min: 1
  max: 4
  unit: mm
  note: proposed
- name: spike_height
  min: 1
  max: 4
  unit: mm
  note: proposed
- name: spike_base_width
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; at least one bead wide to survive anchoring loads
- name: sole_length
  min: 15
  max: 40
  unit: mm
  note: proposed for a gripper finger sole, not from the source
references:
- doi: 10.3390/mi12121577
  arxiv: null
  title: Theoretical and Experimental Investigations into a Crawling Robot Propelled
    by Piezoelectric Material
  year: 2021
  resolved: true
tags:
- grasp
- lock
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Only the abstract was available for this hit (no text_file), so no spike dimensions,
  no friction coefficient and no measured traction force appear in what I read; the
  size range is inferred from the abstract''s statement that the target is millimetre-
  to centimetre-scale robots, with no numeric foot or spike size given. The print
  is deliberately NOT put in fdm_evidence: the abstract says 3D printing and additive
  manufacturing without naming fused filament or a filament, and a resin printer is
  at least as likely for a millimetre robot. Actuation is other because the source
  drives the crawler with a piezoelectric ceramic, which is not in the allowed list;
  SMA appears only as the slower comparison machine. This is the anisotropy an FDM
  print can actually deliver, because it needs friction asymmetry rather than nanometre
  contact, and it works at millimetre pitch in TPU 95A, PETG or PLA. OVERLAP: directly
  restates pad_scales (snake ventral scales, anisotropic friction) and pad_tread (blk_print_ridge_directional_friction_tread,
  blk_layer_ridge_directional_friction_face), and shares hinged engagement with pad_microspine
  (blk_hinged_microspine_array_in_soft_pad). Its new contribution is the claim that
  directional friction can replace an active clamp, which is the argument for driving
  a cleaning finger with one oscillating joint or piezo stack instead of a two-part
  gripper.'
provenance:
  query: anisotropic microwedge low-cost fabrication
  seed: g012
  source: openalex
  worker: g012
  batch: 4
---

# One-way spike friction sole

Organism: none (device part: asymmetric-friction spike pads replacing the clamping feet of a piezoelectric inchworm crawler).

Structure. Rows of angled hard spikes on the underside of the foot pads, pointing along the travel axis, so the sole is smooth one way and toothed the other.

Function. Gives one small actuator a low-drag forward stroke and a high-friction anchoring stroke, removing the separate clamping components that an inchworm robot normally needs.

Mechanism. Geometric asymmetry makes friction direction-dependent: with the motion the spikes bend flat and slide, against the motion they stand up and dig in, so the two stroke directions have very different friction coefficients. Zeng 2021 reports the clamping parts of an inchworm design being replaced outright by these spikes, and claims higher speed at higher resolution than an SMA-actuated inchworm equivalent, with all parts made by additive manufacturing.

Scale: organism 5 to 20 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Whole robot, including the spiked foot parts, built by 3D printing / additive manufacturing; the abstract names no specific process or material (Zeng 2021)

References:
- Theoretical and Experimental Investigations into a Crawling Robot Propelled by Piezoelectric Material (2021), doi:10.3390/mi12121577

Notes. Only the abstract was available for this hit (no text_file), so no spike dimensions, no friction coefficient and no measured traction force appear in what I read; the size range is inferred from the abstract's statement that the target is millimetre- to centimetre-scale robots, with no numeric foot or spike size given. The print is deliberately NOT put in fdm_evidence: the abstract says 3D printing and additive manufacturing without naming fused filament or a filament, and a resin printer is at least as likely for a millimetre robot. Actuation is other because the source drives the crawler with a piezoelectric ceramic, which is not in the allowed list; SMA appears only as the slower comparison machine. This is the anisotropy an FDM print can actually deliver, because it needs friction asymmetry rather than nanometre contact, and it works at millimetre pitch in TPU 95A, PETG or PLA. OVERLAP: directly restates pad_scales (snake ventral scales, anisotropic friction) and pad_tread (blk_print_ridge_directional_friction_tread, blk_layer_ridge_directional_friction_face), and shares hinged engagement with pad_microspine (blk_hinged_microspine_array_in_soft_pad). Its new contribution is the claim that directional friction can replace an active clamp, which is the argument for driving a cleaning finger with one oscillating joint or piezo stack instead of a two-part gripper.
