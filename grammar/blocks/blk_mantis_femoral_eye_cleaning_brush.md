---
id: blk_mantis_femoral_eye_cleaning_brush
name: Mantis femoral eye-cleaning brush
organism: Sphodromantis lineola (African praying mantis)
structure: A brush of setae carried on the femur of a raptorial foreleg, bearing mechanosensory
  sensilla, swept across the convex surface of the eye as part of a stereotyped grooming
  sequence.
function: Wipes and cleans the compound eye, and the wider sequence it belongs to
  removes foreign material and pathogens from the body surface in a head-to-tail order.
  Cleaning the eye also keeps visual input usable, in the same way grooming keeps
  antennal sensilla and tarsal attachment pads working.
mechanism: 'A compliant bristle pad that conforms to a convex workpiece while the
  leg sweep supplies the shear - contact quality comes from bristle buckling, not
  from a matched rigid shell. The movement is open-loop: mantises whose femoral brush
  was surgically removed still performed the eye-cleaning movement, so placement is
  set by leg kinematics rather than by feedback from the brush. The system is nevertheless
  plastic elsewhere in the repertoire - antennal grooming switched to the contralateral
  foreleg after damage - so a single organ can be lost while the task survives on
  the other side.'
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: brush pad length
  min: 25
  max: 60
  unit: mm
  note: proposed; no mantis morphometry in the sources
- name: brush pad width
  min: 8
  max: 25
  unit: mm
  note: proposed
- name: bristle length
  min: 2
  max: 10
  unit: mm
  note: proposed; long enough to conform to a convex surface at low normal load, which
    is the whole point of a brush over a pad
- name: backing curvature radius
  min: 10
  max: 60
  unit: mm
  note: proposed; the biological target is a convex eye, a printed brick should carry
    the workpiece radius
- name: sweep stroke
  min: 10
  max: 50
  unit: mm
  note: proposed; control is open-loop, so stroke geometry alone sets coverage
- name: normal load
  min: null
  max: null
  unit: N
  note: not reported
- name: redundant brush units per gripper
  min: 2
  max: 2
  unit: count
  note: contralateral-leg substitution after local damage (Zhukovskaya 2013) argues
    for a matched pair of brush bricks
references:
- doi: 10.3390/insects4040609
  arxiv: null
  title: Grooming Behavior as a Mechanism of Insect Disease Defense
  year: 2013
  resolved: true
tags:
- brush
- wipe
- clean
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Overlaps pad_bristle; distinct contribution is the open-loop result (the sweep
  survives brush removal), which says a printed wiping brush does not need sensing
  at the bristles and can be a cheap sacrificial tip. Also a curved/concave-surface
  wiping lead for the scraping-and-wiping class. WEAK EVIDENCE: this rests on one
  sentence about Sphodromantis lineola inside a review; no dimensions, hair counts
  or forces, so bio_scale_mm [3-15] is my own guess from a large mantis and should
  not be quoted as source-reported. A curator needs the primary paper behind the surgical-brush-removal
  study (review reference 108) before this becomes a template. No printed version.
  No embedded instructions found.'
provenance:
  query: honeybee pollen brush hairs grooming
  seed: s084
  source: openalex
  worker: s084
  batch: 1
---

# Mantis femoral eye-cleaning brush

Organism: Sphodromantis lineola (African praying mantis).

Structure. A brush of setae carried on the femur of a raptorial foreleg, bearing mechanosensory sensilla, swept across the convex surface of the eye as part of a stereotyped grooming sequence.

Function. Wipes and cleans the compound eye, and the wider sequence it belongs to removes foreign material and pathogens from the body surface in a head-to-tail order. Cleaning the eye also keeps visual input usable, in the same way grooming keeps antennal sensilla and tarsal attachment pads working.

Mechanism. A compliant bristle pad that conforms to a convex workpiece while the leg sweep supplies the shear - contact quality comes from bristle buckling, not from a matched rigid shell. The movement is open-loop: mantises whose femoral brush was surgically removed still performed the eye-cleaning movement, so placement is set by leg kinematics rather than by feedback from the brush. The system is nevertheless plastic elsewhere in the repertoire - antennal grooming switched to the contralateral foreleg after damage - so a single organ can be lost while the task survives on the other side.

Scale: organism 3 to 15 mm; proposed brick 25 to 60 mm.

References:
- Grooming Behavior as a Mechanism of Insect Disease Defense (2013), doi:10.3390/insects4040609

Notes. Overlaps pad_bristle; distinct contribution is the open-loop result (the sweep survives brush removal), which says a printed wiping brush does not need sensing at the bristles and can be a cheap sacrificial tip. Also a curved/concave-surface wiping lead for the scraping-and-wiping class. WEAK EVIDENCE: this rests on one sentence about Sphodromantis lineola inside a review; no dimensions, hair counts or forces, so bio_scale_mm [3-15] is my own guess from a large mantis and should not be quoted as source-reported. A curator needs the primary paper behind the surgical-brush-removal study (review reference 108) before this becomes a template. No printed version. No embedded instructions found.
