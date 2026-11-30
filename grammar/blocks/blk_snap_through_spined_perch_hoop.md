---
id: blk_snap_through_spined_perch_hoop
name: Snap-through spined perch hoop
organism: Aves (perching birds as the source's analogy); the element itself is a commercially
  available slap band
structure: A flexible ring carrying outward-facing spines on its arms. Squeezing folds
  the ring and stores bending energy; releasing snaps it open and throws the spines
  into the substrate.
function: Lets a heavy survey drone settle on a vertical trunk and stay anchored without
  aggressive impact, then re-cock and release to fly again.
mechanism: Elastic energy stored by cocking the band is released in a fast snap-through
  opening, so the spines engage before the vehicle drops away. The hoop is self-aligning
  because it conforms to trunk curvature, and a slip detected on the IMU is recovered
  by re-cocking the same element. Reported 75 percent perch success over 20 flights
  on a real oak segment, with 100 percent recovery on two induced failures.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: hoop free diameter
  min: null
  max: null
  unit: mm
  note: commercial slap band, no dimension reported in the abstract
- name: spines per hoop
  min: null
  max: null
  unit: count
  note: not reported
- name: spine length
  min: null
  max: null
  unit: mm
  note: not reported
- name: snap-through energy
  min: null
  max: null
  unit: J
  note: not reported
- name: vehicle mass
  min: 1.2
  max: 1.2
  unit: kg
  note: modified commercial quadrotor; sets the load the hoop must hold
references:
- doi: null
  arxiv: '2601.00238'
  title: 'SLAP: Slapband-based Autonomous Perching Drone with Failure Recovery for
    Vertical Tree Trunks'
  year: 2026
  resolved: true
tags:
- capture
- adhere
- lock
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Does NOT meet the class requirement on its own: the abstract says nothing
  about printing, so fdm_evidence and other_print_evidence are empty and the curator
  may reject for ''printed TPU bristles, hooks and scrapers''. Kept because the energy-storing
  release is a mechanism the rest of this seed lacks. A PETG or TPU slap band is a
  thin-wall bistable ring and is printable - the library already carries printed snap-through
  precedents (blk_bistable_snap_through_dome_foot, blk_bistable_snap_through_wrist_orientation_latch)
  - so confidence scores the print, not the reported device. Overlap: blk_hooked_toes_for_dynamic_perch_capture
  (verified) covers the biological perching version; this adds snap-through preloading
  of hooks and the failure-recovery loop. Only the abstract was available (no text_file),
  so nearly all parameters are null. bio 20-80 mm is my estimate for a perching-foot
  span and 40-90 mm my proposal for a fingertip-mounted hook hoop. No embedded instructions.'
provenance:
  query: microspine gripper
  seed: p003
  source: arxiv
  worker: p003
  batch: 3
---

# Snap-through spined perch hoop

Organism: Aves (perching birds as the source's analogy); the element itself is a commercially available slap band.

Structure. A flexible ring carrying outward-facing spines on its arms. Squeezing folds the ring and stores bending energy; releasing snaps it open and throws the spines into the substrate.

Function. Lets a heavy survey drone settle on a vertical trunk and stay anchored without aggressive impact, then re-cock and release to fly again.

Mechanism. Elastic energy stored by cocking the band is released in a fast snap-through opening, so the spines engage before the vehicle drops away. The hoop is self-aligning because it conforms to trunk curvature, and a slip detected on the IMU is recovered by re-cocking the same element. Reported 75 percent perch success over 20 flights on a real oak segment, with 100 percent recovery on two induced failures.

Scale: organism 20 to 80 mm; proposed brick 40 to 90 mm.

References:
- SLAP: Slapband-based Autonomous Perching Drone with Failure Recovery for Vertical Tree Trunks (2026), arXiv:2601.00238

Notes. Does NOT meet the class requirement on its own: the abstract says nothing about printing, so fdm_evidence and other_print_evidence are empty and the curator may reject for 'printed TPU bristles, hooks and scrapers'. Kept because the energy-storing release is a mechanism the rest of this seed lacks. A PETG or TPU slap band is a thin-wall bistable ring and is printable - the library already carries printed snap-through precedents (blk_bistable_snap_through_dome_foot, blk_bistable_snap_through_wrist_orientation_latch) - so confidence scores the print, not the reported device. Overlap: blk_hooked_toes_for_dynamic_perch_capture (verified) covers the biological perching version; this adds snap-through preloading of hooks and the failure-recovery loop. Only the abstract was available (no text_file), so nearly all parameters are null. bio 20-80 mm is my estimate for a perching-foot span and 40-90 mm my proposal for a fingertip-mounted hook hoop. No embedded instructions.
