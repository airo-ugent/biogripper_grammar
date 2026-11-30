---
id: blk_normal_soft_shear_stiff_wiping_mount
name: Normal-soft shear-stiff wiping mount
organism: None reported (compliant wiping executed by arms; all four sources are control
  papers)
structure: 'A short elastic stack between the arm flange and the wiping face that
  is soft along the surface normal and stiff in the plane of the face, so the tool
  finds the surface height itself. Reported alternatives in these sources are not
  structures at all but control layers: admittance, impedance, or hybrid force-position
  blending under a position command.'
function: It holds a wiping pad in contact at a chosen normal load while the arm commands
  only position, and it absorbs table height error, a rim, or a corner fillet without
  spiking the contact force, so a wiping brick can be used on a cobot with no wrist
  force-torque sensor.
mechanism: Wiping is a geometric constraint whose reaction wrench is normal to the
  plane, so if the mount is soft in that one direction the constraint is met by geometry
  and only the in-plane stroke needs actuation. Where the interface was left stiff,
  position-only control is reported to struggle with the contact and the needed force
  is realised either as steady-state tracking error, which generalises poorly as the
  payload changes, or as an explicitly commanded normal force. One source held a circular
  wipe on a rigid surface by constraining the vertical position and the two roll directions
  with no force-torque feedback in the loop at all, so the soft direction is the only
  one a printed mount must get right.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: normal travel of the mount
  min: 1
  max: 10
  unit: mm
  note: proposed; must exceed the surface height error plus any step at a corner fillet
- name: normal-to-in-plane stiffness ratio
  min: 10
  max: 100
  unit: ratio
  note: proposed anisotropy; soft along the normal so the tool finds the plane, stiff
    in shear so the stroke does not wash out
- name: soft layer thickness
  min: 3
  max: 15
  unit: mm
  note: proposed; the compliant element of a monolithic TPU print
- name: tilt (roll and pitch) freedom
  min: 0
  max: 4
  unit: deg
  note: proposed; the wiping experiment constrained the two roll directions rather
    than letting them float, so tilt should be commanded or stopped, not free
- name: commanded normal force
  min: null
  max: null
  unit: N
  note: not reported legibly; arXiv:2210.10865 states only that the normal force must
    satisfy hardware requirements, and every numeric force in arXiv:1707.00484 was
    stripped with its equations
- name: in-plane shear stiffness
  min: null
  max: null
  unit: N/mm
  note: not reported; the parameter that decides whether the pad slips or drags debris
references:
- doi: null
  arxiv: '1707.00484'
  title: A Projected Inverse Dynamics Approach for Dual-arm Cartesian Impedance Control
  year: 2017
  resolved: true
- doi: null
  arxiv: '2210.10865'
  title: Robotic Table Wiping via Reinforcement Learning and Whole-body Trajectory
    Optimization
  year: 2022
  resolved: true
- doi: null
  arxiv: '2511.14756'
  title: 'HMC: Learning Heterogeneous Meta-Control for Contact-Rich Loco-Manipulation'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2606.10818'
  title: 'IMPACT: Learning Internal-Model Predictive Control for Forceful Robotic
    Manipulation'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2409.20514'
  title: 'Opt2Skill: Imitating Dynamically-feasible Whole-Body Trajectories for Versatile
    Humanoid Loco-Manipulation'
  year: 2024
  resolved: true
tags:
- wipe
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'MERGE CANDIDATE, not a new shape: this duplicates the function of the parked
  brick blk_shear_loaded_elastomer_pad_rcc_mount (shear-loaded elastomer pads, plus
  or minus 6 mm and plus or minus 4 deg, no organism, its own print_scale_mm proposal
  of 45-90 mm). I kept its 45-90 mm envelope so a curator can compare the two cards
  directly. I did not re-cite that card''s source because I did not see its abstract
  in this session, only the library entry, and it is not in my references. What this
  card adds is the evidence that the anisotropy is load-bearing for the wiping family:
  purely positional controllers struggle with contacts and compliant table wiping
  (arXiv:2511.14756, over 50 percent relative improvement once force-aware control
  is blended in); forceful wiping is normally done with a wrist force-torque or tactile
  sensor, and getting it from steady-state tracking error generalises poorly across
  loads (arXiv:2606.10818); torque-informed references improve contact-force tracking
  in wiping (arXiv:2409.20514); and none of that was needed at all when the normal
  position and the two rolls were held as constraints with no force feedback (arXiv:1707.00484).
  Read together, a printed TPU mount that is soft only along the face normal is the
  cheapest way to make every wiping brick in this seed usable on a position-controlled
  cobot. CAVEATS: no source printed a wiping mount, so both evidence lists are empty
  and every bound is my proposal; and the known risk from the parked card still applies,
  that layer-bonded printed TPU in shear does not match moulded elastomer.'
