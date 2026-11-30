---
id: blk_claw_anchoring_at_landing_impact
name: Claw anchoring at landing impact
organism: Hippodamia convergens (convergent lady beetle, Coccinellidae), tarsal claws
structure: Tarsal chains ending in paired claws that stand proud of the adhesive setae,
  on a leg that is thrown forward and down at the moment of touchdown after a flight.
function: Stops a flying beetle on a leaf, stem or wall at any inclination within
  the first instants of contact, so the animal does not bounce back off the surface
  it was aiming at.
mechanism: At landing the body's momentum shears the feet across the surface while
  the joints are loaded; a claw that meets an asperity edge, vein or ridge catches
  without any control action, and the continuing load keeps it engaged. Removing the
  claws lowered landing success on every surface type and inclination, including smooth
  ones where setae carry a static load, so impact arrest is a different job from static
  attachment and the claws do it alone. Removing setae also lowered success, but less
  than removing claws.
bio_scale_mm:
- 0.008
- 4.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: hook stand-off proud of the pad
  min: 0.5
  max: 3
  unit: mm
  note: claws must reach past the compliant face; if the pad bottoms first the hooks
    never engage
- name: hook tip radius
  min: 0.25
  max: 0.8
  unit: mm
  note: FDM-limited stand-in for a sub-10 um insect tip
- name: hook pitch
  min: 3
  max: 10
  unit: mm
  note: spacing of the catch array; must be coarser than the target asperity, finer
    than the part
- name: hooks per fingertip element
  min: 6
  max: 24
  unit: count
  note: 'statistical capture: success rises with the number of independent chances
    to catch'
- name: soft root thickness
  min: 2
  max: 6
  unit: mm
  note: TPU backing that survives an impact load instead of transmitting it to the
    joint
- name: hook backward rake
  min: 20
  max: 70
  unit: deg
  note: hooks point away from the approach so landing shear loads them; geometric
    inference from curved claws, not a measured insect value
- name: surface inclination covered
  min: -90
  max: 90
  unit: deg
  note: the source tested the full range of inclines plus different surface types
    and the claw effect held across all of them
references:
- doi: 10.1242/jeb.249823
  arxiv: null
  title: 'Get a grip: evaluating the importance of different beetle tarsal structures
    in landing attachment'
  year: 2025
  resolved: true
tags:
- capture
- lock
- adhere
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_claw_seta_hybrid_tarsal_tip (already names Hippodamia convergens)
  and, on the robot side, blk_hooked_toes_for_dynamic_perch_capture and blk_impact_abducted_squirrel_perch_grasp.
  What is new is the evidence type: a manipulation experiment (claws removed, setae
  removed, control) against a landing-success logistic model, showing claws are the
  load-bearing structure in the dynamic case while setae are not - i.e. a hook array
  can be sized for impact capture without pretending to reproduce setal adhesion.
  Only the abstract was available for this hit; no cryo-SEM dimensions, so bio_scale_mm
  is a surrogate carried from Monochamus alternatus (Voigt 2017, same seed set): 0.008
  mm claw tip width to 4.0 mm tarsal chain length (sum of the four visible tarsomeres),
  and a ladybird''s foot is proportionally shorter than the 20 mm longhorn beetle
  the numbers come from. print_scale_mm 25-90 mm is a hook-studded fingertip or finger
  front face. No FDM or other print evidence in this seed. Surface type had no strong
  effect on landing success, which is a doubt worth testing on a gripper: the outcome
  may be dominated by the animal''s own control rather than the surface.'
provenance:
  query: beetle tarsal claw attachment
  seed: b001
  source: openalex
  worker: b001
  batch: 3
---

# Claw anchoring at landing impact

Organism: Hippodamia convergens (convergent lady beetle, Coccinellidae), tarsal claws.

Structure. Tarsal chains ending in paired claws that stand proud of the adhesive setae, on a leg that is thrown forward and down at the moment of touchdown after a flight.

Function. Stops a flying beetle on a leaf, stem or wall at any inclination within the first instants of contact, so the animal does not bounce back off the surface it was aiming at.

Mechanism. At landing the body's momentum shears the feet across the surface while the joints are loaded; a claw that meets an asperity edge, vein or ridge catches without any control action, and the continuing load keeps it engaged. Removing the claws lowered landing success on every surface type and inclination, including smooth ones where setae carry a static load, so impact arrest is a different job from static attachment and the claws do it alone. Removing setae also lowered success, but less than removing claws.

Scale: organism 0.008 to 4 mm; proposed brick 25 to 90 mm.

References:
- Get a grip: evaluating the importance of different beetle tarsal structures in landing attachment (2025), doi:10.1242/jeb.249823

Notes. Overlaps blk_claw_seta_hybrid_tarsal_tip (already names Hippodamia convergens) and, on the robot side, blk_hooked_toes_for_dynamic_perch_capture and blk_impact_abducted_squirrel_perch_grasp. What is new is the evidence type: a manipulation experiment (claws removed, setae removed, control) against a landing-success logistic model, showing claws are the load-bearing structure in the dynamic case while setae are not - i.e. a hook array can be sized for impact capture without pretending to reproduce setal adhesion. Only the abstract was available for this hit; no cryo-SEM dimensions, so bio_scale_mm is a surrogate carried from Monochamus alternatus (Voigt 2017, same seed set): 0.008 mm claw tip width to 4.0 mm tarsal chain length (sum of the four visible tarsomeres), and a ladybird's foot is proportionally shorter than the 20 mm longhorn beetle the numbers come from. print_scale_mm 25-90 mm is a hook-studded fingertip or finger front face. No FDM or other print evidence in this seed. Surface type had no strong effect on landing success, which is a doubt worth testing on a gripper: the outcome may be dominated by the animal's own control rather than the surface.
