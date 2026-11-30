---
id: blk_tendon_fingers_that_encircle_a_limb
name: Tendon fingers that encircle a limb
organism: 'None (engineered: SkinGrip soft bathing end effector)'
structure: Two flat, tendon-embedded TPU soft fingers set opposite each other so that
  tensioning each tendon curls it into a circular arc around a cylinder. The fingers
  bolt to a 3D-printed PLA holder carrying the tendon spool and pulley, and their
  inner face carries a shape-memory foam layer over which a washcloth is wrapped;
  the whole tool is small enough to close around an adult arm or lower leg.
function: It cleans the whole circumference of a limb in one pass instead of only
  the top surface, pressing cloth and foam against skin while the arm of the mobile
  manipulator strokes along the limb. In a study with 12 participants and 96 bathing
  trials it reported 88.8% cleaning effectiveness on arms and 81.4% on legs, well
  above a rigid flat PLA tool used as the baseline.
mechanism: Pulling the embedded tendon bends the finger as a constant-curvature arc,
  and the paper sizes the curvature to the limb radius with a circular-arc model,
  so the shell conforms to the concave surface rather than point-loading it. Compliance
  comes from the elastomeric wall itself plus the foam interlayer, which keeps pressure
  low while enlarging contact area; further tension then compresses the tissue until
  the signal from the embedded electrodes saturates, which is how the controller distinguishes
  first contact from tight contact. Wrapping both fingers around the cylinder converts
  the servos' rotation into a held hoop load with no separate closing joint.
bio_scale_mm:
- 50.0
- 120.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- TPU tendon-driven soft fingers, Raise3D E2 filament printer, Liu et al. 2024
- PLA rigid holder, tendon spool and pulley for the same fingers, Raise3D E2 filament
  printer, Liu et al. 2024
- PLA rigid flat baseline end effector, Raise3D E2 filament printer, Liu et al. 2024
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: servos
  min: 2
  max: 2
  unit: count
  note: Dynamixel XM430-W350-T, one per finger, pulling the embedded tendon from a
    printed PLA spool and pulley in a printed holder
- name: wrap-target diameter
  min: 50
  max: 120
  unit: mm
  note: adult arm and lower leg wrapped in the trials; the source sizes itself from
    anthropometric data but every numeral in that sentence was stripped by the fetched
    HTML, so this span is inferred from the study population, not copied
- name: finger shell length
  min: 60
  max: 150
  unit: mm
  note: proposed brick range; must cover roughly half the wrap-target circumference,
    which also spans the 250 mL bottle and 90 mm petri dish targets
- name: finger wall thickness
  min: null
  max: null
  unit: mm
  note: source optimised thickness for flexibility without discomfort; numeral lost
    in extraction
- name: finger width
  min: null
  max: null
  unit: mm
  note: source optimised width to trade skin friction against contact area; numeral
    lost in extraction
- name: bent curvature model
  min: null
  max: null
  unit: 1/mm
  note: constant circular-arc curvature matched to the target radius, from the model
    the authors cite
- name: stroke speed along the surface
  min: 40
  max: 40
  unit: mm/s
  note: constant end-effector velocity used while wrapping and cleaning
- name: media stack
  min: 3
  max: 3
  unit: layers
  note: TPU shell, shape-memory foam, washcloth outer wrap
references:
- doi: null
  arxiv: '2405.02772'
  title: 'SkinGrip: An Adaptive Soft Robotic Manipulator with Capacitive Sensing for
    Whole-Limb Bed Bathing Assistance'
  year: 2024
  resolved: true
