---
id: blk_belt_driven_transverse_wrist_joint
name: Belt-driven transverse wrist joint
organism: Homo sapiens (radiocarpal wrist flexion/extension axis)
structure: 'One rotational degree of freedom at the wrist about the transverse (radioulnar)
  axis: the printed wrist link carries a pulley and a standard GT2 fibreglass-reinforced
  timing belt runs down to the motor in the forearm tower, which holds the motors
  and electronics.'
function: Tilts the palm toward parallel with a table, a bowl rim or a pipe, which
  a wristless hand cannot do because the arm itself blocks the approach; ORCA added
  this single DOF specifically because its absence hurt grasping.
mechanism: 'The wrist carries higher loads than a finger, so a toothed belt replaces
  fishing-line tendons: a reinforced belt has negligible slack buildup over time and
  cannot slip out of calibration under a sustained contact force. Because the belt
  transmits rather than a tendon under tension, the motor can stay proximal in the
  forearm, keeping the moving wrist light. ORCA deliberately took only one wrist DOF,
  since the human wrist is far more limited in radial/ulnar deviation than in flexion/extension.'
bio_scale_mm:
- 40.0
- 65.0
print_scale_mm:
- 45.0
- 85.0
fdm_evidence: []
other_print_evidence:
- ORCA wrist mechanism and palm base, 3D-printed PLA (process not labelled beyond
  3D-printing for these parts), GT2 timing belt off-the-shelf, Christoph et al. 2025
actuation:
- servo
parameters:
- name: wrist flexion
  min: 45
  max: 90
  unit: deg
  note: 'Ruka-v2 Table 2: human requirement 80-90 deg, its own achieved 45 deg; ORCA''s
    figure did not survive the text extraction (blank in the fetched passage)'
- name: wrist extension
  min: 30
  max: 70
  unit: deg
  note: 'Ruka-v2 Table 2: human 70 deg, achieved 30 deg'
- name: timing belt pitch
  min: 2
  max: 2
  unit: mm
  note: source names a GT2 belt; the 2 mm pitch is what that designation means, it
    is not written out in the paper
- name: wrist DOF count
  min: 1
  max: 2
  unit: count
  note: ORCA 1 (flexion/extension only, deviation dropped for cost and complexity),
    Ruka-v2 2 (decoupled parallel linkages)
- name: belt reinforcement
  min: null
  max: null
  unit: material
  note: fibreglass-reinforced belt chosen for negligible slack over time - a constraint
    on any printed substitute (no printed toothed belt is reported in these hits)
- name: motor location
  min: null
  max: null
  unit: mm distal
  note: forearm tower, not in the wrist, so the rotating link stays light; for a dxl_wrist
    brick with the servo in the joint this trade-off must be revisited
references:
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
tags:
- conform
- wipe
- reach
confidence: 0.62
status: verified
restricted: false
notes: 'Overlap: second route to the empty dxl_wrist brick (pending_drawing, ''seahorse
  tail base, vertebrate wrist''); the curator may merge it with the parallel-linkage
  card as two drive variants of one wrist template, since both span the same angle
  ranges. Relevance is direct to S1-S4 (keeping a held cloth pad flush on a tile,
  bowl, pipe and inside corner) and to I1-I4 (a tool carried at an angle). Caveats:
  an off-the-shelf GT2 belt and pulley are metal/glass-filled, not printed - a printed
  substitute is the risk here and drives confidence to 0.62; printing the pulley in
  PETG or PLA and the pad-side link in TPU is the sensible split. ORCA''s own wrist
  flexion/extension magnitudes are missing from the fetched text, so the angle parameters
  come from Ruka-v2''s human-vs-robot table. bio_scale_mm is the human wrist span
  (my estimate; no mm in either source), print_scale_mm sized to a cobot wrist module
  that can clamp an XM430-class servo body (28.5 x 46.5 x 34 mm, hardware/servos.yaml).'
provenance:
  query: open-source robot hand
  seed: s161
  source: arxiv
  worker: s161
  batch: 1
---

# Belt-driven transverse wrist joint

Organism: Homo sapiens (radiocarpal wrist flexion/extension axis).

Structure. One rotational degree of freedom at the wrist about the transverse (radioulnar) axis: the printed wrist link carries a pulley and a standard GT2 fibreglass-reinforced timing belt runs down to the motor in the forearm tower, which holds the motors and electronics.

Function. Tilts the palm toward parallel with a table, a bowl rim or a pipe, which a wristless hand cannot do because the arm itself blocks the approach; ORCA added this single DOF specifically because its absence hurt grasping.

Mechanism. The wrist carries higher loads than a finger, so a toothed belt replaces fishing-line tendons: a reinforced belt has negligible slack buildup over time and cannot slip out of calibration under a sustained contact force. Because the belt transmits rather than a tendon under tension, the motor can stay proximal in the forearm, keeping the moving wrist light. ORCA deliberately took only one wrist DOF, since the human wrist is far more limited in radial/ulnar deviation than in flexion/extension.

Scale: organism 40 to 65 mm; proposed brick 45 to 85 mm.

Other print evidence (not FDM):
- ORCA wrist mechanism and palm base, 3D-printed PLA (process not labelled beyond 3D-printing for these parts), GT2 timing belt off-the-shelf, Christoph et al. 2025

References:
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660

Notes. Overlap: second route to the empty dxl_wrist brick (pending_drawing, 'seahorse tail base, vertebrate wrist'); the curator may merge it with the parallel-linkage card as two drive variants of one wrist template, since both span the same angle ranges. Relevance is direct to S1-S4 (keeping a held cloth pad flush on a tile, bowl, pipe and inside corner) and to I1-I4 (a tool carried at an angle). Caveats: an off-the-shelf GT2 belt and pulley are metal/glass-filled, not printed - a printed substitute is the risk here and drives confidence to 0.62; printing the pulley in PETG or PLA and the pad-side link in TPU is the sensible split. ORCA's own wrist flexion/extension magnitudes are missing from the fetched text, so the angle parameters come from Ruka-v2's human-vs-robot table. bio_scale_mm is the human wrist span (my estimate; no mm in either source), print_scale_mm sized to a cobot wrist module that can clamp an XM430-class servo body (28.5 x 46.5 x 34 mm, hardware/servos.yaml).
