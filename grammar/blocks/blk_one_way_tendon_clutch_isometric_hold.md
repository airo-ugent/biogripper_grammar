---
id: blk_one_way_tendon_clutch_isometric_hold
name: One-way tendon clutch isometric hold
organism: Homo sapiens (finger flexor tendons; biomimetic transradial prosthesis)
structure: A clutching unit between the motors and the finger tendons, built from
  one-way bearings on the tendon take-up drums, together with added carpometacarpal
  joints in the ring and little metacarpals that let the palm arch.
function: After the fingers close on an object the clutch lets the motor shaft relax
  while the tendons stay tensioned, so the grip is held isometrically with no continuing
  current and the palm arch adapts to small and rounded objects.
mechanism: The bearing transmits torque in the winding-up direction only, so tendon
  shortening is kept while lengthening is blocked and the holding force lives in tendon
  tension and object compression instead of in the motor. Retensioning is needed only
  when the object slips or is repositioned.
bio_scale_mm:
- 21.0
- 92.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: clutch drum diameter
  min: 6
  max: 20
  unit: mm
  note: not in the source; proposed envelope for a printed pawl drum on a tendon spool
- name: pawl/ratchet pitch
  min: 1
  max: 4
  unit: mm
  note: proposed; sets hold resolution and the minimum printable tooth at 5-150 mm
    scale
- name: tendon wrap angle on drum
  min: 180
  max: 360
  unit: deg
  note: proposed; supports the clutch with friction so the bearing sees less load
- name: motors for the whole hand
  min: 6
  max: 6
  unit: count
  note: 'source: six motors, nineteen DoF'
- name: grasp patterns held
  min: 12
  max: 12
  unit: count
  note: 'source: twelve patterns from power to precision grasps'
references:
- doi: 10.1109/mercon52712.2021.9525767
  arxiv: null
  title: 'iGrasp Hand: A Biomimetic Transradial Robotic Hand Prosthesis with a Clutching
    Mechanism'
  year: 2021
  resolved: true
- doi: 10.1109/tro.2025.3645962
  arxiv: null
  title: A Multifingered Robotic Hand with Fiber-Optic Force and Tactile Sensing for
    Remote Manipulation
  year: 2026
  resolved: true
tags:
- lock
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract-only source; no full text was available for this seed, so the structure
  and mechanism wording is compressed and only the counts in parameters come from
  the source (six motors, 19 DoF, 12 grasp patterns, over 70 percent of ADL tasks,
  and a claimed reduction in energy during the isometric hold with no number given).
  No print evidence: the abstract says a prototype was fabricated and tested but names
  no process, so both evidence lists are empty and printability is argued from geometry
  - a printed pawl-and-ratchet one-way in PETG on a 15-60 mm drum, verified by hand-back-driving
  it. bio_scale_mm is the human digit it mimics (same anchor as the routing card),
  not a source-reported measurement. Overlaps blk_bird_tendon_lock (brick `ratchet`)
  as the zero-power hold; this is the engineered equivalent, so a `merge` there is
  probably the curator''s call. Yi 2026 is abstract-only and cited as the state-sensing
  companion: it reads tendon tension with a fiber Bragg grating written into the tendon
  itself, with spring extension on the dorsal side.'
provenance:
  query: tendon locking mechanism robotic hand passive hold
  seed: s019
  source: s2
  worker: s019
  batch: 1
---

# One-way tendon clutch isometric hold

Organism: Homo sapiens (finger flexor tendons; biomimetic transradial prosthesis).

Structure. A clutching unit between the motors and the finger tendons, built from one-way bearings on the tendon take-up drums, together with added carpometacarpal joints in the ring and little metacarpals that let the palm arch.

Function. After the fingers close on an object the clutch lets the motor shaft relax while the tendons stay tensioned, so the grip is held isometrically with no continuing current and the palm arch adapts to small and rounded objects.

Mechanism. The bearing transmits torque in the winding-up direction only, so tendon shortening is kept while lengthening is blocked and the holding force lives in tendon tension and object compression instead of in the motor. Retensioning is needed only when the object slips or is repositioned.

Scale: organism 21 to 92 mm; proposed brick 15 to 60 mm.

References:
- iGrasp Hand: A Biomimetic Transradial Robotic Hand Prosthesis with a Clutching Mechanism (2021), doi:10.1109/mercon52712.2021.9525767
- A Multifingered Robotic Hand with Fiber-Optic Force and Tactile Sensing for Remote Manipulation (2026), doi:10.1109/tro.2025.3645962

Notes. Abstract-only source; no full text was available for this seed, so the structure and mechanism wording is compressed and only the counts in parameters come from the source (six motors, 19 DoF, 12 grasp patterns, over 70 percent of ADL tasks, and a claimed reduction in energy during the isometric hold with no number given). No print evidence: the abstract says a prototype was fabricated and tested but names no process, so both evidence lists are empty and printability is argued from geometry - a printed pawl-and-ratchet one-way in PETG on a 15-60 mm drum, verified by hand-back-driving it. bio_scale_mm is the human digit it mimics (same anchor as the routing card), not a source-reported measurement. Overlaps blk_bird_tendon_lock (brick `ratchet`) as the zero-power hold; this is the engineered equivalent, so a `merge` there is probably the curator's call. Yi 2026 is abstract-only and cited as the state-sensing companion: it reads tendon tension with a fiber Bragg grating written into the tendon itself, with spring extension on the dorsal side.
