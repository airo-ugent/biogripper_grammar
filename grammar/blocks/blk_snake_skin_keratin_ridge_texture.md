---
id: blk_snake_skin_keratin_ridge_texture
name: Snake skin keratin ridge texture anisotropy
organism: Serpentes (snakes), outer epidermal surface of the ventral and costal scales
  (beta-keratin ridge field, dipleustodont-type sculpturing)
structure: 'The outside of a scale is not smooth: it is sculpted into fine parallel
  keratin ridges and grooves that run obliquely across the scale and step down towards
  the free rear edge. The ridges are micrometres apart and micrometres tall, and they
  sit on a plate that is millimetres across.'
function: It puts directional friction at the contact-asperity level, where an opposing
  surface climbs a shallow ridge face one way and catches a steep one the other. It
  also governs how the skin conforms to abrasive and wet ground, which is the 'nanoscale
  design' the 1999 title refers to.
mechanism: 'An oblique ridge array is a saw-tooth at asperity scale, so the interface
  alternates between a sticking state, where asperities interlock and load builds,
  and a slipping state, and the two directions have different stick-slip thresholds.
  Friction force microscopy and simulation of a single protrusion on a tip show that
  this asperity-level stick-slip, not lattice matching, is what makes such an image
  direction-dependent. For a printed brick the same asymmetry comes free from the
  process: raster and layer lines are a ridge array whose direction, pitch and depth
  are chosen at slice time, so a plain flat TPU face can be made directionally frictional
  with no added geometry at all.'
bio_scale_mm:
- 2.0
- 25.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: raster_angle_to_stroke
  min: 0
  max: 90
  unit: deg
  note: print orientation of the raster relative to the wipe stroke; the main dial
    and it costs no extra geometry
- name: ridge_pitch
  min: 0.2
  max: 0.8
  unit: mm
  note: FDM-resolvable ridge/line pitch; the biological ridges are roughly 1-20 um,
    i.e. orders of magnitude below a 0.4 mm nozzle
- name: ridge_height
  min: 0.05
  max: 0.35
  unit: mm
  note: layer-line or bead-flank height
- name: ramp_face_angle
  min: 10
  max: 80
  unit: deg
  note: if a true saw-tooth surface is modelled rather than relying on the raster,
    the shallow face angle
- name: return_face_angle
  min: 70
  max: 110
  unit: deg
  note: the steep catch face opposite the ramp
- name: insert_footprint
  min: 20
  max: 80
  unit: mm
  note: fingertip insert over a compliant backing
references:
- doi: 10.1016/s0021-9290(99)00013-5
  arxiv: null
  title: Nanoscale design of snake skin for reptation locomotions via friction anisotropy
  year: 1999
  resolved: true
- doi: 10.1007/s11249-012-9923-x
  arxiv: null
  title: Anisotropy Effects in Atomic-Scale Friction
  year: 2012
  resolved: true
- doi: 10.1143/jjap.39.6029
  arxiv: null
  title: Effect of an Atomic Scale Protrusion on a Tip Surface on Molecular Stick-Slip
    Motion and Friction Anisotropy in Friction Force Microscopy
  year: 2000
  resolved: true
- doi: 10.1080/23746149.2026.2642924
  arxiv: null
  title: Anisotropy in atomic-scale sliding friction
  year: 2026
  resolved: true
tags:
- wipe
- adhere
- conform
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: ''Print layer-ridge friction and sealing control'' (blk_print_layer_ridge_friction_and_sealing)
  and ''Raster-anisotropic monolithic printed flexure hinge'' already own the process-ridge
  half of this idea, and pad_scales owns the macro scale half, so merge rather than
  a new brick. The useful addition is the pairing: the reptile biology justifies raster
  orientation as a friction-anisotropy dial that needs no extra geometry, and the
  atomic/molecular friction literature (Ohzono 2000, whose abstract I did receive;
  Gnecco 2012 and Nicolini 2026, titles only) is cited for the physics that an asperity-level
  stick-slip asymmetry, not matching, gives directionality. EVIDENCE CAVEAT: the biological
  ridge spacing is unresolvable by FDM, so this card scales up the principle and the
  machine''s own ridges, not the anatomy; confidence is about reproducing directional
  friction, not the ridge field. No FDM print evidence in the retrieved records; no
  parameter is source-derived.'
provenance:
  query: snake scale friction anisotropy
  seed: b025
  source: crossref
  worker: b025
  batch: 3
---

# Snake skin keratin ridge texture anisotropy

Organism: Serpentes (snakes), outer epidermal surface of the ventral and costal scales (beta-keratin ridge field, dipleustodont-type sculpturing).

Structure. The outside of a scale is not smooth: it is sculpted into fine parallel keratin ridges and grooves that run obliquely across the scale and step down towards the free rear edge. The ridges are micrometres apart and micrometres tall, and they sit on a plate that is millimetres across.

Function. It puts directional friction at the contact-asperity level, where an opposing surface climbs a shallow ridge face one way and catches a steep one the other. It also governs how the skin conforms to abrasive and wet ground, which is the 'nanoscale design' the 1999 title refers to.

Mechanism. An oblique ridge array is a saw-tooth at asperity scale, so the interface alternates between a sticking state, where asperities interlock and load builds, and a slipping state, and the two directions have different stick-slip thresholds. Friction force microscopy and simulation of a single protrusion on a tip show that this asperity-level stick-slip, not lattice matching, is what makes such an image direction-dependent. For a printed brick the same asymmetry comes free from the process: raster and layer lines are a ridge array whose direction, pitch and depth are chosen at slice time, so a plain flat TPU face can be made directionally frictional with no added geometry at all.

Scale: organism 2 to 25 mm; proposed brick 20 to 80 mm.

References:
- Nanoscale design of snake skin for reptation locomotions via friction anisotropy (1999), doi:10.1016/s0021-9290(99)00013-5
- Anisotropy Effects in Atomic-Scale Friction (2012), doi:10.1007/s11249-012-9923-x
- Effect of an Atomic Scale Protrusion on a Tip Surface on Molecular Stick-Slip Motion and Friction Anisotropy in Friction Force Microscopy (2000), doi:10.1143/jjap.39.6029
- Anisotropy in atomic-scale sliding friction (2026), doi:10.1080/23746149.2026.2642924

Notes. OVERLAP: 'Print layer-ridge friction and sealing control' (blk_print_layer_ridge_friction_and_sealing) and 'Raster-anisotropic monolithic printed flexure hinge' already own the process-ridge half of this idea, and pad_scales owns the macro scale half, so merge rather than a new brick. The useful addition is the pairing: the reptile biology justifies raster orientation as a friction-anisotropy dial that needs no extra geometry, and the atomic/molecular friction literature (Ohzono 2000, whose abstract I did receive; Gnecco 2012 and Nicolini 2026, titles only) is cited for the physics that an asperity-level stick-slip asymmetry, not matching, gives directionality. EVIDENCE CAVEAT: the biological ridge spacing is unresolvable by FDM, so this card scales up the principle and the machine's own ridges, not the anatomy; confidence is about reproducing directional friction, not the ridge field. No FDM print evidence in the retrieved records; no parameter is source-derived.
