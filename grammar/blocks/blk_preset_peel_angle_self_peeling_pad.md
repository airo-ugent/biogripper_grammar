---
id: blk_preset_peel_angle_self_peeling_pad
name: Preset peel-angle self-peeling pad
organism: Gekkonidae (gecko), toe pad in its detachment (roll-out) phase
structure: An adhesive fingertip pad whose trailing edge is lifted by a fixed ramp,
  so that opening the jaw starts a peel at a set angle theta-B instead of pulling
  the pad straight off the target; the rest of the mechanism is an ordinary mechanical
  two-finger gripper.
function: It holds thin, fragile, soft or deformable targets that friction jaws drop
  - glass substrates, fragile silicon wafers, deformable PET films - and releases
  them fast, keeping the load capacity and reliability of a conventional gripper rather
  than a stimulus-responsive adhesive.
mechanism: 'Detachment force is a steep function of peel angle, so the pad holds while
  it is loaded in shear and lets go the moment the ramp propagates a debonding front
  at theta-B. Setting theta-B turns adhesion into a dialled quantity: the reported
  gripper switched its adhesion across 0 to 82.77 kPa by choosing a preset peeling
  angle and completed a switch in under 0.5 s. Systematic experiments identified the
  construction parameters that govern the self-peeling front, which is what a printed
  template has to hold to.'
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: peel_angle_deg
  min: 10
  max: 80
  unit: deg
  note: theta-B is the control variable; the abstract reports the tuning range but
    no angle values, so this span is my assumption for a sweepable ramp
- name: adhesion_kpa
  min: 0
  max: 82.77
  unit: kPa
  note: measured adhesion 0 to 82.77 kPa as a function of preset peeling angle, Research
    2025
- name: switch_time_s
  min: 0
  max: 0.5
  unit: s
  note: adhesion switching in less than 0.5 s, Research 2025
- name: lip_ramp_thickness_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: assumption; matches tip_nail_scoop pad_mm 1.5-4.5
- name: lip_protrusion_mm
  min: 0.5
  max: 6.0
  unit: mm
  note: taken from tip_nail_scoop protrusion range so the two bricks share a mount
- name: pad_length_mm
  min: 20
  max: 45
  unit: mm
  note: cobot fingertip pad
references:
- doi: 10.34133/research.0687
  arxiv: null
  title: Gecko Toe Pad-Inspired Robotic Gripper with Rapidly and Precisely Tunable
    Adhesion
  year: 2025
  resolved: true
- doi: 10.3390/biomimetics8010040
  arxiv: null
  title: Reversible Adhesive Bio-Toe with Hierarchical Structure Inspired by Gecko
  year: 2023
  resolved: true
tags:
- adhere
- grasp
- capture
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: same leading/trailing-edge lip geometry as tip_nail_scoop (nail-backed
  slanted peeling lip) but carrying an adhesive face instead of a scooping edge, so
  the two bricks could share one printed ramp; also the release half of pad_microspine''s
  hinged flaps. Measured values: adhesion tuned 0 to 82.77 kPa by preset peeling angle
  theta-B, switching in under 0.5 s, targets include glass substrates, fragile silicon
  wafers and deformable PET films (Research 2025); Biomimetics 2023 corroborates the
  same physics in the robot - upward bending under negative pressure gave a 100 percent
  release success rate once the dry-adhesive surface reached the critical detachment
  angle. The peel-angle gating itself is printable in PETG or PLA at 0.5-6 mm lip
  scale, which is why confidence is moderate even though the adhesive face it gates
  is not FDM-resolvable; that split is the main doubt on this card. bio_scale_mm [8,
  25] is my assumed gecko toe size - no source read here states it; print_scale_mm
  [20, 45] is a fingertip pad that swaps onto an existing pad_plain or tip_nail_scoop
  seat. No source names a print process, so both evidence lists are empty.'
provenance:
  query: gecko toe inspired gripper
  seed: c011
  source: s2
  worker: c011
  batch: 4
---

# Preset peel-angle self-peeling pad

Organism: Gekkonidae (gecko), toe pad in its detachment (roll-out) phase.

Structure. An adhesive fingertip pad whose trailing edge is lifted by a fixed ramp, so that opening the jaw starts a peel at a set angle theta-B instead of pulling the pad straight off the target; the rest of the mechanism is an ordinary mechanical two-finger gripper.

Function. It holds thin, fragile, soft or deformable targets that friction jaws drop - glass substrates, fragile silicon wafers, deformable PET films - and releases them fast, keeping the load capacity and reliability of a conventional gripper rather than a stimulus-responsive adhesive.

Mechanism. Detachment force is a steep function of peel angle, so the pad holds while it is loaded in shear and lets go the moment the ramp propagates a debonding front at theta-B. Setting theta-B turns adhesion into a dialled quantity: the reported gripper switched its adhesion across 0 to 82.77 kPa by choosing a preset peeling angle and completed a switch in under 0.5 s. Systematic experiments identified the construction parameters that govern the self-peeling front, which is what a printed template has to hold to.

Scale: organism 8 to 25 mm; proposed brick 20 to 45 mm.

References:
- Gecko Toe Pad-Inspired Robotic Gripper with Rapidly and Precisely Tunable Adhesion (2025), doi:10.34133/research.0687
- Reversible Adhesive Bio-Toe with Hierarchical Structure Inspired by Gecko (2023), doi:10.3390/biomimetics8010040

Notes. Overlap: same leading/trailing-edge lip geometry as tip_nail_scoop (nail-backed slanted peeling lip) but carrying an adhesive face instead of a scooping edge, so the two bricks could share one printed ramp; also the release half of pad_microspine's hinged flaps. Measured values: adhesion tuned 0 to 82.77 kPa by preset peeling angle theta-B, switching in under 0.5 s, targets include glass substrates, fragile silicon wafers and deformable PET films (Research 2025); Biomimetics 2023 corroborates the same physics in the robot - upward bending under negative pressure gave a 100 percent release success rate once the dry-adhesive surface reached the critical detachment angle. The peel-angle gating itself is printable in PETG or PLA at 0.5-6 mm lip scale, which is why confidence is moderate even though the adhesive face it gates is not FDM-resolvable; that split is the main doubt on this card. bio_scale_mm [8, 25] is my assumed gecko toe size - no source read here states it; print_scale_mm [20, 45] is a fingertip pad that swaps onto an existing pad_plain or tip_nail_scoop seat. No source names a print process, so both evidence lists are empty.