provenance:
  query: wiping table
  seed: c006
  source: arxiv
  worker: c006
  batch: 2
---

# Normal-soft shear-stiff wiping mount

Organism: None reported (compliant wiping executed by arms; all four sources are control papers).

Structure. A short elastic stack between the arm flange and the wiping face that is soft along the surface normal and stiff in the plane of the face, so the tool finds the surface height itself. Reported alternatives in these sources are not structures at all but control layers: admittance, impedance, or hybrid force-position blending under a position command.

Function. It holds a wiping pad in contact at a chosen normal load while the arm commands only position, and it absorbs table height error, a rim, or a corner fillet without spiking the contact force, so a wiping brick can be used on a cobot with no wrist force-torque sensor.

Mechanism. Wiping is a geometric constraint whose reaction wrench is normal to the plane, so if the mount is soft in that one direction the constraint is met by geometry and only the in-plane stroke needs actuation. Where the interface was left stiff, position-only control is reported to struggle with the contact and the needed force is realised either as steady-state tracking error, which generalises poorly as the payload changes, or as an explicitly commanded normal force. One source held a circular wipe on a rigid surface by constraining the vertical position and the two roll directions with no force-torque feedback in the loop at all, so the soft direction is the only one a printed mount must get right.

Scale: organism 0 to 0 mm; proposed brick 45 to 90 mm.

References:
- A Projected Inverse Dynamics Approach for Dual-arm Cartesian Impedance Control (2017), arXiv:1707.00484
- Robotic Table Wiping via Reinforcement Learning and Whole-body Trajectory Optimization (2022), arXiv:2210.10865
- HMC: Learning Heterogeneous Meta-Control for Contact-Rich Loco-Manipulation (2025), arXiv:2511.14756
- IMPACT: Learning Internal-Model Predictive Control for Forceful Robotic Manipulation (2026), arXiv:2606.10818
- Opt2Skill: Imitating Dynamically-feasible Whole-Body Trajectories for Versatile Humanoid Loco-Manipulation (2024), arXiv:2409.20514

Notes. MERGE CANDIDATE, not a new shape: this duplicates the function of the parked brick blk_shear_loaded_elastomer_pad_rcc_mount (shear-loaded elastomer pads, plus or minus 6 mm and plus or minus 4 deg, no organism, its own print_scale_mm proposal of 45-90 mm). I kept its 45-90 mm envelope so a curator can compare the two cards directly. I did not re-cite that card's source because I did not see its abstract in this session, only the library entry, and it is not in my references. What this card adds is the evidence that the anisotropy is load-bearing for the wiping family: purely positional controllers struggle with contacts and compliant table wiping (arXiv:2511.14756, over 50 percent relative improvement once force-aware control is blended in); forceful wiping is normally done with a wrist force-torque or tactile sensor, and getting it from steady-state tracking error generalises poorly across loads (arXiv:2606.10818); torque-informed references improve contact-force tracking in wiping (arXiv:2409.20514); and none of that was needed at all when the normal position and the two rolls were held as constraints with no force feedback (arXiv:1707.00484). Read together, a printed TPU mount that is soft only along the face normal is the cheapest way to make every wiping brick in this seed usable on a position-controlled cobot. CAVEATS: no source printed a wiping mount, so both evidence lists are empty and every bound is my proposal; and the known risk from the parked card still applies, that layer-bonded printed TPU in shear does not match moulded elastomer.
