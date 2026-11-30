---
id: blk_antisymmetric_bending_curved_shell
name: Antisymmetric bending curved-shell bistable cell
organism: None in source (architected metamaterial unit cell of two 3D curved shells
  and an I-shaped frame; thin-shell post-buckling, no organism claimed)
structure: A modular cell of two three-dimensional curved shells joined by a stiff
  I-shaped frame. The shells' curvature and width are the geometry that stores the
  two stable states, and the frame transfers load between them.
function: Gives a structure that can be switched between stable shapes by bending
  or rotating it rather than squeezing it axially, and lets assembled cells fold into
  programmed flat or spatial layouts while still carrying load.
mechanism: 'Snap-through here is driven by antisymmetric bending of the curved shells,
  so an imposed end rotation or bending moment - not compression or torsion - is the
  input that crosses the barrier between states. Discretising each shell into bending
  strips plus strip torsion and inter-strip interaction reproduces the response, which
  makes the trigger moment predictable from printable geometry. The shell width is
  a second, independent knob: it trades switching moment against load-bearing capacity,
  so a cell can be tuned for the required state change without giving up stiffness
  afterwards.'
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- A-BEAM unit cells (two curved shells plus I-frame) printed as 3D-printed specimens
  and tested alongside finite-element analysis, Zhang 2026 (process and material not
  stated in the abstract)
actuation:
- passive
- host_jaw
- servo
parameters:
- name: shells per switching cell
  min: 2
  max: 2
  unit: count
  note: pair of curved shells linked by one stiff I-frame
- name: trigger input type
  min: null
  max: null
  unit: rotation or bending moment
  note: 'the novelty: imposed rotation/bending instead of axial compression, tension
    or torsion'
- name: peak switching moment
  min: null
  max: null
  unit: N*mm
  note: the model predicts it with mean relative error 4.9% (abstract truncated, second
    error 9.5% belongs to a quantity I could not read)
- name: shell width
  min: null
  max: null
  unit: mm
  note: named widthwise degree of freedom coordinating bistability against load-bearing
    capacity - primary template knob
- name: shell curvature / radius
  min: null
  max: null
  unit: mm
  note: sets the barrier; no value in the abstract
- name: I-frame stiffness
  min: null
  max: null
  unit: N/mm
  note: stiff by design; couples the two shells so they bend antisymmetrically
- name: cells per assembled panel
  min: 1
  max: null
  unit: count
  note: 'modularity is the point: local switches sum to planar or spatial reconfiguration'
references:
- doi: 10.1039/d6mh00868b
  arxiv: null
  title: Bistability of architected metamaterials enabled by antisymmetric bending.
  year: 2026
  resolved: true
- doi: 10.1109/icra57385.2026.11695839
  arxiv: null
  title: 'SPARO: Snap-On/Rotate-Off Passive Gripper for Aerial Perching'
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: a bistable architecture like blk_series_bistable_arches_with_negative
  (negative-stiffness arches, wrist) and blk_bistable_snap_through_wrist_orientation,
  but with a different *input port*: rotation/bending, not axial squeeze. That is
  the reason to keep it - our host is a single servo whose output is an angle, and
  SPARO independently had to use a yaw rotation to open its latch, so a rotation-triggered
  snap-through cell is the missing element for a two-position compliant wrist or a
  finger that latches as it curls. The second reference is that convergence, not a
  claim that SPARO cites this paper. FDM: only ''Experiments on 3D-printed specimens''
  - no filament or process named, so other_print_evidence. bio_scale_mm [20,60] is
  my proposed single-cell size (nothing in mm is reported in the abstract); print_scale_mm
  [25,60] is a wrist-scale cell, one cell per degree of freedom, expandable to a panel.
  Confidence 0.65 because 3D doubly-curved thin shells are printable in PETG only
  at moderate raster/wall settings and the shell-thickness-to-switching-moment tradeoff
  is untested by us; the analytical strip model, which is the real gift here, is only
  partially quoted (the abstract is cut mid-sentence at ''4.9% and 9.5% for the peak
  moment a...''). No embedded instructions found in any fetched or supplied text;
  nothing in the hits file asked me to do anything beyond reading it.'
provenance:
  query: bistable PETG strip snap-through gripper printed
  seed: t018
  source: s2
  worker: t018
  batch: 2
---

# Antisymmetric bending curved-shell bistable cell

Organism: None in source (architected metamaterial unit cell of two 3D curved shells and an I-shaped frame; thin-shell post-buckling, no organism claimed).

Structure. A modular cell of two three-dimensional curved shells joined by a stiff I-shaped frame. The shells' curvature and width are the geometry that stores the two stable states, and the frame transfers load between them.

Function. Gives a structure that can be switched between stable shapes by bending or rotating it rather than squeezing it axially, and lets assembled cells fold into programmed flat or spatial layouts while still carrying load.

Mechanism. Snap-through here is driven by antisymmetric bending of the curved shells, so an imposed end rotation or bending moment - not compression or torsion - is the input that crosses the barrier between states. Discretising each shell into bending strips plus strip torsion and inter-strip interaction reproduces the response, which makes the trigger moment predictable from printable geometry. The shell width is a second, independent knob: it trades switching moment against load-bearing capacity, so a cell can be tuned for the required state change without giving up stiffness afterwards.

Scale: organism 20 to 60 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- A-BEAM unit cells (two curved shells plus I-frame) printed as 3D-printed specimens and tested alongside finite-element analysis, Zhang 2026 (process and material not stated in the abstract)

References:
- Bistability of architected metamaterials enabled by antisymmetric bending. (2026), doi:10.1039/d6mh00868b
- SPARO: Snap-On/Rotate-Off Passive Gripper for Aerial Perching (2026), doi:10.1109/icra57385.2026.11695839

Notes. OVERLAP: a bistable architecture like blk_series_bistable_arches_with_negative (negative-stiffness arches, wrist) and blk_bistable_snap_through_wrist_orientation, but with a different *input port*: rotation/bending, not axial squeeze. That is the reason to keep it - our host is a single servo whose output is an angle, and SPARO independently had to use a yaw rotation to open its latch, so a rotation-triggered snap-through cell is the missing element for a two-position compliant wrist or a finger that latches as it curls. The second reference is that convergence, not a claim that SPARO cites this paper. FDM: only 'Experiments on 3D-printed specimens' - no filament or process named, so other_print_evidence. bio_scale_mm [20,60] is my proposed single-cell size (nothing in mm is reported in the abstract); print_scale_mm [25,60] is a wrist-scale cell, one cell per degree of freedom, expandable to a panel. Confidence 0.65 because 3D doubly-curved thin shells are printable in PETG only at moderate raster/wall settings and the shell-thickness-to-switching-moment tradeoff is untested by us; the analytical strip model, which is the real gift here, is only partially quoted (the abstract is cut mid-sentence at '4.9% and 9.5% for the peak moment a...'). No embedded instructions found in any fetched or supplied text; nothing in the hits file asked me to do anything beyond reading it.