tags:
- wrap
- conform
- wipe
- clean
confidence: 0.8
status: merged
restricted: false
notes: 'Purely engineered card (organism none), which the batch-02 brief allows; no
  biological analogy is invented. Overlaps blk_log_spiral_curvature_propagation_wrap,
  blk_bifurcated_tendon_wrap_cascade and blk_v_cleft_circumvertical_grasp_wrap on
  the wrap idea, and blk_slip_on_soft_fingertip_sleeve on the media mount, but adds
  what those lack for this batch''s gaps: an FDM TPU finger plus PLA spool/pulley/holder
  build with the servo model named (2x Dynamixel XM430-W350-T), i.e. a servo-integration
  and TPU-compliant-element reference at the same time, and a demonstration that a
  wrapping soft tool beats a flat tool on a concave cylindrical target. Print scale
  chosen from the task set (largest wrap target about 70-80 mm bottle diameter) rather
  than the paper, because the paper''s own gripper diameter, width and thickness numerals
  were blanked by the HTML extraction. TPU grade and Shore hardness are not stated.
  Washcloth and shape-memory foam are bought, not printed. Fetched text carried no
  instructions.'
provenance:
  query: cleaning manipulator
  seed: r144
  source: arxiv
  worker: r144
  batch: 2
---

# Tendon fingers that encircle a limb

Organism: None (engineered: SkinGrip soft bathing end effector).

Structure. Two flat, tendon-embedded TPU soft fingers set opposite each other so that tensioning each tendon curls it into a circular arc around a cylinder. The fingers bolt to a 3D-printed PLA holder carrying the tendon spool and pulley, and their inner face carries a shape-memory foam layer over which a washcloth is wrapped; the whole tool is small enough to close around an adult arm or lower leg.

Function. It cleans the whole circumference of a limb in one pass instead of only the top surface, pressing cloth and foam against skin while the arm of the mobile manipulator strokes along the limb. In a study with 12 participants and 96 bathing trials it reported 88.8% cleaning effectiveness on arms and 81.4% on legs, well above a rigid flat PLA tool used as the baseline.

Mechanism. Pulling the embedded tendon bends the finger as a constant-curvature arc, and the paper sizes the curvature to the limb radius with a circular-arc model, so the shell conforms to the concave surface rather than point-loading it. Compliance comes from the elastomeric wall itself plus the foam interlayer, which keeps pressure low while enlarging contact area; further tension then compresses the tissue until the signal from the embedded electrodes saturates, which is how the controller distinguishes first contact from tight contact. Wrapping both fingers around the cylinder converts the servos' rotation into a held hoop load with no separate closing joint.

Scale: organism 50 to 120 mm; proposed brick 60 to 150 mm.

FDM evidence:
- TPU tendon-driven soft fingers, Raise3D E2 filament printer, Liu et al. 2024
- PLA rigid holder, tendon spool and pulley for the same fingers, Raise3D E2 filament printer, Liu et al. 2024
- PLA rigid flat baseline end effector, Raise3D E2 filament printer, Liu et al. 2024

References:
- SkinGrip: An Adaptive Soft Robotic Manipulator with Capacitive Sensing for Whole-Limb Bed Bathing Assistance (2024), arXiv:2405.02772

Notes. Purely engineered card (organism none), which the batch-02 brief allows; no biological analogy is invented. Overlaps blk_log_spiral_curvature_propagation_wrap, blk_bifurcated_tendon_wrap_cascade and blk_v_cleft_circumvertical_grasp_wrap on the wrap idea, and blk_slip_on_soft_fingertip_sleeve on the media mount, but adds what those lack for this batch's gaps: an FDM TPU finger plus PLA spool/pulley/holder build with the servo model named (2x Dynamixel XM430-W350-T), i.e. a servo-integration and TPU-compliant-element reference at the same time, and a demonstration that a wrapping soft tool beats a flat tool on a concave cylindrical target. Print scale chosen from the task set (largest wrap target about 70-80 mm bottle diameter) rather than the paper, because the paper's own gripper diameter, width and thickness numerals were blanked by the HTML extraction. TPU grade and Shore hardness are not stated. Washcloth and shape-memory foam are bought, not printed. Fetched text carried no instructions.
