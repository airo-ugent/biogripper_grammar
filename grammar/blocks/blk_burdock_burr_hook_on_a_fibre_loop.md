---
id: blk_burdock_burr_hook_on_a_fibre_loop
name: Burdock burr hook on a fibre loop
organism: Arctium lappa (greater burdock); hooked involucre bract
structure: The burr head is a cup of bracts whose tips bend back into stiff recurved
  hooks one or two millimetres long, each with a sharp cut face, a curved shank and
  a deep throat. The hook is rigid at the tip and grades into a more compliant base
  where it joins the head.
function: The hooks pass through the looped pile of passing fur and the head is carried
  off, dispersing seed. A hook that has taken a loop cannot leave it unless the fibre
  slips over the tip or breaks.
mechanism: 'Once a fibre loop sits in the throat, the pull-out load appears as a tension
  difference between the two legs of the loop and the loop wraps the shank through
  an angle, so the carried ratio follows the capstan law T2/T1 = e^(mu*theta) - the
  exponential in wrap angle is why a very shallow hook holds so tenaciously. Release
  therefore happens by the fibre sliding around the tip rather than by the hook springing
  open, so a printed hook wants a small tip radius and a throat that keeps the wrap
  angle high on the target material. Chen 2026 measures exactly this contact on a
  textile needle hook: two-side yarn tension around a fixed wrap gives an equivalent
  friction coefficient, and wear of the hook surface drifts that coefficient until
  the hook drops its yarn, so slip - not strength - is the life-limiting failure mode
  of a hook that must retain a strand.'
bio_scale_mm:
- 8.0
- 18.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: wrap_angle_deg
  min: 60
  max: 140
  unit: deg
  note: theta, the angle the captured loop subtends on the hook shank; Chen 2026 calibrated
    theta = 105 deg for its yarn-hook path and held it constant over the life test
- name: tension_ratio_capacity
  min: 1.01
  max: 4.2
  unit: '-'
  note: 'Chen 2026 ratio bounds: Rmin = 1.01 to exclude non-physical negative mu,
    Rmax = 4.2 before the estimate saturates; read as the tight/slack tension ratio
    one hook can carry'
- name: equivalent_friction_coefficient
  min: 0.0
  max: 0.78
  unit: '-'
  note: 'derived, not measured: mu = ln(R)/theta with R = 4.2 and theta = 105 deg
    (1.833 rad). The paper stresses this is an interface indicator, not a material
    constant'
- name: hook_height_mm
  min: 3
  max: 8
  unit: mm
  note: proposed; the plant hook is 1-2 mm and a 1 mm TPU hook will not open a cloth
    pile, so scale up roughly four times and thin the count
- name: hook_tip_radius_mm
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed; must stay smaller than the pile loop of the target cloth or the
    hook rides over it
- name: throat_depth_mm
  min: 1.5
  max: 4
  unit: mm
  note: radial depth behind the tip; sets the wrap angle the caught loop reaches
- name: hook_pitch_mm
  min: 4
  max: 9
  unit: mm
  note: spacing over a 25-60 mm fingertip patch (about 20-60 hooks per patch)
- name: valid_tension_floor_fraction
  min: 0.05
  max: 0.05
  unit: '-'
  note: 'Chen 2026 gate Tmin = 0.05 T; below it the ratio-logarithm blows up - transfer
    to sensing: do not judge a hook''s grip from a slack strand'
references:
- doi: 10.3390/s26103011
  arxiv: null
  title: Online Friction Measurement and Wear-Life Determination for Textile Needle
    Hooks Based on Closed-Loop Tension Control and the Capstan Model
  year: 2026
  resolved: true
tags:
- adhere
- capture
- grasp
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Direct fit to task M1/M2 (pick a flat and a crumpled microfibre cloth): a
  hooked patch lifts a looped-pile cloth with no pinch force, and a gated version
  of the same hook is a strand cleat for a brush handle or an instrument tether. Registry:
  pad_bristle (tip family, no source card) is the nearest, and the snake-scale brick
  is the smooth-anisotropic cousin - this card is the discrete-hook variant, so treat
  as a pad_bristle source candidate rather than a new tip. Seeds s111/s119 will cover
  burr attachment mechanics properly; what this card adds is the quantitative capstan
  framing and the wear/slip failure mode, taken from a knitting-needle-hook paper
  (full text read, 20k chars, ends part-way through the methods, so hook radius and
  hook size are NOT in what I read). HONESTY FLAG: the Arctium biology itself is my
  general knowledge, uncited here; no hit printed a hook array, and the mechanical
  argument for promotion is a 3-8 mm hook printed down-facing in TPU 95A or PETG,
  which is ordinary FDM. Risk: flat-woven or low-pile cloth offers no loop to catch,
  so the brick works on pile fabrics only.'
provenance:
  query: needle gripper textile
  seed: s191
  source: s2
  worker: s191
  batch: 1
---

# Burdock burr hook on a fibre loop

Organism: Arctium lappa (greater burdock); hooked involucre bract.

Structure. The burr head is a cup of bracts whose tips bend back into stiff recurved hooks one or two millimetres long, each with a sharp cut face, a curved shank and a deep throat. The hook is rigid at the tip and grades into a more compliant base where it joins the head.

Function. The hooks pass through the looped pile of passing fur and the head is carried off, dispersing seed. A hook that has taken a loop cannot leave it unless the fibre slips over the tip or breaks.

Mechanism. Once a fibre loop sits in the throat, the pull-out load appears as a tension difference between the two legs of the loop and the loop wraps the shank through an angle, so the carried ratio follows the capstan law T2/T1 = e^(mu*theta) - the exponential in wrap angle is why a very shallow hook holds so tenaciously. Release therefore happens by the fibre sliding around the tip rather than by the hook springing open, so a printed hook wants a small tip radius and a throat that keeps the wrap angle high on the target material. Chen 2026 measures exactly this contact on a textile needle hook: two-side yarn tension around a fixed wrap gives an equivalent friction coefficient, and wear of the hook surface drifts that coefficient until the hook drops its yarn, so slip - not strength - is the life-limiting failure mode of a hook that must retain a strand.

Scale: organism 8 to 18 mm; proposed brick 25 to 60 mm.

References:
- Online Friction Measurement and Wear-Life Determination for Textile Needle Hooks Based on Closed-Loop Tension Control and the Capstan Model (2026), doi:10.3390/s26103011

Notes. Direct fit to task M1/M2 (pick a flat and a crumpled microfibre cloth): a hooked patch lifts a looped-pile cloth with no pinch force, and a gated version of the same hook is a strand cleat for a brush handle or an instrument tether. Registry: pad_bristle (tip family, no source card) is the nearest, and the snake-scale brick is the smooth-anisotropic cousin - this card is the discrete-hook variant, so treat as a pad_bristle source candidate rather than a new tip. Seeds s111/s119 will cover burr attachment mechanics properly; what this card adds is the quantitative capstan framing and the wear/slip failure mode, taken from a knitting-needle-hook paper (full text read, 20k chars, ends part-way through the methods, so hook radius and hook size are NOT in what I read). HONESTY FLAG: the Arctium biology itself is my general knowledge, uncited here; no hit printed a hook array, and the mechanical argument for promotion is a 3-8 mm hook printed down-facing in TPU 95A or PETG, which is ordinary FDM. Risk: flat-woven or low-pile cloth offers no loop to catch, so the brick works on pile fabrics only.
