---
id: blk_hook_and_loop_passive_bend_lock
name: Hook-and-loop passive bend lock
organism: None reported in source; commercial hook-and-loop fastener (McMaster 9652K167)
  whose biological archetype is the Arctium (burdock) burr hook on a fibre loop
structure: A loop-face tape band fixed along one side of a soft body, plus a hook
  tape held on a spool and pressed down by an external tip mount with three spring-loaded
  legs, one per tape line. A braided tendon runs on the same side through hard stoppers
  cut from 5 mm tube and taped on at 19 mm length and 19 mm pitch.
function: Locks a chosen bend in place with no air or electricity, and lets a new
  bend be formed distally while every previously locked bend stays locked, so one
  global tendon produces multi-bend shapes on demand; peeling the tape apart resets
  it.
mechanism: Tendon tension shortens the convex side; the hooks impose a strain limit
  on everything proximal to them, so further shortening can only bend the distal unlocked
  segment whose length is set by the mount leg. Engagement is indeterminate (any hook
  finds any loop) and easy to engage but hard to peel, so the engaged patch resists
  the inflated beam's straightening torque as distributed normal and shear load up
  to a pressure threshold the authors model from measured separation stresses.
bio_scale_mm:
- 19.0
- 108.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Three-leg spring-loaded tip mount that applies hook tape onto loop tape, PLA filament,
  Jitosho et al. 2023
other_print_evidence: []
actuation:
- passive
- tendon
- servo
- pneumatic
parameters:
- name: stopper length
  min: 10
  max: 19
  unit: mm
  note: prototype used 19 mm stoppers cut from 5 mm OD tube
- name: stopper pitch
  min: 5
  max: 19
  unit: mm
  note: prototype 19 mm; more and shorter stoppers give a smoother locked curve at
    more build time
- name: contraction ratio
  min: 0.25
  max: 0.5
  unit: '-'
  note: gap/(gap+stopper); 0.5 achievable, and it caps the minimum locked radius of
    curvature
- name: body diameter
  min: 20
  max: 108
  unit: mm
  note: source body is 108 mm; range is what a printed finger or fingertip segment
    would carry
- name: unlocked distal segment length
  min: null
  max: null
  unit: mm
  note: set by tip-mount leg length; source chose it empirically and gives no number
- name: leg torsion spring wrap angle
  min: 270
  max: 270
  unit: deg
  note: keeps leg contact through the full bend range
- name: hook engagement force
  min: null
  max: null
  unit: N
  note: model uses pure normal and shear separation stresses measured by a Salama-type
    criterion; strengths not in the retrieved text
- name: minimum pressure to break a locked bend
  min: null
  max: null
  unit: kPa
  note: reported as a measured curve against bend angle, values beyond the retrieved
    excerpt
references:
- doi: null
  arxiv: '2303.02335'
  title: Passive Shape Locking for Multi-Bend Growing Inflated Beam Robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '2501.01522'
  title: Architected Dual-Network Solvent-free Adhesives for Stretchable Fabrics
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- wrap
- adhere
- reach
confidence: 0.7
status: parked
restricted: false
notes: 'OVERLAP: hook geometry itself is already library ground - blk_burdock_burr_hook_array,
  blk_burdock_burr_hook_on_a_fibre_loop, blk_actively_retractable_setae_friction_gate
  and blk_stiffness_switchable_hooked_skin - and it also touches the batch class ''hooks
  on fabric and foam''. WHAT IT ADDS: a use of hooks as a strain-limit position lock
  rather than as grip friction, the 0.5 contraction-ratio / radius-of-curvature model,
  and a pass-through applicator that engages the hooks with zero power and zero control
  input; also the observation that hook-and-loop increases beam and joint stiffness
  where it is applied. For the cleaning gripper this doubles as a cloth/sponge carrier:
  a loop band on the finger plus printed TPU hooks holds a wipe pad and locks the
  pad segment at the same time. The burdock framing is my own, the paper reports only
  the robot. FDM EVIDENCE IS THE PLA APPLICATOR ONLY - the fastener is bought, so
  an all-printed brick still needs TPU hook rows (that print is the open risk, together
  with loop tape adhesion to TPU; 2501.01522 is cited here as a solvent-free bonding
  alternative to sewing for stretchable fabric seams, and it is not carded separately
  because it prints nothing and has no joint). bio_scale_mm carries reported robot
  scales (19 mm stopper pitch to 108 mm body) because the source gives no organism
  dimension. Fetched full text carried no instructions beyond our wrapper header.'
provenance:
  query: stiffness locking joint
  seed: j010
  source: arxiv
  worker: j010
  batch: 3
---

# Hook-and-loop passive bend lock

Organism: None reported in source; commercial hook-and-loop fastener (McMaster 9652K167) whose biological archetype is the Arctium (burdock) burr hook on a fibre loop.

Structure. A loop-face tape band fixed along one side of a soft body, plus a hook tape held on a spool and pressed down by an external tip mount with three spring-loaded legs, one per tape line. A braided tendon runs on the same side through hard stoppers cut from 5 mm tube and taped on at 19 mm length and 19 mm pitch.

Function. Locks a chosen bend in place with no air or electricity, and lets a new bend be formed distally while every previously locked bend stays locked, so one global tendon produces multi-bend shapes on demand; peeling the tape apart resets it.

Mechanism. Tendon tension shortens the convex side; the hooks impose a strain limit on everything proximal to them, so further shortening can only bend the distal unlocked segment whose length is set by the mount leg. Engagement is indeterminate (any hook finds any loop) and easy to engage but hard to peel, so the engaged patch resists the inflated beam's straightening torque as distributed normal and shear load up to a pressure threshold the authors model from measured separation stresses.

Scale: organism 19 to 108 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Three-leg spring-loaded tip mount that applies hook tape onto loop tape, PLA filament, Jitosho et al. 2023

References:
- Passive Shape Locking for Multi-Bend Growing Inflated Beam Robots (2023), arXiv:2303.02335
- Architected Dual-Network Solvent-free Adhesives for Stretchable Fabrics (2025), arXiv:2501.01522

Notes. OVERLAP: hook geometry itself is already library ground - blk_burdock_burr_hook_array, blk_burdock_burr_hook_on_a_fibre_loop, blk_actively_retractable_setae_friction_gate and blk_stiffness_switchable_hooked_skin - and it also touches the batch class 'hooks on fabric and foam'. WHAT IT ADDS: a use of hooks as a strain-limit position lock rather than as grip friction, the 0.5 contraction-ratio / radius-of-curvature model, and a pass-through applicator that engages the hooks with zero power and zero control input; also the observation that hook-and-loop increases beam and joint stiffness where it is applied. For the cleaning gripper this doubles as a cloth/sponge carrier: a loop band on the finger plus printed TPU hooks holds a wipe pad and locks the pad segment at the same time. The burdock framing is my own, the paper reports only the robot. FDM EVIDENCE IS THE PLA APPLICATOR ONLY - the fastener is bought, so an all-printed brick still needs TPU hook rows (that print is the open risk, together with loop tape adhesion to TPU; 2501.01522 is cited here as a solvent-free bonding alternative to sewing for stretchable fabric seams, and it is not carded separately because it prints nothing and has no joint). bio_scale_mm carries reported robot scales (19 mm stopper pitch to 108 mm body) because the source gives no organism dimension. Fetched full text carried no instructions beyond our wrapper header.
