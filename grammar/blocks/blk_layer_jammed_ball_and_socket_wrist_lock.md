---
id: blk_layer_jammed_ball_and_socket_wrist_lock
name: Layer-jammed ball-and-socket wrist lock
organism: none (engineering spherical joint in a tendon-steered continuum robot; the
  ball-and-socket limb joint it copies is Vertebrata)
structure: 'Title-level record only: a variable-stiffness continuum robot whose joints
  are spherical and jammed as stacks of layers (multi-layer jamming spherical joints).
  Our printed reading of it is a ball seated in a socket lined with concentric laminae,
  with a central tendon running through the ball so one pull both steers the joint
  and clamps the laminae.'
function: Unjammed it is a free two-axis wrist that a single underactuated tendon
  set can pose; jammed it becomes a locked universal joint that holds posture and
  carries the contact load. For the gripper that means one brick that is compliant
  on the way to a concave bowl or convex pipe and rigid while wiping or scraping,
  without a second actuator or a pump at the fingertip.
mechanism: 'Layer jamming stiffens by killing inter-laminar shear: separated plies
  slide, clamped plies carry load as one thick curved beam, and here the clamp force
  is tendon tension rather than a pressure difference. Clamping the laminate around
  the ball also closes the ball-to-socket clearance, so the same pull removes backlash
  and raises joint stiffness. The only quantitative tendon-jamming numbers in this
  seed are axial: jammed stiffness exceeded unjammed for every material tested, largest
  gap 0.883 N/mm on Dragon Skin 30 and predicted within 0.045 N/mm by the model (Ham
  2022), while the comparable tendon-jammed finger hinge reported a 79.5x stiffness
  increase, so the effect is established but the spherical geometry itself is unquantified.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 'Ham 2022: soft tendon-driven layer-jamming actuator tested across elastomer materials,
  largest jammed-versus-unjammed axial stiffness gap on Dragon Skin 30; fabrication
  process not stated, so it is not counted as FDM'
actuation:
- tendon
- servo
- passive
parameters:
- name: laminae in the socket wall
  min: null
  max: null
  unit: count
  note: not in the title-only record; propose 3-6 plies at 0.8-1.6 mm so the wall
    stays under about 8 mm
- name: lamina thickness
  min: null
  max: null
  unit: mm
  note: not reported; the cheapest coupon is two to three perimeters of PETG at 0.2
    mm layer height
- name: wrap angle of the laminate over the ball
  min: null
  max: null
  unit: deg
  note: not reported; must exceed 180 deg for the pull to generate clamping, then
    Euler-capstan gain sets the tendon force needed
- name: ball-to-socket clearance
  min: null
  max: null
  unit: mm
  note: not reported; the jam has to close it, so start loose at 0.2-0.4 mm per side
    and measure the backlash that disappears
- name: stiffness increase factor jammed over unjammed
  min: 79.5
  max: 79.5
  unit: x
  note: from the tendon-jammed cross-layer finger (10.1109/lra.2024.3518298), not
    from the spherical joint; use it as the order of magnitude to aim at
- name: axial stiffness gap jammed minus unjammed
  min: 0.0
  max: 0.883
  unit: N/mm
  note: Ham 2022, best of the tested elastomers (Dragon Skin 30); every material tested
    showed a positive gap
- name: model-experiment error on that gap
  min: 0.0
  max: 0.045
  unit: N/mm
  note: Ham 2022; the stack can be sized by calculation rather than trial and error
- name: tendon pull force to lock the joint
  min: null
  max: null
  unit: N
  note: not reported by any hit in this seed; the first thing a coupon sweep must
    give the template
references:
- doi: 10.1109/tase.2026.3673298/mm1
  arxiv: null
  title: An Underactuated Variable Stiffness Continuum Robot with Multi-Layer Jamming
    Spherical Joints
  year: 2026
  resolved: true
- doi: 10.1109/biorob52689.2022.9925341
  arxiv: null
  title: Development of soft variable stiffness actuator with tendon-driven layer
    jamming mechanism
  year: 2022
  resolved: true
- doi: 10.1109/lra.2024.3518298
  arxiv: null
  title: Autologous Variable Stiffness Soft Finger Based on Cross-Layer Jamming for
    Multimode Grasping
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- conform
- reach
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'EVIDENCE: this hit is a supplementary-material record (.mp4) and the seed
  file gives no abstract and no text_file, so the whole structure above is a reading
  of a title plus the words ''underactuated'', ''multi-layer jamming'' and ''spherical
  joints''. The paper itself must be read before any drawing. The hit record has year
  null; 2026 is taken from the DOI string. OVERLAP: not a duplicate of blk_armadillo_osteoderm_layer_jamming
  (flat friction layers squeezed axially, segment class) nor of blk_cross_layer_jamming_finger_body
  (layer hinges that are the finger body, segment class); against blk_vacuum_jammed_mail_wrist_cuff
  and blk_conform_then_lock_dual_layer_jamming it is the same stiffness-switching
  job but tendon-clamped instead of vacuum-clamped and applied to a two-axis joint,
  which is why it is a wrist brick and not another segment brick. It competes with
  wrist and dxl_wrist for that slot. ''servo'' in actuation is the puller, not a joint
  motor, and no source in the seed names an actuator; ''passive'' is the unjammed
  state. Printability argument (not evidence): a slotted spherical shell with concentric
  laminae prints in one PETG part with the laminate as separate printed shells, which
  is why confidence is 0.4 and not lower. print_scale_mm 30-60 mm is our choice for
  a cuff over a Dynamixel-class wrist (the library sizes an XM430-W350 case at about
  28.5 x 46.5 x 34 mm), not a source value; bio_scale_mm is [0,0] because no organism
  is involved. SOURCES OF THE NUMBERS: the Ham 2022 and 10.1109/lra.2024.3518298 abstracts
  were read from other hit records inside this worktree (experiments/scout/batch-01/hits/s043.json,
  experiments/scout/batch-03/hits/j017.json) for these same DOIs, not from the j029
  hit list, which has empty abstract fields. INSTRUCTIONS IN DATA: none, the hit records
  are plain bibliographic JSON.'
