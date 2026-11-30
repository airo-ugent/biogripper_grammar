---
id: blk_braked_passive_roller_anisotropic
name: Braked passive-roller anisotropic fingertip
organism: Homo sapiens (fingers that switch between firm grasping and delicate sliding);
  the source names no biological model
structure: A fingertip carrying three passive rollers - one long central roller flanked
  by two short outer ones - on a frame that pivots about the contact normal, with
  a brake pad that reaches the backsides of all three rollers through wedge features
  in the gaps between them. Each roller is a 3D-printed core on drawn-cup needle bearings
  inside a natural-latex outer tube, and a circular overall contact profile keeps
  the contact point fixed while the frame turns.
function: Unbraked, the pad lets the held object slide freely along the rolling axis;
  braked, it resists both linear and torsional motion like a conventional soft fingertip,
  so one finger spans the whole range from grip to glide. Turning the roller frame
  re-points which direction is free, and braking only one finger gives the pair asymmetric
  friction so two parts of one object can be driven differently.
mechanism: A free roller can impose surface velocity only along its tangent, so it
  removes the friction constraint in the rolling direction and leaves the others;
  two antipodal roller contacts then retain two passive degrees of freedom, whose
  basis motions are screws through the midpoint of the contacts along the internal
  and external bisectors of the roller axes. Engaging the brake restores a sticking
  contact, and the non-backdrivable gearmotor holds the clamping force with no power.
  Measured breakaway coefficients are 0.49-0.81 braked against 0.024-0.034 unbraked,
  and the unbraked values are statistically the same on plastic, glass, metal and
  wood because that drag comes from the bearings rather than the mating surface.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 41.0
- 92.0
fdm_evidence: []
other_print_evidence:
- Brakeable roller fingertip module with 3D-printed polymer roller cores and a 3D-printed
  brake sector gear, combined with drawn-cup needle bearings and a natural-latex outer
  tube; filament vs resin not stated, Fisk, Lee and Yuan 2026
actuation:
- passive
- servo
- host_jaw
parameters:
- name: Breakaway friction coefficient, rollers braked
  min: 0.491
  max: 0.809
  unit: dimensionless
  note: glossy plastic 0.809, glass 0.736, satin aluminium 0.491, hardwood 0.491;
    1 kg load, 5 trials each
- name: Breakaway friction coefficient, rollers unbraked
  min: 0.024
  max: 0.034
  unit: dimensionless
  note: material-independent; set by bearing friction, which is why the low state
    is robust
- name: Friction anisotropy ratio braked/unbraked
  min: 15
  max: 34
  unit: dimensionless
  note: derived from Table II by us, not reported as a ratio by the source
- name: Roller module envelope
  min: 9.2
  max: 92
  unit: mm
  note: the five Table I values (9.2, 22.5, 27.5, 41, 92) survive in the extract but
    their row labels do not, so treat this as the module size range, not named dimensions
- name: Rollers per fingertip
  min: 3
  max: 3
  unit: count
  note: grouping rollers raises the effective contact area and so the lateral and
    torsional resistance in the non-rolling directions
- name: Passive object degrees of freedom retained
  min: 2
  max: 2
  unit: DoF
  note: four independent first-order velocity constraints from the two antipodal rolling
    contacts
- name: Contact sheath material
  min: null
  max: null
  unit: null
  note: natural-latex tube for high friction on the roller; a printed TPU skin over
    the same core is the FDM substitute that has to be tested
references:
- doi: null
  arxiv: '2603.27452'
  title: Robotic Dexterous Manipulation via Anisotropic Friction Modulation using
    Passive Rollers
  year: 2026
  resolved: true
- doi: null
  arxiv: '2606.12728'
  title: 'EquiDexFlow: Contact-Grounded SE(3)-Equivariant Dexterous Grasp Generative
    Flows'
  year: 2026
  resolved: true
