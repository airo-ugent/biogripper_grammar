---
id: blk_angled_bristle_array_anisotropic
name: Angled bristle array anisotropic friction
organism: None reported (bristle-bot bristle array; the sources give a robot, not
  an organism)
structure: A row of slender compliant bristles inclined to the substrate, each rooted
  in a body that behaves like a torsional spring at its base. In the shaker prototype
  the array was two 30 mm-wide paper strips with 8 mm free length carrying a 55 x
  35 x 17 mm, 10.5 g body; the printed milli-scale versions used 45 and 60 degree
  bristle tilt at roughly coin scale.
function: 'In the robots it turns vertical vibration into directed travel, because
  the array resists sliding on its heels and slides easily over its tips. Read as
  a brick, that is a one-way drag element for a fingertip pad: it glides when swept
  one way and digs in when swept the other, so a wipe stroke can be made to move debris
  preferentially in one direction.'
mechanism: Under vertical oscillation the normal load on the bristle tips cycles and
  the array alternates a stick phase, where the bristles bend and carry the body,
  with a slip phase, where the tips slide. The inclined bristles are far softer in
  bending one way than the other, so the two phases deliver unequal friction impulses,
  and the sign of the net motion depends on where the drive frequency sits between
  the stick-phase and slip-phase resonances. Tilt angle and bristle length set those
  resonances and the ceiling on speed, which scales as frequency x bristle length
  x tilt angle.
bio_scale_mm:
- 8.0
- 55.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- milli-bristle-bots with 45 and 60 degree bristle tilt (body and bristles in one
  part), Formlabs Form 3 resin with 2.8 GPa Young's modulus, Kim et al. 2020
- Swarmodroid 1.0 bristle-bots with reconfigurable 3D-printed bodies, process unstated,
  Dmitriev et al. 2023
actuation:
- passive
- host_jaw
- other
parameters:
- name: bristle tilt angle from substrate
  min: 35.2
  max: 60
  unit: deg
  note: '35.2 deg unloaded inclination in the shaker prototype (Cicconofri et al.
    2017); 45 deg and 60 deg measured from the horizontal on the printed milli-bots
    (Kim et al. 2020). The single most sensitive parameter: it sets both resonances
    and speed.'
- name: bristle free length
  min: 8
  max: null
  unit: mm
  note: 8 mm paper strips (Cicconofri et al. 2017). The milli-bot leg length is stated
    as millimetre-scale but its numeric value was lost when the full text was extracted,
    so no upper bound is quoted.
- name: bristle array width
  min: 30
  max: 30
  unit: mm
  note: each of the two bristle strips was 30 mm wide (Cicconofri et al. 2017)
- name: carried body footprint
  min: 17
  max: 55
  unit: mm
  note: 55 x 35 x 17 mm body, 10.5 g (Cicconofri et al. 2017); the three bounds of
    one box, given here as a span
- name: drive frequency band for direction inversion (external vibration)
  min: 7
  max: 21
  unit: Hz
  note: net motion in one direction at 7 Hz and the opposite at 21 Hz; 10-18 Hz was
    inconclusive (Cicconofri et al. 2017)
- name: on-board actuation frequency (piezoelectric)
  min: 10000
  max: 100000
  unit: Hz
  note: sinusoidal drive band used on glass for the printed milli-bots (Kim et al.
    2020)
- name: bristle root torsional stiffness
  min: null
  max: null
  unit: N m/rad
  note: k_beta is the central parameter of both models; every numeric value was stripped
    by the full-text extraction, so a template has to sweep it by simulation
- name: bristle material Young's modulus
  min: 2800
  max: 2800
  unit: MPa
  note: Formlabs resin (Kim et al. 2020). TPU 95A is two to three orders softer, so
    a printed TPU brick needs shorter or thicker bristles for the same bending stiffness.
references:
- doi: 10.1007/978-3-319-33714-2_25
  arxiv: '1702.00343'
  title: 'The inversion of motion of bristle bots: analytical and experimental analysis'
  year: 2017
  resolved: true
- doi: 10.1016/j.ijnonlinmec.2020.103551
  arxiv: '2002.10344'
  title: On the Forward and Backward Motion of Milli-Bristle-Bots
  year: 2020
  resolved: true
- doi: 10.1016/j.ijnonlinmec.2014.12.010
  arxiv: '1410.8153'
  title: 'Motility of a Model Bristle-Bot: a Theoretical Analysis'
  year: 2014
  resolved: true
