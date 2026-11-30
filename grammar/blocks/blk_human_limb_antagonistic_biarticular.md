---
id: blk_human_limb_antagonistic_biarticular
name: Human limb antagonistic biarticular stiffness control
organism: Homo sapiens (limb musculoskeletal arrangement, human-limb-inspired actuator)
structure: A real limb puts monoarticular actuators across one joint and biarticular
  actuators across two, arranged in antagonistic pairs, so every joint feels both
  a dedicated and a shared pull. Hoippner et al. rebuilt that layout as a six-actuator
  joint with internal elasticity, explicitly without pneumatic artificial muscles
  and without tendon coupling.
function: Co-contraction lets an animal set how stiff the limb is without moving the
  hand, and it changes the shape and direction of the endpoint stiffness, which is
  what a tool-using limb needs when contact geometry changes. In the robot the biarticular
  channels extended the achievable stiffness range about 70-fold compared with an
  otherwise similar actuator with no biarticular coupling.
mechanism: A monoarticular channel raises stiffness at one joint, while a biarticular
  channel raises it at both joints at once and therefore rotates and reshapes the
  endpoint Cartesian stiffness tensor. Because the two families act on different parts
  of that tensor, joint positions and stiffness are independently assignable, which
  is what the six channels buy. The authors recommend driving Cartesian stiffness
  isotropy as the optimisation target, i.e. set the biarticular moment arms so the
  tensor stays round, which is also the natural target for an under-actuated printed
  version.
bio_scale_mm:
- 440.0
- 530.0
print_scale_mm:
- 45.0
- 95.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: actuated channels per coupled joint pair
  min: 6
  max: 6
  unit: count
  note: source full-actuation version; an under-actuated printed brick should aim
    lower, the authors themselves propose optimising an under-actuated version
- name: stiffness range extension
  min: 70
  max: 70
  unit: fold
  note: reported versatility gain of adding biarticular coupling over a monoarticular-only
    actuator of the same build
- name: endpoint stiffness tensor orientation authority
  min: null
  max: null
  unit: deg
  note: 'qualitative: biarticular channels rotate and reshape the Cartesian stiffness
    ellipse; the paper''s abstract gives no numbers and I did not have its full text'
- name: stiffness isotropy target
  min: null
  max: null
  unit: ratio
  note: proposed optimisation criterion (isotropic Cartesian stiffness) rather than
    a measured value
- name: co-contraction pretension
  min: null
  max: null
  unit: N
  note: not reported in the abstract; the printed template variable would be the pretension
    travel of the antagonistic pair
- name: servo body width to match
  min: 20
  max: 28.5
  unit: mm
  note: XL330/XC330 20 mm versus XM430 28.5 mm in hardware/servos.yaml, which caps
    how many channels one brick can carry
- name: joint angular position authority
  min: 1
  max: 1
  unit: independent
  note: positions and stiffness are independently controllable in the six-channel
    design, so the brick must not couple them through one cable
references:
- doi: 10.1109/icra.2014.6907349
  arxiv: null
  title: A new biarticular joint mechanism to extend stiffness ranges
  year: 2014
  resolved: true
- doi: 10.1088/1748-3190/11/4/046003
  arxiv: null
  title: A new biarticular actuator design facilitates control of leg function in
    BioBiped3
  year: 2016
  resolved: true
tags:
- stiffen
- lock
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'This is the only card in the seed that speaks directly to variable stiffness
  on demand, which is the mechanism class the curator wants for holding media under
  contact disturbance; BioBiped3 supports it from the abstract with ''appropriate
  adjustment of biarticular spring rest length and stiffness can simplify the control''.
  I read only its abstract, so every quantitative field beyond the six-actuator count
  and the 70-fold figure is left null rather than guessed. Overlaps jamming_string
  and tip_bistable in the stiffness-switching role, but is electromechanical rather
  than jamming or snapping, and overlaps return_strip in that an antagonistic pair
  is the same object class. Weak on promotion criterion 1: no print evidence at all,
  only a built non-printed joint, so it needs a plain mechanical argument (printed
  cable guides, a printed elastic column and a Dynamixel horn are enough to reproduce
  the channel topology). Our version would be tendon-pretension with two servos, even
  though the source explicitly avoids tendon coupling, and that deviation should be
  the curator''s call. bio_scale_mm is my own estimate: no source in this seed gives
  anatomical dimensions, so I took a knee-to-heel human muscle-tendon unit as about
  0.25 to 0.30 of the 176 +/- 7.3 cm stature reported for the participants in the
  2025 perturbed-walking paper.'
provenance:
  query: biarticular muscle robot joint coupling
  seed: s168
  source: openalex
  worker: s168
  batch: 1
---

# Human limb antagonistic biarticular stiffness control

Organism: Homo sapiens (limb musculoskeletal arrangement, human-limb-inspired actuator).

Structure. A real limb puts monoarticular actuators across one joint and biarticular actuators across two, arranged in antagonistic pairs, so every joint feels both a dedicated and a shared pull. Hoippner et al. rebuilt that layout as a six-actuator joint with internal elasticity, explicitly without pneumatic artificial muscles and without tendon coupling.

Function. Co-contraction lets an animal set how stiff the limb is without moving the hand, and it changes the shape and direction of the endpoint stiffness, which is what a tool-using limb needs when contact geometry changes. In the robot the biarticular channels extended the achievable stiffness range about 70-fold compared with an otherwise similar actuator with no biarticular coupling.

Mechanism. A monoarticular channel raises stiffness at one joint, while a biarticular channel raises it at both joints at once and therefore rotates and reshapes the endpoint Cartesian stiffness tensor. Because the two families act on different parts of that tensor, joint positions and stiffness are independently assignable, which is what the six channels buy. The authors recommend driving Cartesian stiffness isotropy as the optimisation target, i.e. set the biarticular moment arms so the tensor stays round, which is also the natural target for an under-actuated printed version.

Scale: organism 440 to 530 mm; proposed brick 45 to 95 mm.

References:
- A new biarticular joint mechanism to extend stiffness ranges (2014), doi:10.1109/icra.2014.6907349
- A new biarticular actuator design facilitates control of leg function in BioBiped3 (2016), doi:10.1088/1748-3190/11/4/046003

Notes. This is the only card in the seed that speaks directly to variable stiffness on demand, which is the mechanism class the curator wants for holding media under contact disturbance; BioBiped3 supports it from the abstract with 'appropriate adjustment of biarticular spring rest length and stiffness can simplify the control'. I read only its abstract, so every quantitative field beyond the six-actuator count and the 70-fold figure is left null rather than guessed. Overlaps jamming_string and tip_bistable in the stiffness-switching role, but is electromechanical rather than jamming or snapping, and overlaps return_strip in that an antagonistic pair is the same object class. Weak on promotion criterion 1: no print evidence at all, only a built non-printed joint, so it needs a plain mechanical argument (printed cable guides, a printed elastic column and a Dynamixel horn are enough to reproduce the channel topology). Our version would be tendon-pretension with two servos, even though the source explicitly avoids tendon coupling, and that deviation should be the curator's call. bio_scale_mm is my own estimate: no source in this seed gives anatomical dimensions, so I took a knee-to-heel human muscle-tendon unit as about 0.25 to 0.30 of the 176 +/- 7.3 cm stature reported for the participants in the 2025 perturbed-walking paper.
