---
id: blk_inclined_asperity_field_directional
name: Inclined asperity field directional friction
organism: 'none (micro-asperity contact between rough surfaces, device part: fingertip
  tread insert); the biological model behind it is the ridge asperity field on reptile
  scales (Serpentes, scale surface)'
structure: A dense field of short asymmetric protrusions standing out of a compliant
  backing, each with a shallow up-going face and a steep or near-vertical return face,
  pitched so a counterpart (cloth weave, foam cell wall, a rough tile) touches several
  of them at once.
function: 'One-way grip with no adhesive, vacuum or chemistry: little resistance dragged
  with the inclines, much dragged against them. On a gripper it is the tread that
  pulls a cloth forward under shear and releases it on the return stroke.'
mechanism: Loading a tooth against its steep face drives it into the asperities of
  the counterpart, so shear is carried by bending many stiff little teeth and the
  effective normal load rises; loading with the incline lets the teeth deflect over
  the surface and slide. The anisotropy therefore scales with tooth inclination, with
  the stiffness contrast between tooth and backing, and with how well the tooth pitch
  matches the counterpart's own texture spacing. That is the same stick-slip asymmetry
  measured on single asperities at atomic scale and the same micro-anisotropy invoked
  in rough-contact models, only lifted three or four orders of magnitude in size.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tooth_inclination
  min: 15
  max: 70
  unit: deg
  note: shallow face angle to the pad plane; the primary anisotropy dial
- name: tooth_pitch
  min: 0.5
  max: 4
  unit: mm
  note: centre-to-centre spacing; match it to microfibre cloth spacing, floor set
    by a 0.4 mm nozzle
- name: tooth_height
  min: 0.5
  max: 4
  unit: mm
  note: cantilever length of one tooth
- name: return_face_angle
  min: 70
  max: 110
  unit: deg
  note: steep catch face; over 90 deg gives an undercuts that FDM cannot print without
    supports
- name: backing_thickness
  min: 1
  max: 5
  unit: mm
  note: TPU layer that carries the tooth roots
- name: tooth_areal_density
  min: 4
  max: 40
  unit: teeth per cm2
  note: follows from pitch; keep the contact patch sharing load over several teeth
- name: target_friction_anisotropy_ratio
  min: 1.5
  max: 6
  unit: ratio
  note: performance target, not geometry
references:
- doi: 10.2139/ssrn.4332077
  arxiv: null
  title: 'Friction between Rough Spheres: The Role of Anisotropy at the Micro Scale'
  year: 2023
  resolved: true
- doi: 10.1143/jjap.39.6029
  arxiv: null
  title: Effect of an Atomic Scale Protrusion on a Tip Surface on Molecular Stick-Slip
    Motion and Friction Anisotropy in Friction Force Microscopy
  year: 2000
  resolved: true
- doi: 10.1299/jsmelem.2015.8._2307-1_
  arxiv: null
  title: 2307 Molecular Dynamics Simulation of Relationship between Friction Anisotropy
    and Atomic-scale Stick-slip Phenomenon
  year: 2015
  resolved: true
- doi: 10.1016/s0021-9290(99)00013-5
  arxiv: null
  title: Nanoscale design of snake skin for reptation locomotions via friction anisotropy
  year: 1999
  resolved: true
tags:
- wipe
- adhere
- lock
- grasp
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Weakest card of the seed and mostly a mechanism-boundary note rather than
  new biology. OVERLAP: ''Gecko directional micro-wedge traction tread'', ''Directional
  microprotrusion particle pump'', ''Setal array tuned to asperity spacing'' and the
  promoted blk_hinged_microspine_array_in_soft_pad (brick pad_microspine) already
  cover an inclined-tooth tread on a soft pad; merge into pad_microspine. It is included
  because the seed''s remaining hits (rough-sphere micro-anisotropy, atomic stick-slip)
  are otherwise unplaced, and because they carry the one design rule worth keeping:
  the tooth pitch should be tuned to the medium''s own texture spacing, not made as
  dense as the printer allows. DOUBTS: the evidence is at 1e-9 to 1e-6 m while the
  print is at 1e-3 m, and the counterpart is a cloth weave rather than a crystal;
  an undercut return face above 90 deg is not printable without supports in TPU; no
  FDM print evidence exists in the retrieved records, so under the batch-3 rule this
  card would be parked if it were scored in class (b). All parameter values are proposals,
  none source-derived.'
provenance:
  query: snake scale friction anisotropy
  seed: b025
  source: crossref
  worker: b025
  batch: 3
---

# Inclined asperity field directional friction

Organism: none (micro-asperity contact between rough surfaces, device part: fingertip tread insert); the biological model behind it is the ridge asperity field on reptile scales (Serpentes, scale surface).

Structure. A dense field of short asymmetric protrusions standing out of a compliant backing, each with a shallow up-going face and a steep or near-vertical return face, pitched so a counterpart (cloth weave, foam cell wall, a rough tile) touches several of them at once.

Function. One-way grip with no adhesive, vacuum or chemistry: little resistance dragged with the inclines, much dragged against them. On a gripper it is the tread that pulls a cloth forward under shear and releases it on the return stroke.

Mechanism. Loading a tooth against its steep face drives it into the asperities of the counterpart, so shear is carried by bending many stiff little teeth and the effective normal load rises; loading with the incline lets the teeth deflect over the surface and slide. The anisotropy therefore scales with tooth inclination, with the stiffness contrast between tooth and backing, and with how well the tooth pitch matches the counterpart's own texture spacing. That is the same stick-slip asymmetry measured on single asperities at atomic scale and the same micro-anisotropy invoked in rough-contact models, only lifted three or four orders of magnitude in size.

Scale: organism 1 to 20 mm; proposed brick 15 to 60 mm.

References:
- Friction between Rough Spheres: The Role of Anisotropy at the Micro Scale (2023), doi:10.2139/ssrn.4332077
- Effect of an Atomic Scale Protrusion on a Tip Surface on Molecular Stick-Slip Motion and Friction Anisotropy in Friction Force Microscopy (2000), doi:10.1143/jjap.39.6029
- 2307 Molecular Dynamics Simulation of Relationship between Friction Anisotropy and Atomic-scale Stick-slip Phenomenon (2015), doi:10.1299/jsmelem.2015.8._2307-1_
- Nanoscale design of snake skin for reptation locomotions via friction anisotropy (1999), doi:10.1016/s0021-9290(99)00013-5

Notes. Weakest card of the seed and mostly a mechanism-boundary note rather than new biology. OVERLAP: 'Gecko directional micro-wedge traction tread', 'Directional microprotrusion particle pump', 'Setal array tuned to asperity spacing' and the promoted blk_hinged_microspine_array_in_soft_pad (brick pad_microspine) already cover an inclined-tooth tread on a soft pad; merge into pad_microspine. It is included because the seed's remaining hits (rough-sphere micro-anisotropy, atomic stick-slip) are otherwise unplaced, and because they carry the one design rule worth keeping: the tooth pitch should be tuned to the medium's own texture spacing, not made as dense as the printer allows. DOUBTS: the evidence is at 1e-9 to 1e-6 m while the print is at 1e-3 m, and the counterpart is a cloth weave rather than a crystal; an undercut return face above 90 deg is not printable without supports in TPU; no FDM print evidence exists in the retrieved records, so under the batch-3 rule this card would be parked if it were scored in class (b). All parameter values are proposals, none source-derived.
