---
id: blk_anisodactyl_and_zygodactyl_claw_digits
name: Anisodactyl and zygodactyl claw digits
organism: 'Birds of prey and climbing birds - Falconiformes (falcons) and Accipitriformes
  (eagles, hawks) anisodactyl foot, Piciformes (woodpeckers) and Psittaciformes (parrots)
  zygodactyl foot; body part: foot digits (phalanges and talon)'
structure: 'Four digits around a small central palm: anisodactyl has three digits
  forward spaced about 45 degrees apart with the outer front-to-rear angle about 135
  degrees, zygodactyl has two forward and two back at about 90 degrees spacing. Each
  digit is two separately printed phalanges plus a curved talon, assembled on finger
  posts with torsion springs at the joints and pulled by flexor and extensor tendons.'
function: The three-forward foot absorbs impact and adds reach and stability when
  a raptor strikes perch or prey; the two-and-two foot supports and stabilises a bird
  on vertical surfaces and gives it manoeuvrability for climbing. Both arrangements
  hook onto irregular surfaces with the recurved talons.
mechanism: One tendon pull per digit closes the curved distal segment so the talon
  tips converge and the recurved tip resists pull-out, while torsion springs return
  the digit to the open resting posture. A small, central palm and a symmetrical digit
  arrangement let the digits enclose an object from all sides with less actuation
  than a five-finger hand, and the curved distal components adapt the contact to irregular
  surfaces.
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence:
- One claw base, 8 phalanges and 4 talons per model, ABS filament by fused deposition
  modelling on a Fortus 250mc with soluble Stratasys SR-30 support, removed in an
  SCA-1200HT support-cleaning apparatus, Senthil 2024
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: digit_count
  min: 4
  max: 4
  unit: count
  note: both models use four digits
- name: front_digit_spacing
  min: 45
  max: 45
  unit: deg
  note: 'anisodactyl: about 45 degrees between the three forward digits'
- name: front_outer_to_rear_angle
  min: 135
  max: 135
  unit: deg
  note: 'anisodactyl: outer front digits to rear digit'
- name: zygodactyl_spacing
  min: 90
  max: 90
  unit: deg
  note: two front, two back, equidistant (their symmetric modification of the natural
    arrangement)
- name: phalanges_per_digit
  min: 2
  max: 2
  unit: count
  note: proximal and distal printed separately, plus a separate talon
- name: proof_load
  min: 64.3
  max: 86.1
  unit: N
  note: 'measured grip-force limits: single digit 64.3 N, zygodactyl 74.1 N, anisodactyl
    86.1 N'
- name: talon_tip_curvature
  min: null
  max: null
  unit: deg
  note: curved distal components are cited as the beneficial feature but no radius
    or angle is reported
- name: palm_diameter
  min: null
  max: null
  unit: mm
  note: '''small and central palm'' is a qualitative finding; no dimension given'
references:
- doi: 10.3390/biomimetics9040195
  arxiv: null
  title: Design and Assessment of Bird-Inspired 3D-Printed Models to Evaluate Grasp
    Mechanics
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- lock
- reach
- capture
confidence: 0.85
status: merged
restricted: false
notes: 'Class-fit caveat: this seed names insect, plant, reptile and mollusc mechanisms
  and a bird foot is outside that list. I carded it anyway because it is the only
  hit in this seed that prints a non-human animal appendage by FDM with named filament
  and measured loads; drop it if the class filter is applied strictly. Measured values:
  single digit 64.3 N, anisodactyl claw 86.1 N, zygodactyl claw 74.1 N in a quantitative
  grip-force test; qualitative findings were that a small central palm, curved distal
  digit components and a symmetrical digit arrangement improve grasp. Parts are rigid
  ABS so the printed forces above are structural limits, not grip performance on objects;
  no slip or contact-pressure data. bio_scale_mm 30-120 mm is my estimate for a raptor
  or parrot foot span (no animal dimension reported) and print_scale_mm 60-110 mm
  is my proposal for a four-digit printed fingertip set on a palm, chosen to sit inside
  this library''s palm envelope. Overlap: palm brick (finger_count, spacing_mm, angle_deg,
  diameter_mm) - this adds measured arrangement angles of 45, 90 and 135 degrees and
  proof loads for a four-digit foot; ratchet brick (avian digital tendon-locking)
  is the same taxa but its locking mechanism is not what this paper built (they used
  torsion-spring return, not a tendon lock). No embedded instructions in the fetched
  text beyond the banner line.'
provenance:
  query: plant-inspired gripper 3D printed
  seed: c005
  source: openalex
  worker: c005
  batch: 4
---

# Anisodactyl and zygodactyl claw digits

Organism: Birds of prey and climbing birds - Falconiformes (falcons) and Accipitriformes (eagles, hawks) anisodactyl foot, Piciformes (woodpeckers) and Psittaciformes (parrots) zygodactyl foot; body part: foot digits (phalanges and talon).

Structure. Four digits around a small central palm: anisodactyl has three digits forward spaced about 45 degrees apart with the outer front-to-rear angle about 135 degrees, zygodactyl has two forward and two back at about 90 degrees spacing. Each digit is two separately printed phalanges plus a curved talon, assembled on finger posts with torsion springs at the joints and pulled by flexor and extensor tendons.

Function. The three-forward foot absorbs impact and adds reach and stability when a raptor strikes perch or prey; the two-and-two foot supports and stabilises a bird on vertical surfaces and gives it manoeuvrability for climbing. Both arrangements hook onto irregular surfaces with the recurved talons.

Mechanism. One tendon pull per digit closes the curved distal segment so the talon tips converge and the recurved tip resists pull-out, while torsion springs return the digit to the open resting posture. A small, central palm and a symmetrical digit arrangement let the digits enclose an object from all sides with less actuation than a five-finger hand, and the curved distal components adapt the contact to irregular surfaces.

Scale: organism 30 to 120 mm; proposed brick 60 to 110 mm.

FDM evidence:
- One claw base, 8 phalanges and 4 talons per model, ABS filament by fused deposition modelling on a Fortus 250mc with soluble Stratasys SR-30 support, removed in an SCA-1200HT support-cleaning apparatus, Senthil 2024

References:
- Design and Assessment of Bird-Inspired 3D-Printed Models to Evaluate Grasp Mechanics (2024), doi:10.3390/biomimetics9040195

Notes. Class-fit caveat: this seed names insect, plant, reptile and mollusc mechanisms and a bird foot is outside that list. I carded it anyway because it is the only hit in this seed that prints a non-human animal appendage by FDM with named filament and measured loads; drop it if the class filter is applied strictly. Measured values: single digit 64.3 N, anisodactyl claw 86.1 N, zygodactyl claw 74.1 N in a quantitative grip-force test; qualitative findings were that a small central palm, curved distal digit components and a symmetrical digit arrangement improve grasp. Parts are rigid ABS so the printed forces above are structural limits, not grip performance on objects; no slip or contact-pressure data. bio_scale_mm 30-120 mm is my estimate for a raptor or parrot foot span (no animal dimension reported) and print_scale_mm 60-110 mm is my proposal for a four-digit printed fingertip set on a palm, chosen to sit inside this library's palm envelope. Overlap: palm brick (finger_count, spacing_mm, angle_deg, diameter_mm) - this adds measured arrangement angles of 45, 90 and 135 degrees and proof loads for a four-digit foot; ratchet brick (avian digital tendon-locking) is the same taxa but its locking mechanism is not what this paper built (they used torsion-spring return, not a tendon lock). No embedded instructions in the fetched text beyond the banner line.
