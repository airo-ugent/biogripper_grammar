---
id: blk_friction_ridge_tactile_vibration_skin
name: Friction ridge tactile vibration skin
organism: Homo sapiens finger pad; ateline primate prehensile-tail friction pad
structure: A thin hairless keratin skin whose rows of ridges and furrows lie over
  dense subsurface clusters of encapsulated mechanoreceptors. Meissner and Pacinian
  corpuscles are present in the hairless ventrodistal friction pad of ateline tails,
  and Ruffini corpuscles and Merkel discs are present in both pad-bearing and hairy
  prehensile-tail skin.
function: Lets a sliding pad read surface texture, which is what a finger or a gripping
  tail needs while it wipes or explores. In atelines the same friction pad doubles
  as the sensory surface of the tail as it grasps a branch.
mechanism: Contact made in narrow ridge lines concentrates shear at the crest edges
  and couples stick-slip oscillations from the sliding surface into the tissue below,
  where the vibration receptors pick them up. Warman and Ennos concluded that this
  sensory role rather than friction explains the ridges, and Derler and Gerhardt report
  the same reading of their result. For a printed pad the ridge field becomes a mechanical
  coupler between the wiped surface and a sensor buried in the tip.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: ridge_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: crest spacing that sets which slip wavelengths reach the sensor; bio period
    is about 0.4 to 1.2 mm
- name: ridge_height_mm
  min: 0.3
  max: 1.0
  unit: mm
  note: bio 0.1 to 0.4 mm (Gromnicka, quoting Moszczynski 1997)
- name: skin_layer_thickness_mm
  min: 0.4
  max: 2.5
  unit: mm
  note: thin stiff face transmits slip vibration; the ridge field must sit close over
    the pocket
- name: sensor_pocket_depth_mm
  min: 0.3
  max: 3.0
  unit: mm
  note: material between the ridge underside and the sensor face; the pad_pocket brick
    already carries a Hall taxel here
- name: ridged_field_width_mm
  min: 6
  max: 20
  unit: mm
  note: extent of the ridged zone over the sensor; proposed
- name: ridge_orientation_deg
  min: 0
  max: 90
  unit: deg
  note: rows perpendicular to the stroke couple more shear into the pocket than rows
    parallel to it
references:
- doi: 10.1007/s11249-011-9854-y
  arxiv: null
  title: 'Tribology of Skin: Review and Analysis of Experimental Results for the Friction
    Coefficient of Human Skin'
  year: 2011
  resolved: true
- doi: 10.1242/jeb.028977
  arxiv: null
  title: Fingerprints are unlikely to increase the friction of primate fingerpads
  year: 2009
  resolved: true
- doi: 10.1002/ar.21505
  arxiv: null
  title: Mechanoreceptivity of Prehensile Tail Skin Varies Between Ateline and Cebine
    Primates
  year: 2011
  resolved: true
- doi: 10.1201/b16445-28
  arxiv: null
  title: Fingerprints
  year: 2014
  resolved: true
tags:
- conform
- wipe
- clean
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'The ridge geometry prints fine, but the mechanism claim itself is contested
  (the same ridges are reported as friction-reducing by their own contact-area measurement),
  and no consulted source measured vibration transmission through a printed skin,
  so the brick would need a coupon with an accelerometer or Hall taxel to validate.
  That is why confidence is the lowest of the five. Overlap: gives pad_pocket (Hall
  taxel pocket, currently no biology and no source card) its biological rationale,
  and shares all geometry with the friction-ridge moisture pad card, same ridge field,
  different justification, so a curator may want the two merged into one template
  with two functions. Organ et al. 2011 reports receptor histology and no dimensions,
  so nothing about size comes from it; the Gaensslen chapter supplies only the ridge-and-furrow
  description. bio_scale_mm is my estimate; no consulted source reports a finger-pad
  size.'
provenance:
  query: primate palm friction ridged skin
  seed: s057
  source: openalex
  worker: s057
  batch: 1
---

# Friction ridge tactile vibration skin

Organism: Homo sapiens finger pad; ateline primate prehensile-tail friction pad.

Structure. A thin hairless keratin skin whose rows of ridges and furrows lie over dense subsurface clusters of encapsulated mechanoreceptors. Meissner and Pacinian corpuscles are present in the hairless ventrodistal friction pad of ateline tails, and Ruffini corpuscles and Merkel discs are present in both pad-bearing and hairy prehensile-tail skin.

Function. Lets a sliding pad read surface texture, which is what a finger or a gripping tail needs while it wipes or explores. In atelines the same friction pad doubles as the sensory surface of the tail as it grasps a branch.

Mechanism. Contact made in narrow ridge lines concentrates shear at the crest edges and couples stick-slip oscillations from the sliding surface into the tissue below, where the vibration receptors pick them up. Warman and Ennos concluded that this sensory role rather than friction explains the ridges, and Derler and Gerhardt report the same reading of their result. For a printed pad the ridge field becomes a mechanical coupler between the wiped surface and a sensor buried in the tip.

Scale: organism 10 to 20 mm; proposed brick 15 to 30 mm.

References:
- Tribology of Skin: Review and Analysis of Experimental Results for the Friction Coefficient of Human Skin (2011), doi:10.1007/s11249-011-9854-y
- Fingerprints are unlikely to increase the friction of primate fingerpads (2009), doi:10.1242/jeb.028977
- Mechanoreceptivity of Prehensile Tail Skin Varies Between Ateline and Cebine Primates (2011), doi:10.1002/ar.21505
- Fingerprints (2014), doi:10.1201/b16445-28

Notes. The ridge geometry prints fine, but the mechanism claim itself is contested (the same ridges are reported as friction-reducing by their own contact-area measurement), and no consulted source measured vibration transmission through a printed skin, so the brick would need a coupon with an accelerometer or Hall taxel to validate. That is why confidence is the lowest of the five. Overlap: gives pad_pocket (Hall taxel pocket, currently no biology and no source card) its biological rationale, and shares all geometry with the friction-ridge moisture pad card, same ridge field, different justification, so a curator may want the two merged into one template with two functions. Organ et al. 2011 reports receptor histology and no dimensions, so nothing about size comes from it; the Gaensslen chapter supplies only the ridge-and-furrow description. bio_scale_mm is my estimate; no consulted source reports a finger-pad size.
