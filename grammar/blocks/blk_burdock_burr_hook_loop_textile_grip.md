---
id: blk_burdock_burr_hook_loop_textile_grip
name: Burdock burr hook-loop textile grip
organism: Arctium (burdock) and Xanthium / Bidens (cocklebur, beggar-ticks), recurved
  hooks on the fruit bracts of the burr
structure: A burr is a spiny fruit whose bracts each end in a stiff, recurved, fish-hook
  tip, packed densely over the fruit surface and much harder than the hairs it catches.
  The switchable-adhesion review lists this hook-loop pair as the prototype of mechanically-based
  switchable adhesion, and the 2026 tribology review figures the fruit surface of
  Xanthium L. as the model for a hook-spine surface.
function: 'Seed dispersal by animals: the hooks latch onto fur and clothing to carry
  the fruit away, and it is shed again by peeling rather than by breaking. The same
  geometry became nylon hook-and-loop tape.'
mechanism: 'Each hook encircles or pierces one loop of the counter-fabric, so load
  spreads over hundreds of independent single-hook catches. Resistance is strongly
  directional: shear along the surface keeps the loop riding on the curved shank,
  while a peel or lift at the hook base lets it walk out, so attachment is strong
  and release is cheap. In the engineered descendant the hooks are stiff against a
  soft loop pile, which is exactly the terry-cloth and microfibre case.'
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook_height_mm
  min: 0.6
  max: 2.5
  unit: mm
  note: proposed for a 0.4 mm-nozzle FDM brick; the sources give no burdock hook dimensions
- name: hook_pitch_mm
  min: 1.2
  max: 4.0
  unit: mm
  note: proposed; must be coarser than the counter-fabric loop pitch or the hooks
    ride over instead of catching
- name: hook_tip_radius_mm
  min: 0.15
  max: 0.6
  unit: mm
  note: proposed; a blunt pestle head was found to wear better than a sharp hook or
    a mushroom tip
- name: patch_area_cm2
  min: 2
  max: 12
  unit: cm^2
  note: one fingertip face; interlock strength scales with engaged area, and reported
    interlocker shear strengths span 3-163 N/cm^2
- name: counter_loop_height_mm
  min: 0.5
  max: 4.0
  unit: mm
  note: the terry or microfibre loop the brick must catch; input property, not printed
- name: hook_hardness_shore_a
  min: 60
  max: 95
  unit: Shore A
  note: TPU 95A or PETG hooks against a compliant loop pile, as in hook-and-loop tape
- name: pull_off_angle_deg
  min: 0
  max: 90
  unit: deg
  note: proposed sweep; the review's whole class is angle-switched mechanical interlocking
references:
- doi: 10.3389/fnano.2021.667287
  arxiv: null
  title: Bioinspired Smart Materials With Externally-Stimulated Switchable Adhesion
  year: 2021
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- adhere
- lock
- capture
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: pad_microspine (squirrel claw asperity hook lock, independently sprung
  hook cassette) already owns the single-hook lock; this card adds the looped counter-face
  (terry cloth, microfibre loop height), which no existing brick states. MEASURED
  VALUES in this source pair belong to engineered interlockers, not to burdock, and
  they set the design envelope: pestle-loop peeling force switchable from 0.4 to 6.5
  N by changing the angle between the vertical and the loop (Jiao 2018, in the 2021
  review); locking force roughly linear in preload with interlocking-assisted shear
  adhesion 3-40 N/cm^2 for ordered polymer fibre arrays (Pang 2011); Ge/propylene
  core-shell nanowire connector shear adhesion about 163 N/cm^2, shear-to-normal ratio
  about 27 at a preload of 2.8 N/cm^2, a 0.5 x 0.6 cm^2 hand-engaged connector holding
  5 kg (Ko 2009); tilted nanohairs 26 N/cm^2 engaged versus 2.2 N/cm^2 opposed with
  hysteresis about 10 (Jeong 2009). The 2021 review reports no measured burdock hook
  force and no burdock dimensions. FDM VERDICT: nothing in this seed prints a burdock
  or hook-and-loop mimic on a filament printer, so both evidence lists are empty and
  the class must be decided by a bench build. Scales: bio unit taken as the whole
  burr, the source describes a fruit covered in hooks without numerals; printed brick
  is a fingertip hook patch.'
provenance:
  query: bioinspired microhook 3D printing
  seed: h015
  source: openalex
  worker: h015
  batch: 4
---

# Burdock burr hook-loop textile grip

Organism: Arctium (burdock) and Xanthium / Bidens (cocklebur, beggar-ticks), recurved hooks on the fruit bracts of the burr.

Structure. A burr is a spiny fruit whose bracts each end in a stiff, recurved, fish-hook tip, packed densely over the fruit surface and much harder than the hairs it catches. The switchable-adhesion review lists this hook-loop pair as the prototype of mechanically-based switchable adhesion, and the 2026 tribology review figures the fruit surface of Xanthium L. as the model for a hook-spine surface.

Function. Seed dispersal by animals: the hooks latch onto fur and clothing to carry the fruit away, and it is shed again by peeling rather than by breaking. The same geometry became nylon hook-and-loop tape.

Mechanism. Each hook encircles or pierces one loop of the counter-fabric, so load spreads over hundreds of independent single-hook catches. Resistance is strongly directional: shear along the surface keeps the loop riding on the curved shank, while a peel or lift at the hook base lets it walk out, so attachment is strong and release is cheap. In the engineered descendant the hooks are stiff against a soft loop pile, which is exactly the terry-cloth and microfibre case.

Scale: organism 8 to 30 mm; proposed brick 20 to 45 mm.

References:
- Bioinspired Smart Materials With Externally-Stimulated Switchable Adhesion (2021), doi:10.3389/fnano.2021.667287
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. OVERLAP: pad_microspine (squirrel claw asperity hook lock, independently sprung hook cassette) already owns the single-hook lock; this card adds the looped counter-face (terry cloth, microfibre loop height), which no existing brick states. MEASURED VALUES in this source pair belong to engineered interlockers, not to burdock, and they set the design envelope: pestle-loop peeling force switchable from 0.4 to 6.5 N by changing the angle between the vertical and the loop (Jiao 2018, in the 2021 review); locking force roughly linear in preload with interlocking-assisted shear adhesion 3-40 N/cm^2 for ordered polymer fibre arrays (Pang 2011); Ge/propylene core-shell nanowire connector shear adhesion about 163 N/cm^2, shear-to-normal ratio about 27 at a preload of 2.8 N/cm^2, a 0.5 x 0.6 cm^2 hand-engaged connector holding 5 kg (Ko 2009); tilted nanohairs 26 N/cm^2 engaged versus 2.2 N/cm^2 opposed with hysteresis about 10 (Jeong 2009). The 2021 review reports no measured burdock hook force and no burdock dimensions. FDM VERDICT: nothing in this seed prints a burdock or hook-and-loop mimic on a filament printer, so both evidence lists are empty and the class must be decided by a bench build. Scales: bio unit taken as the whole burr, the source describes a fruit covered in hooks without numerals; printed brick is a fingertip hook patch.