tags:
- brush
- wipe
- scrape
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: the anisotropic-friction idea duplicates pad_scales (snake ventral
  scales); the difference is the structure, a tall compliant bristle field instead
  of low overlapping scales, which also reaches the surface and cleans between ridges.
  What is new for the library is the parameter set (tilt angle, length, root stiffness,
  frequency) measured against direction reversal. It is also the mechanical heart
  of what pad_bristle was registered for, so it could serve as that brick''s first
  source card. SCALE CHOICE: print_scale_mm is a fingertip pad 25-70 mm across carrying
  a row of 8-20 mm bristles, taken from the 55 x 35 mm body plus 8 mm bristles of
  the shaker prototype (Cicconofri et al. 2017), the only fully reported printed-size
  combination at usable scale. CAVEATS: (1) no source in this seed printed bristles
  by FDM; the only stated print process is Formlabs resin at 2.8 GPa. (2) The direction-switching
  half of the mechanism needs vibration (an off-board shaker or an on-board piezo),
  which is outside the allowed actuation list, so the gripper-relevant part is the
  static anisotropic drag, not the self-locomotion. (3) The paper''s own bristles
  were paper strips, not a monolithic print, so the coupon argument rests on geometry,
  not on a printed demonstration.'
provenance:
  query: bristle robot
  seed: s085
  source: arxiv
  worker: s085
  batch: 1
---

# Angled bristle array anisotropic friction

Organism: None reported (bristle-bot bristle array; the sources give a robot, not an organism).

Structure. A row of slender compliant bristles inclined to the substrate, each rooted in a body that behaves like a torsional spring at its base. In the shaker prototype the array was two 30 mm-wide paper strips with 8 mm free length carrying a 55 x 35 x 17 mm, 10.5 g body; the printed milli-scale versions used 45 and 60 degree bristle tilt at roughly coin scale.

Function. In the robots it turns vertical vibration into directed travel, because the array resists sliding on its heels and slides easily over its tips. Read as a brick, that is a one-way drag element for a fingertip pad: it glides when swept one way and digs in when swept the other, so a wipe stroke can be made to move debris preferentially in one direction.

Mechanism. Under vertical oscillation the normal load on the bristle tips cycles and the array alternates a stick phase, where the bristles bend and carry the body, with a slip phase, where the tips slide. The inclined bristles are far softer in bending one way than the other, so the two phases deliver unequal friction impulses, and the sign of the net motion depends on where the drive frequency sits between the stick-phase and slip-phase resonances. Tilt angle and bristle length set those resonances and the ceiling on speed, which scales as frequency x bristle length x tilt angle.

Scale: organism 8 to 55 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- milli-bristle-bots with 45 and 60 degree bristle tilt (body and bristles in one part), Formlabs Form 3 resin with 2.8 GPa Young's modulus, Kim et al. 2020
- Swarmodroid 1.0 bristle-bots with reconfigurable 3D-printed bodies, process unstated, Dmitriev et al. 2023

References:
- The inversion of motion of bristle bots: analytical and experimental analysis (2017), doi:10.1007/978-3-319-33714-2_25
- On the Forward and Backward Motion of Milli-Bristle-Bots (2020), doi:10.1016/j.ijnonlinmec.2020.103551
- Motility of a Model Bristle-Bot: a Theoretical Analysis (2014), doi:10.1016/j.ijnonlinmec.2014.12.010

Notes. OVERLAP: the anisotropic-friction idea duplicates pad_scales (snake ventral scales); the difference is the structure, a tall compliant bristle field instead of low overlapping scales, which also reaches the surface and cleans between ridges. What is new for the library is the parameter set (tilt angle, length, root stiffness, frequency) measured against direction reversal. It is also the mechanical heart of what pad_bristle was registered for, so it could serve as that brick's first source card. SCALE CHOICE: print_scale_mm is a fingertip pad 25-70 mm across carrying a row of 8-20 mm bristles, taken from the 55 x 35 mm body plus 8 mm bristles of the shaker prototype (Cicconofri et al. 2017), the only fully reported printed-size combination at usable scale. CAVEATS: (1) no source in this seed printed bristles by FDM; the only stated print process is Formlabs resin at 2.8 GPa. (2) The direction-switching half of the mechanism needs vibration (an off-board shaker or an on-board piezo), which is outside the allowed actuation list, so the gripper-relevant part is the static anisotropic drag, not the self-locomotion. (3) The paper's own bristles were paper strips, not a monolithic print, so the coupon argument rests on geometry, not on a printed demonstration.