tags:
- grasp
- lock
- wipe
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Duplicate by source: this is the same paper already promoted as blk_braked_pivoting_roller_fingertip
  (bricks.json:4920, whose organism field already names Fisk, Lee and Yuan 2026),
  and it overlaps blk_load_switched_roller_and_pad_friction and blk_compliant_active_roller_fingertip.
  Submitted only for what it adds - the Table II friction coefficients, the 9.2-92
  mm module envelope, and the two-passive-DoF screw result - so the curator should
  fold these into the existing card rather than promote a second roller brick. Low
  confidence because a pure FDM reproduction is doubtful: the free-rolling state depends
  on drawn-cup needle bearings, a non-backdrivable gearmotor and a latex sheath, and
  printed bushings plus a printed TPU skin will give a much lower anisotropy ratio.
  Several source figures are unusable because the extract dropped their numerals (brake
  pad travel, lead-screw pitch, braking force, output torque all appear as blank before
  the unit). arXiv 2606.12728 is cited only as the complementary way of keeping fingertip
  contact forces inside the Coulomb friction cone, i.e. the planning layer such a
  fingertip would need.'
provenance:
  query: fingertip friction
  seed: g007
  source: arxiv
  worker: g007
  batch: 3
---

# Braked passive-roller anisotropic fingertip

Organism: Homo sapiens (fingers that switch between firm grasping and delicate sliding); the source names no biological model.

Structure. A fingertip carrying three passive rollers - one long central roller flanked by two short outer ones - on a frame that pivots about the contact normal, with a brake pad that reaches the backsides of all three rollers through wedge features in the gaps between them. Each roller is a 3D-printed core on drawn-cup needle bearings inside a natural-latex outer tube, and a circular overall contact profile keeps the contact point fixed while the frame turns.

Function. Unbraked, the pad lets the held object slide freely along the rolling axis; braked, it resists both linear and torsional motion like a conventional soft fingertip, so one finger spans the whole range from grip to glide. Turning the roller frame re-points which direction is free, and braking only one finger gives the pair asymmetric friction so two parts of one object can be driven differently.

Mechanism. A free roller can impose surface velocity only along its tangent, so it removes the friction constraint in the rolling direction and leaves the others; two antipodal roller contacts then retain two passive degrees of freedom, whose basis motions are screws through the midpoint of the contacts along the internal and external bisectors of the roller axes. Engaging the brake restores a sticking contact, and the non-backdrivable gearmotor holds the clamping force with no power. Measured breakaway coefficients are 0.49-0.81 braked against 0.024-0.034 unbraked, and the unbraked values are statistically the same on plastic, glass, metal and wood because that drag comes from the bearings rather than the mating surface.

Scale: organism 10 to 20 mm; proposed brick 41 to 92 mm.

Other print evidence (not FDM):
- Brakeable roller fingertip module with 3D-printed polymer roller cores and a 3D-printed brake sector gear, combined with drawn-cup needle bearings and a natural-latex outer tube; filament vs resin not stated, Fisk, Lee and Yuan 2026

References:
- Robotic Dexterous Manipulation via Anisotropic Friction Modulation using Passive Rollers (2026), arXiv:2603.27452
- EquiDexFlow: Contact-Grounded SE(3)-Equivariant Dexterous Grasp Generative Flows (2026), arXiv:2606.12728

Notes. Duplicate by source: this is the same paper already promoted as blk_braked_pivoting_roller_fingertip (bricks.json:4920, whose organism field already names Fisk, Lee and Yuan 2026), and it overlaps blk_load_switched_roller_and_pad_friction and blk_compliant_active_roller_fingertip. Submitted only for what it adds - the Table II friction coefficients, the 9.2-92 mm module envelope, and the two-passive-DoF screw result - so the curator should fold these into the existing card rather than promote a second roller brick. Low confidence because a pure FDM reproduction is doubtful: the free-rolling state depends on drawn-cup needle bearings, a non-backdrivable gearmotor and a latex sheath, and printed bushings plus a printed TPU skin will give a much lower anisotropy ratio. Several source figures are unusable because the extract dropped their numerals (brake pad travel, lead-screw pitch, braking force, output torque all appear as blank before the unit). arXiv 2606.12728 is cited only as the complementary way of keeping fingertip contact forces inside the Coulomb friction cone, i.e. the planning layer such a fingertip would need.