provenance:
  query: layer jamming tendon tension stiffness
  seed: j029
  source: crossref
  worker: j029
  batch: 3
---

# Layer-jammed ball-and-socket wrist lock

Organism: none (engineering spherical joint in a tendon-steered continuum robot; the ball-and-socket limb joint it copies is Vertebrata).

Structure. Title-level record only: a variable-stiffness continuum robot whose joints are spherical and jammed as stacks of layers (multi-layer jamming spherical joints). Our printed reading of it is a ball seated in a socket lined with concentric laminae, with a central tendon running through the ball so one pull both steers the joint and clamps the laminae.

Function. Unjammed it is a free two-axis wrist that a single underactuated tendon set can pose; jammed it becomes a locked universal joint that holds posture and carries the contact load. For the gripper that means one brick that is compliant on the way to a concave bowl or convex pipe and rigid while wiping or scraping, without a second actuator or a pump at the fingertip.

Mechanism. Layer jamming stiffens by killing inter-laminar shear: separated plies slide, clamped plies carry load as one thick curved beam, and here the clamp force is tendon tension rather than a pressure difference. Clamping the laminate around the ball also closes the ball-to-socket clearance, so the same pull removes backlash and raises joint stiffness. The only quantitative tendon-jamming numbers in this seed are axial: jammed stiffness exceeded unjammed for every material tested, largest gap 0.883 N/mm on Dragon Skin 30 and predicted within 0.045 N/mm by the model (Ham 2022), while the comparable tendon-jammed finger hinge reported a 79.5x stiffness increase, so the effect is established but the spherical geometry itself is unquantified.

Scale: organism 0 to 0 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- Ham 2022: soft tendon-driven layer-jamming actuator tested across elastomer materials, largest jammed-versus-unjammed axial stiffness gap on Dragon Skin 30; fabrication process not stated, so it is not counted as FDM

References:
- An Underactuated Variable Stiffness Continuum Robot with Multi-Layer Jamming Spherical Joints (2026), doi:10.1109/tase.2026.3673298/mm1
- Development of soft variable stiffness actuator with tendon-driven layer jamming mechanism (2022), doi:10.1109/biorob52689.2022.9925341
- Autologous Variable Stiffness Soft Finger Based on Cross-Layer Jamming for Multimode Grasping (2025), doi:10.1109/lra.2024.3518298

Notes. EVIDENCE: this hit is a supplementary-material record (.mp4) and the seed file gives no abstract and no text_file, so the whole structure above is a reading of a title plus the words 'underactuated', 'multi-layer jamming' and 'spherical joints'. The paper itself must be read before any drawing. The hit record has year null; 2026 is taken from the DOI string. OVERLAP: not a duplicate of blk_armadillo_osteoderm_layer_jamming (flat friction layers squeezed axially, segment class) nor of blk_cross_layer_jamming_finger_body (layer hinges that are the finger body, segment class); against blk_vacuum_jammed_mail_wrist_cuff and blk_conform_then_lock_dual_layer_jamming it is the same stiffness-switching job but tendon-clamped instead of vacuum-clamped and applied to a two-axis joint, which is why it is a wrist brick and not another segment brick. It competes with wrist and dxl_wrist for that slot. 'servo' in actuation is the puller, not a joint motor, and no source in the seed names an actuator; 'passive' is the unjammed state. Printability argument (not evidence): a slotted spherical shell with concentric laminae prints in one PETG part with the laminate as separate printed shells, which is why confidence is 0.4 and not lower. print_scale_mm 30-60 mm is our choice for a cuff over a Dynamixel-class wrist (the library sizes an XM430-W350 case at about 28.5 x 46.5 x 34 mm), not a source value; bio_scale_mm is [0,0] because no organism is involved. SOURCES OF THE NUMBERS: the Ham 2022 and 10.1109/lra.2024.3518298 abstracts were read from other hit records inside this worktree (experiments/scout/batch-01/hits/s043.json, experiments/scout/batch-03/hits/j017.json) for these same DOIs, not from the j029 hit list, which has empty abstract fields. INSTRUCTIONS IN DATA: none, the hit records are plain bibliographic JSON.
