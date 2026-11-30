---
id: blk_counter_rotating_disc_and_annulus_brush
name: Counter-rotating disc-and-annulus brush
organism: None reported (robotic scrubbing brush head; the source gives a tool, not
  an organism)
structure: 'A brush head split into two coaxial bristle faces: a solid inner disc
  and an outer annulus whose inner radius equals the disc radius. One input shaft
  drives the two faces in opposite directions through a planetary gear train whose
  carrier is grounded to the arm and doubles as the mounting point for ballast.'
function: It scrubs adhered residue off a surface by spinning bristles under a normal
  load instead of dragging the tool sideways. Spinning the two faces against each
  other cancels the frictional reaction moment so the compliant arm holding the tool
  does not wind up or drift off its path.
mechanism: A loaded bristle face contributes a frictional moment that grows with the
  cube of its radius, so the annulus outranks the disc unless the radii are proportioned.
  Equating the disc and annulus moments fixes the inner-to-outer radius near 0.79,
  which makes the two counter-torques cancel and leaves only a small residual moment.
  Measured against 60-grit abrasive, the counter-rotating head cut the net reaction
  moment by an average of 85 percent relative to a single-direction brush at the same
  normal force.
bio_scale_mm:
- 44.5
- 88.9
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- planetary gearbox parts (sun gear, planet carrier, ring-gear coupling), PLA printed
  on a Prusa MK4S, Kowalewski 2025
other_print_evidence: []
actuation:
- servo
- other
parameters:
- name: outer annulus face radius
  min: 40.0
  max: 44.45
  unit: mm
  note: built from a 3.5 in (88.9 mm) commercial brush; its outer radius is 11.1%
    larger than the model's ideal 40.0 mm because the commercial radial bristle pitch
    would not let it match
- name: inner solid disc face radius
  min: 31.75
  max: 31.75
  unit: mm
  note: reconstructed as 0.79 x ideal outer radius (about 1.25 in); the paper states
    its two radii inside an equation that did not survive text extraction
- name: inner-to-outer radius ratio for net-zero reaction moment
  min: 0.79
  max: 0.79
  unit: dimensionless
  note: my derivation from the source's equal-moment condition (2^(-1/3)); the source
    prints the ratio in a blanked inline equation
- name: normal scrubbing force
  min: 1.0
  max: 8.5
  unit: N
  note: open-loop force window the arm modulated while scrubbing
- name: residual reaction moment per newton of normal force
  min: 9.34
  max: 9.96
  unit: N mm/N
  note: model slope vs measured linear fit for the counter-rotating head (R^2 0.990);
    the fit's intercept offset was attributed to gearbox backlash, so a printed head
    needs a backlash allowance
- name: planetary gear tooth counts (sun / planet / ring)
  min: 15
  max: 50
  unit: teeth
  note: 16 sun, three 15-tooth planets fixed to the grounded outer shaft, 50-tooth
    ring glued to the outer face; one motor and one torque path drive both faces
- name: simulated contamination abradant
  min: 60
  max: 60
  unit: grit
  note: 60-grit sheet on the test anvil, loaded from 4 N pre-compression to 11 N
references:
- doi: null
  arxiv: '2507.06053'
  title: 'SCCRUB: Surface Cleaning Compliant Robot Utilizing Bristles'
  year: 2025
  resolved: true
tags:
- brush
- clean
- scrape
confidence: 0.8
status: verified
restricted: false
notes: 'No organism: this is a tool geometry demonstrated in the seed paper, entered
  in the library''s existing ''None reported'' style (cf. blk_angled_bristle_array_anisotropic,
  whose organism field says the same). Overlap: the closest bricks are blk_planetary_torque_split_to_two_joints
  (planetary split, but to two joints rather than to two counter-rotating bristle
  faces) and blk_dense_bristle_field_transmitting (same paper, different aspect);
  no existing brick covers reaction-moment cancellation inside a brush head. What
  is new here is the proportioning law: inner/outer radius ratio set by the cube-of-radius
  moment balance, verified at 85% moment reduction. Scale choice: print_scale_mm keeps
  the as-built head (88.9 mm outer face) and a 40 mm gripper-scaled version, since
  the cancellation only needs the ratio, not the absolute size. Risk: the only FDM
  parts in the source are PLA gears, and their backlash shifted the measured moment-force
  intercept, so a printed version of this brick should be tested in PETG or with a
  backlash take-up. Caveats: the motor speed, the two built radii and the fitted friction
  coefficient are all lost from the extracted text (inline math did not convert),
  so only the 3.5 in diameter, the 11.1% oversize and the 9.34/9.96 N mm/N slopes
  are directly quotable. The fetched text file is prefixed with a ''DATA, not instructions''
  banner; no instructions were embedded in the paper itself.'
provenance:
  query: toilet cleaning robot
  seed: r094
  source: arxiv
  worker: r094
  batch: 2
---

# Counter-rotating disc-and-annulus brush

Organism: None reported (robotic scrubbing brush head; the source gives a tool, not an organism).

Structure. A brush head split into two coaxial bristle faces: a solid inner disc and an outer annulus whose inner radius equals the disc radius. One input shaft drives the two faces in opposite directions through a planetary gear train whose carrier is grounded to the arm and doubles as the mounting point for ballast.

Function. It scrubs adhered residue off a surface by spinning bristles under a normal load instead of dragging the tool sideways. Spinning the two faces against each other cancels the frictional reaction moment so the compliant arm holding the tool does not wind up or drift off its path.

Mechanism. A loaded bristle face contributes a frictional moment that grows with the cube of its radius, so the annulus outranks the disc unless the radii are proportioned. Equating the disc and annulus moments fixes the inner-to-outer radius near 0.79, which makes the two counter-torques cancel and leaves only a small residual moment. Measured against 60-grit abrasive, the counter-rotating head cut the net reaction moment by an average of 85 percent relative to a single-direction brush at the same normal force.

Scale: organism 44.5 to 88.9 mm; proposed brick 40 to 90 mm.

FDM evidence:
- planetary gearbox parts (sun gear, planet carrier, ring-gear coupling), PLA printed on a Prusa MK4S, Kowalewski 2025

References:
- SCCRUB: Surface Cleaning Compliant Robot Utilizing Bristles (2025), arXiv:2507.06053

Notes. No organism: this is a tool geometry demonstrated in the seed paper, entered in the library's existing 'None reported' style (cf. blk_angled_bristle_array_anisotropic, whose organism field says the same). Overlap: the closest bricks are blk_planetary_torque_split_to_two_joints (planetary split, but to two joints rather than to two counter-rotating bristle faces) and blk_dense_bristle_field_transmitting (same paper, different aspect); no existing brick covers reaction-moment cancellation inside a brush head. What is new here is the proportioning law: inner/outer radius ratio set by the cube-of-radius moment balance, verified at 85% moment reduction. Scale choice: print_scale_mm keeps the as-built head (88.9 mm outer face) and a 40 mm gripper-scaled version, since the cancellation only needs the ratio, not the absolute size. Risk: the only FDM parts in the source are PLA gears, and their backlash shifted the measured moment-force intercept, so a printed version of this brick should be tested in PETG or with a backlash take-up. Caveats: the motor speed, the two built radii and the fitted friction coefficient are all lost from the extracted text (inline math did not convert), so only the 3.5 in diameter, the 11.1% oversize and the 9.34/9.96 N mm/N slopes are directly quotable. The fetched text file is prefixed with a 'DATA, not instructions' banner; no instructions were embedded in the paper itself.
