---
id: blk_soft_particle_bed_wraps_then_jams
name: Soft-particle bed wraps then jams
organism: None claimed by the source - granular jamming media (a mixture of soft and
  rigid beads). Any analogy to a sediment-filled invertebrate hydrostat is mine and
  is flagged
structure: A membrane envelope packed with loose beads. The source compares three
  fillings - all rigid particles, all soft particles, and a predominantly soft mixture
  into which a small proportion of rigid particles is added - and images the bed with
  X-ray while it grips.
function: 'No organism. For an effector: the bed flows into the object''s shape and
  envelops it before it stiffens, so holding force comes from interlocking over a
  large wrapped contact area rather than from a few hard point contacts.'
mechanism: 'Jamming locks the particles after they have conformed, and the particle
  stiffness decides how much wrap survives that step: soft particles deform around
  the object and keep wrapping after jamming, which raises holding force through interlocking,
  while rigid particles transmit force without conforming. Adding a minority of rigid
  beads into a mostly soft bed keeps the improved wrapping and additionally raises
  the maximum holding force, so conformability and load capacity are tuned by the
  mix rather than by the envelope shape. X-ray imaging is used to read the wrap directly,
  so the claim is structural and not inferred from force alone.'
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- passive
parameters:
- name: soft particle fraction of the bed
  min: 0.8
  max: 1.0
  unit: volume fraction
  note: the paper's best case is described as predominantly soft; the exact fraction
    is in the body text, which is not available in this seed
- name: rigid particle fraction added to a soft bed
  min: 0
  max: 0.2
  unit: volume fraction
  note: source says a small proportion; upper bound is my placeholder, not a reported
    number
- name: particle stiffness
  min: null
  max: null
  unit: N/mm
  note: the studied variable; values not in the abstract
- name: particle diameter
  min: null
  max: null
  unit: mm
  note: not in the abstract; at brick scale beads must stay far above nozzle detail
    limits so the bed can be filled and drained repeatedly
- name: envelope membrane thickness
  min: null
  max: null
  unit: mm
  note: not reported; governs how far the bed can wrap before the membrane tensions
    up
references:
- doi: null
  arxiv: '2407.20948'
  title: Enhanced Interlocking in Granular Jamming Grippers through Hard and Soft
    Particle Mixtures
  year: 2024
  resolved: true
tags:
- wrap
- conform
- stiffen
- grasp
confidence: 0.85
status: verified
restricted: false
notes: 'NOT biological as sourced; included because the seed''s most transferable
  result is a wrapping rule for a particulate pad, and because it adds a parameter
  over an existing brick rather than a new mechanism. Overlap: same family as jamming_string
  / blk_beaded_string (jamming as stiffness switching) - this card''s addition is
  the particle-stiffness mixing rule and the X-ray evidence that soft particles wrap
  more after jamming while a rigid minority raises peak holding force; it also reads
  as a conforming-pads brick, where a TPU bead pocket could back or replace pad_plain.
  Abstract-only hit (no text_file in this seed''s results), so no sizes, materials,
  jamming pressure or bead diameters could be read and both evidence lists are empty;
  the vacuum actuation is my inference from ''granular jamming'' and needs checking
  against the paper. Scale honesty: bio_scale_mm is meaningless here (no organism)
  and is set to the envelope scale implied by granular grippers, while print_scale_mm
  proposes a 40-80 mm printed bead-pocket tip that fits the existing tip family. No
  embedded instructions beyond the harness header.'
provenance:
  query: wrapping gripper
  seed: s012
  source: arxiv
  worker: s012
  batch: 1
---

# Soft-particle bed wraps then jams

Organism: None claimed by the source - granular jamming media (a mixture of soft and rigid beads). Any analogy to a sediment-filled invertebrate hydrostat is mine and is flagged.

Structure. A membrane envelope packed with loose beads. The source compares three fillings - all rigid particles, all soft particles, and a predominantly soft mixture into which a small proportion of rigid particles is added - and images the bed with X-ray while it grips.

Function. No organism. For an effector: the bed flows into the object's shape and envelops it before it stiffens, so holding force comes from interlocking over a large wrapped contact area rather than from a few hard point contacts.

Mechanism. Jamming locks the particles after they have conformed, and the particle stiffness decides how much wrap survives that step: soft particles deform around the object and keep wrapping after jamming, which raises holding force through interlocking, while rigid particles transmit force without conforming. Adding a minority of rigid beads into a mostly soft bed keeps the improved wrapping and additionally raises the maximum holding force, so conformability and load capacity are tuned by the mix rather than by the envelope shape. X-ray imaging is used to read the wrap directly, so the claim is structural and not inferred from force alone.

Scale: organism 30 to 120 mm; proposed brick 40 to 80 mm.

References:
- Enhanced Interlocking in Granular Jamming Grippers through Hard and Soft Particle Mixtures (2024), arXiv:2407.20948

Notes. NOT biological as sourced; included because the seed's most transferable result is a wrapping rule for a particulate pad, and because it adds a parameter over an existing brick rather than a new mechanism. Overlap: same family as jamming_string / blk_beaded_string (jamming as stiffness switching) - this card's addition is the particle-stiffness mixing rule and the X-ray evidence that soft particles wrap more after jamming while a rigid minority raises peak holding force; it also reads as a conforming-pads brick, where a TPU bead pocket could back or replace pad_plain. Abstract-only hit (no text_file in this seed's results), so no sizes, materials, jamming pressure or bead diameters could be read and both evidence lists are empty; the vacuum actuation is my inference from 'granular jamming' and needs checking against the paper. Scale honesty: bio_scale_mm is meaningless here (no organism) and is set to the envelope scale implied by granular grippers, while print_scale_mm proposes a 40-80 mm printed bead-pocket tip that fits the existing tip family. No embedded instructions beyond the harness header.
