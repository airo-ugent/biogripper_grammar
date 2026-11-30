---
id: blk_tilt_and_pivot_gap_entry_blade
name: Tilt-and-pivot gap entry blade
organism: none surveyed (engineered two-effector geometry for picking a plate off
  a hard surface)
structure: A thin flat blade finger whose corner vertices are used as contact points,
  paired with a support finger that rests on the surface along its bottom edge and
  hooks the far edge of the object; the two are rigid bodies with no internal mobility.
function: It gets a finger into the vanishingly small gap between a large thin rigid
  plate and the table it lies on, for plates too big for a parallel jaw to close across,
  and ends in a pinch grasp of the two faces.
mechanism: The blade lifts one edge of the plate while the support finger and the
  surface act as a fulcrum, tilting the plate open by a few degrees. The gripper then
  pivots as a rigid body about the blade-to-object contact rather than sliding across
  it, so no relative sliding has to be sustained at the contact and the blade's far
  corner is carried into the opening. Releasing the tilt drops the plate back onto
  the inserted blade and closing the fingers pinches it.
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- 'Rigid rectangular effectors used in the tilt-and-pivot trials, 3D-printed prototypes
  shown for Effector #1, process not stated, Seo 2025'
actuation:
- host_jaw
- servo
- passive
parameters:
- name: psi_obj_deg
  min: 10
  max: 90
  unit: deg
  note: 'source: 10 deg in the worked feasible configuration, and the plan requires
    psi_obj < 90 deg so the blade clears the ground'
- name: psi_eff2_deg
  min: 10
  max: 90
  unit: deg
  note: 'source: support-finger angle to the ground, constrained to psi_obj < psi_eff2
    < 90 deg so the object stays trapped between finger and surface'
- name: euler_alpha_deg
  min: 0
  max: 90
  unit: deg
  note: 'source: YXZ Euler angle of the blade, |alpha| < pi/2, 20 deg in the example'
- name: euler_beta_deg
  min: -90
  max: 0
  unit: deg
  note: 'source: |beta| < pi/2, -50 deg in the example; beta near -90 deg approaches
    gimbal lock and is used deliberately there to fold the alpha and gamma axes together'
- name: euler_gamma_deg
  min: -90
  max: 0
  unit: deg
  note: 'source: |gamma| < pi/2, -60 deg in the example, with |alpha| < |gamma| so
    the blade axis swings the entry vertex inside the object''s solid of revolution'
- name: blade_thickness_mm
  min: 1.5
  max: 4
  unit: mm
  note: proposed; must pass into the gap opened by the tilt, not reported in the excerpt
- name: blade_finger_length_mm
  min: 45
  max: 90
  unit: mm
  note: proposed from the gripper scale used in the photographs; not tabulated in
    the excerpt
references:
- doi: 10.3390/s25206496
  arxiv: null
  title: A Dexterous Reorientation Strategy for Precision Picking of Large Thin Objects
  year: 2025
  resolved: true
tags:
- reach
- grasp
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Part motion strategy, part brick: the printable content is the thin blade
  corner plus the ground-registering support pad, the planning is the arm''s. Overlap
  with blk_substrate_anvil_wedge_grasp_of_limp (a substrate acting as anvil for a
  wedge grasp) and blk_human_fingertip_scoop_under_wedge in brick tip_nail_scoop;
  this card''s distinct claim is the no-slip pivot about an existing contact, which
  is why the blade can enter a gap it cannot physically wedge. Confidence is mid because
  the mechanism needs wrist force-torque sensing and a compliant search to find the
  pivot contact, per the source''s experimental section. Angles alpha, beta, gamma
  are the source''s own example values, the first full-text numbers this seed produced.
  The 2020 ICRA predecessor cited inside the paper (Tong, He, Kim, Ng, Xu, Seo, pp.
  9932-9938) has no DOI in the text I read, so it is not in references. print_scale_mm
  is the blade finger I would print; bio_scale_mm repeats it since no organism is
  involved.'
provenance:
  query: bin picking gripper narrow gap slender fingers
  seed: c023
  source: s2
  worker: c023
  batch: 2
---

# Tilt-and-pivot gap entry blade

Organism: none surveyed (engineered two-effector geometry for picking a plate off a hard surface).

Structure. A thin flat blade finger whose corner vertices are used as contact points, paired with a support finger that rests on the surface along its bottom edge and hooks the far edge of the object; the two are rigid bodies with no internal mobility.

Function. It gets a finger into the vanishingly small gap between a large thin rigid plate and the table it lies on, for plates too big for a parallel jaw to close across, and ends in a pinch grasp of the two faces.

Mechanism. The blade lifts one edge of the plate while the support finger and the surface act as a fulcrum, tilting the plate open by a few degrees. The gripper then pivots as a rigid body about the blade-to-object contact rather than sliding across it, so no relative sliding has to be sustained at the contact and the blade's far corner is carried into the opening. Releasing the tilt drops the plate back onto the inserted blade and closing the fingers pinches it.

Scale: organism 50 to 90 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- Rigid rectangular effectors used in the tilt-and-pivot trials, 3D-printed prototypes shown for Effector #1, process not stated, Seo 2025

References:
- A Dexterous Reorientation Strategy for Precision Picking of Large Thin Objects (2025), doi:10.3390/s25206496

Notes. Part motion strategy, part brick: the printable content is the thin blade corner plus the ground-registering support pad, the planning is the arm's. Overlap with blk_substrate_anvil_wedge_grasp_of_limp (a substrate acting as anvil for a wedge grasp) and blk_human_fingertip_scoop_under_wedge in brick tip_nail_scoop; this card's distinct claim is the no-slip pivot about an existing contact, which is why the blade can enter a gap it cannot physically wedge. Confidence is mid because the mechanism needs wrist force-torque sensing and a compliant search to find the pivot contact, per the source's experimental section. Angles alpha, beta, gamma are the source's own example values, the first full-text numbers this seed produced. The 2020 ICRA predecessor cited inside the paper (Tong, He, Kim, Ng, Xu, Seo, pp. 9932-9938) has no DOI in the text I read, so it is not in references. print_scale_mm is the blade finger I would print; bio_scale_mm repeats it since no organism is involved.
