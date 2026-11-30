---
id: blk_passive_tonic_extensor_return_band
name: Passive tonic extensor return band
organism: Carausius morosus (Indian stick insect), middle leg extensor tibiae
structure: 'The resting, unstimulated extensor tibiae spanning the femur-tibia joint:
  parallel fibres of 1.41 +/- 0.23 mm acting on a 0.28 mm moment arm, with its passive
  elastic components carrying the load when the joint is flexed.'
function: Resists flexion of the knee and biases the joint back toward extension,
  so the insect holds a stance angle and recovers the pose after the tibia is pushed
  aside, without spending extra activation on it.
mechanism: 'Ramp stretch of the resting muscle raises its force from 2 to 5 mN across
  the maximum femur-tibia working range, a 2.5x rise over the animal''s whole joint
  travel. With only a 0.28 mm arm the resulting resisting torque is small and gently
  angle-dependent, a soft return rather than a brake. A printed antagonist band does
  the same job: preload fixes a rest curl, and the driven side must overcome a known,
  roughly linear bias instead of a free-floating joint.'
bio_scale_mm:
- 1.18
- 1.64
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: passive force gain across full travel
  min: 1.8
  max: 6
  unit: ratio
  note: bio 2 -> 5 mN = 2.5x over the maximum working range
- name: strip thickness
  min: 2
  max: 5
  unit: mm
  note: matches return_strip.yaml thickness_mm default 3.5
- name: pretension
  min: 0
  max: 30
  unit: N
  note: return_strip.yaml range; bio rest force is only millinewtons, so this is not
    a scaled bio value
- name: rest curl set by the band
  min: 0
  max: 45
  unit: deg
  note: return_strip.yaml rest_curl_deg range
- name: band working length
  min: 20
  max: 50
  unit: mm
  note: one joint pitch, dxl_joint envelope
references:
- doi: 10.1242/jeb.02729
  arxiv: null
  title: 'The extensor tibiae muscle of the stick insect: biomechanical properties
    of an insect walking leg muscle'
  year: 2007
  resolved: true
tags:
- grasp
- stiffen
- lock
confidence: 0.75
status: verified
restricted: false
notes: 'Direct source card for `return_strip`, whose registry biology is already ''extensor
  ligaments'' and whose sources list is empty; also a candidate companion for `dxl_joint`
  (a servo joint with a defined rest pose and low-power hold). bio_scale_mm is the
  reported extensor fibre length with its standard deviation (1.41 +/- 0.23 mm); the
  abstract reports no band length. Print scale 20-50 mm is one joint pitch so the
  brick is a drop-in antagonist for the existing template. Caveat for the curator:
  the paper measures passive force of a whole muscle, and the ratio 2.5x is over the
  joint''s full range at millinewton scale; a TPU band at newton pretension reproduces
  the shape of the curve, not the magnitude. No FDM or other print evidence in any
  hit.'
provenance:
  query: insect leg muscle joint torque
  seed: s176
  source: crossref
  worker: s176
  batch: 1
---

# Passive tonic extensor return band

Organism: Carausius morosus (Indian stick insect), middle leg extensor tibiae.

Structure. The resting, unstimulated extensor tibiae spanning the femur-tibia joint: parallel fibres of 1.41 +/- 0.23 mm acting on a 0.28 mm moment arm, with its passive elastic components carrying the load when the joint is flexed.

Function. Resists flexion of the knee and biases the joint back toward extension, so the insect holds a stance angle and recovers the pose after the tibia is pushed aside, without spending extra activation on it.

Mechanism. Ramp stretch of the resting muscle raises its force from 2 to 5 mN across the maximum femur-tibia working range, a 2.5x rise over the animal's whole joint travel. With only a 0.28 mm arm the resulting resisting torque is small and gently angle-dependent, a soft return rather than a brake. A printed antagonist band does the same job: preload fixes a rest curl, and the driven side must overcome a known, roughly linear bias instead of a free-floating joint.

Scale: organism 1.18 to 1.64 mm; proposed brick 20 to 50 mm.

References:
- The extensor tibiae muscle of the stick insect: biomechanical properties of an insect walking leg muscle (2007), doi:10.1242/jeb.02729

Notes. Direct source card for `return_strip`, whose registry biology is already 'extensor ligaments' and whose sources list is empty; also a candidate companion for `dxl_joint` (a servo joint with a defined rest pose and low-power hold). bio_scale_mm is the reported extensor fibre length with its standard deviation (1.41 +/- 0.23 mm); the abstract reports no band length. Print scale 20-50 mm is one joint pitch so the brick is a drop-in antagonist for the existing template. Caveat for the curator: the paper measures passive force of a whole muscle, and the ratio 2.5x is over the joint's full range at millinewton scale; a TPU band at newton pretension reproduces the shape of the curve, not the magnitude. No FDM or other print evidence in any hit.
