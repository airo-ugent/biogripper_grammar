---
id: blk_dual_clamp_snap_ribbon_selective_ejector
name: Dual-clamp snap ribbon selective ejector
organism: none (creased snapping ribbon between two independently rotated clamps)
structure: The same single-creased ribbon, but held between two motorised clamps that
  can be rotated separately, with small targets resting on its two halves. Each half
  is an independent elastica joined by the crease, which the source reports as surviving
  several consecutive actuations.
function: 'Not biological: with only two actuators, one ribbon picks which of three
  objects it throws off. Rotating the left clamp alone snaps only the left half and
  propels the right-most object, leaving the others in place; reversing the sequence
  clears the left-most object; driving both clamps together throws the central one.
  For a cleaning gripper this is a selectable debris-ejection stroke built into the
  finger itself.'
mechanism: Snap-through localises in the half whose end is being turned, so the two
  halves trigger independently and the boundary conditions alone choose the snap site.
  Because a creased half releases more energy than an unfolded strip, the jump is
  impulsive enough to launch the resting object rather than merely tilt it. Selectivity
  is kinematic, not force-controlled, so the same part stores, latches and ejects.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
- passive
parameters:
- name: independently_rotated_anchors
  min: 2
  max: 2
  unit: count
  note: two stepper-driven clamps; the source holds one at a fixed angle while rotating
    the other, then drives both simultaneously
- name: selectable_ejection_sites
  min: 3
  max: 3
  unit: count
  note: left, centre and right resting objects in the source demonstration, each cleared
    by a different clamp sequence
- name: clamp_sequence_mode
  min: null
  max: null
  unit: mode
  note: left-only / right-only / both; which half snaps is set by which end rotates,
    not by which end is stiffer
- name: crease_angle_deg
  min: 30
  max: 150
  unit: deg
  note: proposed sweep carried over from the same apparatus; source values lost in
    extraction
- name: end_gap_to_span_ratio
  min: 0.4
  max: 0.9
  unit: dimensionless
  note: must sit below the crease-dependent threshold or neither half snaps and nothing
    is ejected
- name: strip_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: 'source: 80-250 um PET film; printed equivalent wall range proposed here'
- name: span_length_mm
  min: 40
  max: 120
  unit: mm
  note: proposed brick size, not a source value
references:
- doi: null
  arxiv: '2410.02402'
  title: Augmented snap-through instability of folded strips
  year: 2024
  resolved: true
tags:
- clean
- capture
- lock
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Derived from the demonstration experiment in Fig. 4 and Movie S2 of the same
  paper; this is the paper''s only application result, so it is carded separately
  from the crease mechanism because the transferable idea is the actuation scheme
  (which end turns), not the strip geometry. OVERLAP: no library brick does selective
  ejection - tip_bistable''s snap entries are closing/pinching actions (flytrap, snap-pinch
  cloth cusp), and pad_bristle has no release mechanism, so this could bolt onto a
  bristle tip as its self-clean stroke. MEASURED VALUES: none for this behaviour -
  the source reports no impact force, ejection distance or snap time for the balls,
  and its inline numerals are lost in the extracted text. FDM EVIDENCE: none, printed
  by nobody in either source, so both evidence lists stay empty. DOUBT: selectivity
  depends on the crease staying intact and on friction holding the resting objects
  during the quasistatic loading phase; at 0.8-2 mm printed walls the object-release
  threshold and the snap energy must be tuned together, which the source does not
  quantify.'
provenance:
  query: bistable strip snapping
  seed: s001
  source: arxiv
  worker: s001
  batch: 4
---

# Dual-clamp snap ribbon selective ejector

Organism: none (creased snapping ribbon between two independently rotated clamps).

Structure. The same single-creased ribbon, but held between two motorised clamps that can be rotated separately, with small targets resting on its two halves. Each half is an independent elastica joined by the crease, which the source reports as surviving several consecutive actuations.

Function. Not biological: with only two actuators, one ribbon picks which of three objects it throws off. Rotating the left clamp alone snaps only the left half and propels the right-most object, leaving the others in place; reversing the sequence clears the left-most object; driving both clamps together throws the central one. For a cleaning gripper this is a selectable debris-ejection stroke built into the finger itself.

Mechanism. Snap-through localises in the half whose end is being turned, so the two halves trigger independently and the boundary conditions alone choose the snap site. Because a creased half releases more energy than an unfolded strip, the jump is impulsive enough to launch the resting object rather than merely tilt it. Selectivity is kinematic, not force-controlled, so the same part stores, latches and ejects.

Scale: organism 10 to 100 mm; proposed brick 40 to 120 mm.

References:
- Augmented snap-through instability of folded strips (2024), arXiv:2410.02402

Notes. Derived from the demonstration experiment in Fig. 4 and Movie S2 of the same paper; this is the paper's only application result, so it is carded separately from the crease mechanism because the transferable idea is the actuation scheme (which end turns), not the strip geometry. OVERLAP: no library brick does selective ejection - tip_bistable's snap entries are closing/pinching actions (flytrap, snap-pinch cloth cusp), and pad_bristle has no release mechanism, so this could bolt onto a bristle tip as its self-clean stroke. MEASURED VALUES: none for this behaviour - the source reports no impact force, ejection distance or snap time for the balls, and its inline numerals are lost in the extracted text. FDM EVIDENCE: none, printed by nobody in either source, so both evidence lists stay empty. DOUBT: selectivity depends on the crease staying intact and on friction holding the resting objects during the quasistatic loading phase; at 0.8-2 mm printed walls the object-release threshold and the snap energy must be tuned together, which the source does not quantify.
