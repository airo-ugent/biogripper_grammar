---
id: blk_snail_foot_transitional_adhesion_pad
name: Snail foot transitional adhesion pad
organism: Gastropoda (snail crawling foot), as abstracted into a robot
structure: A soft origami-creased bearing pad whose underside carries an asymmetric
  sawtooth ridge pattern, mounted under a single-motor crawling body 76 mm long, 30
  mm wide and 25 mm high.
function: Lets the animal or robot stick to a surface while still crawling - the paper
  calls this transitional adhesion - so it carries 204 g, 7.7 times its own mass,
  climbs a 35 degree slope at up to 3 mm/s and even glides on water.
mechanism: Under normal preload the creased soft pad flattens and grows its real contact
  area, giving broad low-stress adhesion without any suction; the sawtooth ridges
  then rake the surface, so reverse shear catches on the steep faces and resists slip
  while forward shear folds the teeth down and releases. Because only one motor cycles
  the body, the friction asymmetry alone decides the direction of net travel, which
  is why the pad both holds and moves.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: pad_length
  min: 40
  max: 76
  unit: mm
  note: upper bound is the reported robot length (76 x 30 x 25 mm); the abstract does
    not give the pad alone, so treat 76 mm as the maximum span
- name: pad_width
  min: 20
  max: 30
  unit: mm
  note: robot width 30 mm reported; pad narrower than the body
- name: sawtooth_rake_angle
  min: null
  max: null
  unit: deg
  note: asymmetry angle of the sawtooth not stated in the abstract; sweep the 10-60
    deg range used on the snake-scale cards as the starting template
- name: origami_crease_pitch
  min: null
  max: null
  unit: mm
  note: not reported; the pad must fold under load, so crease spacing sets the conformable
    area
- name: max_climbable_slope
  min: 35
  max: 35
  unit: deg
  note: demonstrated performance figure, useful as the acceptance target for a printed
    pad
- name: payload_to_body_mass_ratio
  min: 7.7
  max: 7.7
  unit: ratio
  note: 204 g carried by a 26.5 g robot, reported as load capacity of the adhesion
- name: creased_wall_thickness
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed for FDM TPU hinges; sources give no wall dimension
references:
- doi: 10.1089/soro.2024.0107
  arxiv: null
  title: An Untethered Soft Snail Robot Steers with a Single Motor
  year: 2025
  resolved: true
tags:
- adhere
- conform
- grasp
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Abstract only - no full text was available for this hit, so nothing beyond
  the abstract is claimed and both print-evidence lists are deliberately empty: the
  abstract never mentions a printing process, only that the pad is soft-origami with
  an asymmetric sawtooth. Value for the library is that it pairs conforming preload
  adhesion with directional teeth in one part, which is exactly what a wiping pad
  on a curved concave surface needs (stick while pressed, release when peeled), and
  it is the only hit here that reports an acceptance number (35 degree slope, 7.7x
  body-weight load). OVERLAP: the creased compliant pad overlaps the origami/compliant-mechanism
  family and pad_plain; the sawtooth element overlaps the snake-scale directionality
  but is a moulded ridge rather than discrete scales. bio_scale_mm is my estimate
  for a gastropod foot patch - the source reports the robot''s size, not the animal''s.
  print_scale_mm takes the reported robot envelope directly, since it is a printed-class
  device, and sits inside a fingertip-to-segment brick size. Confidence is capped
  below the snake-scale card because the sawtooth geometry is unreported and an FDM
  ridge coarse enough to print will not adhere on smooth glass, only on rough or curved
  cleaning substrates.'
provenance:
  query: anisotropic friction pad printed scales
  seed: s126
  source: s2
  worker: s126
  batch: 1
---

# Snail foot transitional adhesion pad

Organism: Gastropoda (snail crawling foot), as abstracted into a robot.

Structure. A soft origami-creased bearing pad whose underside carries an asymmetric sawtooth ridge pattern, mounted under a single-motor crawling body 76 mm long, 30 mm wide and 25 mm high.

Function. Lets the animal or robot stick to a surface while still crawling - the paper calls this transitional adhesion - so it carries 204 g, 7.7 times its own mass, climbs a 35 degree slope at up to 3 mm/s and even glides on water.

Mechanism. Under normal preload the creased soft pad flattens and grows its real contact area, giving broad low-stress adhesion without any suction; the sawtooth ridges then rake the surface, so reverse shear catches on the steep faces and resists slip while forward shear folds the teeth down and releases. Because only one motor cycles the body, the friction asymmetry alone decides the direction of net travel, which is why the pad both holds and moves.

Scale: organism 10 to 60 mm; proposed brick 40 to 80 mm.

References:
- An Untethered Soft Snail Robot Steers with a Single Motor (2025), doi:10.1089/soro.2024.0107

Notes. Abstract only - no full text was available for this hit, so nothing beyond the abstract is claimed and both print-evidence lists are deliberately empty: the abstract never mentions a printing process, only that the pad is soft-origami with an asymmetric sawtooth. Value for the library is that it pairs conforming preload adhesion with directional teeth in one part, which is exactly what a wiping pad on a curved concave surface needs (stick while pressed, release when peeled), and it is the only hit here that reports an acceptance number (35 degree slope, 7.7x body-weight load). OVERLAP: the creased compliant pad overlaps the origami/compliant-mechanism family and pad_plain; the sawtooth element overlaps the snake-scale directionality but is a moulded ridge rather than discrete scales. bio_scale_mm is my estimate for a gastropod foot patch - the source reports the robot's size, not the animal's. print_scale_mm takes the reported robot envelope directly, since it is a printed-class device, and sits inside a fingertip-to-segment brick size. Confidence is capped below the snake-scale card because the sawtooth geometry is unreported and an FDM ridge coarse enough to print will not adhere on smooth glass, only on rough or curved cleaning substrates.
