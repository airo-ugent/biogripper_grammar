---
id: blk_twist_stiff_bend_soft_torque_conduit
name: Twist-stiff bend-soft torque conduit
organism: None reported (soft manipulator body carrying continuous torque; the octopus-arm
  helical-fibre analogue is already in the library)
structure: A flexible body with the motor at one end and the tool at the other, built
  from extensible constant-velocity couplings so a twist applied at the base reaches
  the tool while the body still bends freely in contact. A bristle head is mounted
  at its output and a ballast mass hangs at the tip.
function: It lets a compliant, human-safe arm deliver the sustained torque a spinning
  brush demands, which soft arms normally cannot. Bend compliance absorbs the scrubbing
  normal force, so the contact load goes into the surface instead of deflecting the
  tool off its path.
mechanism: Torsional stiffness is made much larger than flexural stiffness, so input
  rotation becomes brush spin rather than wind-up along the body. Keeping the brush
  axis concentric with the torque path leaves the body loaded in torsion alone, and
  any radial offset of the patch adds bending that the low flexural stiffness cannot
  resist, which is why the head is counter-rotated. After the elasticity under load
  is learned, the tip tracks a scrubbing circle to about 7 mm mean error, roughly
  1 percent of the body length.
bio_scale_mm:
- 700.0
- 720.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: conduit length
  min: 700
  max: 720
  unit: mm
  note: 'derived from the paper''s own normalisation: a 7.00 mm mean error equals
    0.98% of the arm length'
- name: tip positional error under scrubbing load
  min: 7.0
  max: 7.0
  unit: mm
  note: with the load-compensated model; the earlier model without elasticity tracked
    a smaller circle
- name: transmitted normal force
  min: 1.0
  max: 8.5
  unit: N
  note: force range the conduit held while spinning the brush
- name: torsional-to-flexural stiffness ratio
  min: null
  max: null
  unit: dimensionless
  note: stated qualitatively as a high twist-to-bend ratio; no number in the text
- name: offset of the brush axis from the torque axis
  min: 0
  max: null
  unit: mm
  note: zero keeps the moments concentric and the body in pure torsion; the source
    gives no tolerance, only the failure mode when offset grows
- name: tip ballast relative to body weight
  min: null
  max: null
  unit: dimensionless
  note: the model assumes the brush is heavier than the body and treats it as a point
    load; both weights sit in blanked inline values
references:
- doi: null
  arxiv: '2507.06053'
  title: 'SCCRUB: Surface Cleaning Compliant Robot Utilizing Bristles'
  year: 2025
  resolved: true
tags:
- stiffen
- clean
- brush
confidence: 0.45
status: verified
restricted: false
notes: 'Declared overlap: blk_counter_handed_helical_torsion_layer (Octopus rubescens)
  already owns the biological grounding for a torsion-stiff, bend-soft wall, and blk_bend_and_shorten_cable_joint_column
  covers the related column idea. What this card adds is an operating demonstration
  rather than new biology or new print evidence: continuous torque through a compliant
  body while pressing 1-8.5 N into a plate and a toilet seat, plus the concentric-loading
  requirement that dictates where a brush head may sit relative to the torque axis.
  No print evidence is claimed for the conduit itself; its fabrication is in the authors''
  prior arm that this hit cites but that I could not fetch, and the extracted text
  gives no material for it. Confidence is low because the source device is a 700 mm-class
  whole arm, so a 5-150 mm gripper brick has to inherit the property from a short
  helical-ply TPU column instead; the print_scale_mm range is my proposal for that
  segment, not a size from the paper. The 700-720 mm range in bio_scale_mm is likewise
  back-calculated, not reported.'
provenance:
  query: toilet cleaning robot
  seed: r094
  source: arxiv
  worker: r094
  batch: 2
---

# Twist-stiff bend-soft torque conduit

Organism: None reported (soft manipulator body carrying continuous torque; the octopus-arm helical-fibre analogue is already in the library).

Structure. A flexible body with the motor at one end and the tool at the other, built from extensible constant-velocity couplings so a twist applied at the base reaches the tool while the body still bends freely in contact. A bristle head is mounted at its output and a ballast mass hangs at the tip.

Function. It lets a compliant, human-safe arm deliver the sustained torque a spinning brush demands, which soft arms normally cannot. Bend compliance absorbs the scrubbing normal force, so the contact load goes into the surface instead of deflecting the tool off its path.

Mechanism. Torsional stiffness is made much larger than flexural stiffness, so input rotation becomes brush spin rather than wind-up along the body. Keeping the brush axis concentric with the torque path leaves the body loaded in torsion alone, and any radial offset of the patch adds bending that the low flexural stiffness cannot resist, which is why the head is counter-rotated. After the elasticity under load is learned, the tip tracks a scrubbing circle to about 7 mm mean error, roughly 1 percent of the body length.

Scale: organism 700 to 720 mm; proposed brick 40 to 150 mm.

References:
- SCCRUB: Surface Cleaning Compliant Robot Utilizing Bristles (2025), arXiv:2507.06053

Notes. Declared overlap: blk_counter_handed_helical_torsion_layer (Octopus rubescens) already owns the biological grounding for a torsion-stiff, bend-soft wall, and blk_bend_and_shorten_cable_joint_column covers the related column idea. What this card adds is an operating demonstration rather than new biology or new print evidence: continuous torque through a compliant body while pressing 1-8.5 N into a plate and a toilet seat, plus the concentric-loading requirement that dictates where a brush head may sit relative to the torque axis. No print evidence is claimed for the conduit itself; its fabrication is in the authors' prior arm that this hit cites but that I could not fetch, and the extracted text gives no material for it. Confidence is low because the source device is a 700 mm-class whole arm, so a 5-150 mm gripper brick has to inherit the property from a short helical-ply TPU column instead; the print_scale_mm range is my proposal for that segment, not a size from the paper. The 700-720 mm range in bio_scale_mm is likewise back-calculated, not reported.
