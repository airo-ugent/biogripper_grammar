---
id: blk_hydraulic_podium_with_four_retractor
name: Hydraulic podium with four retractor columns
organism: Echinocyamus pusillus (clypeasteroid sea urchin); Asteroidea (sea stars)
structure: Each suckered foot is a very thin-walled, apparently musculo-epithelial
  ampulla joined by a narrow canal to an extensible stem ending in a sucker disc.
  The stem carries four columns of retractor muscles plus a separate muscle set for
  attachment and detachment, and the disc is ringed by mucous glands and sensory cilia.
function: Ampulla pressure protracts and evaginates the foot so it can reach out and
  stick, while the muscle columns retract and tilt it. The feet probe, attach and
  steer the animal over the substrate, and the cilia and mucous ring give contact
  feedback and assist attachment.
mechanism: Contracting the ampulla ejects coelomic fluid into the stem, which lengthens
  and thins because its wall collagen is laid down as longitudinal over helicoidal
  sheaths, so the pressurised tube extends instead of bulging. Differential contraction
  of the four retractor columns steers the foot to any azimuth with no joint, while
  the attachment muscles pull the disc into a suction profile and the mucous ring
  assists the stick. The same organ family reaches its simplest form in the respiratory
  feet, thin-walled fluid sacs with no muscle and no sucker at all, which is the limit
  case of a printed bladder skin.
bio_scale_mm:
- 0.9
- 15.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Individually addressable modular soft fluidic arms with deployable tube feet and
  270-degree arm range of motion, on a five-armed robot (fabricated; process not stated),
  Bell et al. 2021
actuation:
- hydraulic
- pneumatic
- tendon
parameters:
- name: retractor columns per stem
  min: 4
  max: 4
  unit: count
  note: Nichols 1959; differential contraction of the four columns gives postural
    steering
- name: tendon lines per segment
  min: 4
  max: 4
  unit: count
  note: one per column, printed as four routing channels at 90-degree spacing
- name: stem length
  min: 5.8
  max: 15
  unit: mm
  note: relaxed urchin stem to actively extended length (Santos 2005)
- name: stem diameter
  min: 0.31
  max: 1.02
  unit: mm
  note: urchin vs sea star
- name: disc-to-stem diameter ratio
  min: 2.9
  max: 3.3
  unit: ratio
  note: '0.895 mm disc on a ~0.3 mm stem: the pad overhangs its stalk'
- name: fluid chamber wall fraction
  min: 63
  max: 77
  unit: '%'
  note: wall over total stem area; the remainder is the inflatable core fraction
- name: ampulla wall thickness
  min: null
  max: null
  unit: null
  note: reported only as exceedingly thin-walled; a printable bladder wall sits at
    0.4-1.2 mm
- name: mucous ring
  min: null
  max: null
  unit: null
  note: gland ring under the disc rim; printable as a raised compliant rim or a media-holding
    groove
references:
- doi: 10.1242/jcs.s3-100.52.539
  arxiv: null
  title: The Histology and Activities of the Tube-feet of Echinocyamus pusillus
  year: 1959
  resolved: true
- doi: 10.1242/jeb.01641
  arxiv: null
  title: The tube feet of sea urchins and sea stars contain functionally different
    mutable collagenous tissues
  year: 2005
  resolved: true
- doi: 10.1242/jeb.01683
  arxiv: null
  title: Adhesion of echinoderm tube feet to rough surfaces
  year: 2005
  resolved: true
- doi: 10.1089/soro.2021.0053
  arxiv: null
  title: An Ambidextrous STarfish-Inspired Exploration and Reconnaissance Robot (The
    ASTER-bot)
  year: 2021
  resolved: true
tags:
- reach
- conform
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: log_spiral / SpiRobs-style continuum steering and the route tendon
  brick, and it reads as a wrist rather than a tip because four-column differential
  pull is a jointless two-axis bend. It is distinct from the suction-disc card, which
  is about the pad face; this one is about getting the pad to the surface and pointing
  it. Nichols 1959 reports no millimetre sizes for Echinocyamus, so the scales here
  come from Santos 2005 on two other species - flag that as a gap if the card is promoted.
  Print scale chosen as a short compliant wrist or finger segment (25-80 mm) drivable
  through four tendon lines. No FDM evidence; the only built version is a soft robot
  with unstated process.'
provenance:
  query: starfish tube feet attachment
  seed: s061
  source: openalex
  worker: s061
  batch: 1
---

# Hydraulic podium with four retractor columns

Organism: Echinocyamus pusillus (clypeasteroid sea urchin); Asteroidea (sea stars).

Structure. Each suckered foot is a very thin-walled, apparently musculo-epithelial ampulla joined by a narrow canal to an extensible stem ending in a sucker disc. The stem carries four columns of retractor muscles plus a separate muscle set for attachment and detachment, and the disc is ringed by mucous glands and sensory cilia.

Function. Ampulla pressure protracts and evaginates the foot so it can reach out and stick, while the muscle columns retract and tilt it. The feet probe, attach and steer the animal over the substrate, and the cilia and mucous ring give contact feedback and assist attachment.

Mechanism. Contracting the ampulla ejects coelomic fluid into the stem, which lengthens and thins because its wall collagen is laid down as longitudinal over helicoidal sheaths, so the pressurised tube extends instead of bulging. Differential contraction of the four retractor columns steers the foot to any azimuth with no joint, while the attachment muscles pull the disc into a suction profile and the mucous ring assists the stick. The same organ family reaches its simplest form in the respiratory feet, thin-walled fluid sacs with no muscle and no sucker at all, which is the limit case of a printed bladder skin.

Scale: organism 0.9 to 15 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- Individually addressable modular soft fluidic arms with deployable tube feet and 270-degree arm range of motion, on a five-armed robot (fabricated; process not stated), Bell et al. 2021

References:
- The Histology and Activities of the Tube-feet of Echinocyamus pusillus (1959), doi:10.1242/jcs.s3-100.52.539
- The tube feet of sea urchins and sea stars contain functionally different mutable collagenous tissues (2005), doi:10.1242/jeb.01641
- Adhesion of echinoderm tube feet to rough surfaces (2005), doi:10.1242/jeb.01683
- An Ambidextrous STarfish-Inspired Exploration and Reconnaissance Robot (The ASTER-bot) (2021), doi:10.1089/soro.2021.0053

Notes. Overlap: log_spiral / SpiRobs-style continuum steering and the route tendon brick, and it reads as a wrist rather than a tip because four-column differential pull is a jointless two-axis bend. It is distinct from the suction-disc card, which is about the pad face; this one is about getting the pad to the surface and pointing it. Nichols 1959 reports no millimetre sizes for Echinocyamus, so the scales here come from Santos 2005 on two other species - flag that as a gap if the card is promoted. Print scale chosen as a short compliant wrist or finger segment (25-80 mm) drivable through four tendon lines. No FDM evidence; the only built version is a soft robot with unstated process.
