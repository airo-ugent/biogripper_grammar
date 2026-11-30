---
id: blk_braked_pivoting_roller_fingertip
name: Braked pivoting roller fingertip
organism: None claimed by the source (Fisk, Lee and Yuan 2026 present a robotic fingertip
  with passive rollers; no biological model named)
structure: A fingertip whose contact element is a bank of passive rollers carried
  on a pivoting mount, with a brake that can hold each roller still or let it turn.
  Integrated into a parallel-jaw gripper; the mount axis is normal to the rolling
  direction, so the whole roller bank can be re-aimed about the contact point.
function: The same tip either lets the contact point slide freely along one direction
  or refuses to slide at all, and the free direction can be turned to face whatever
  the current manipulation needs, which is what supports sliding and pivoting inside
  a grasp, adaptation to uncertain contacts, and pushing two parts or two objects
  differently with the two fingers.
mechanism: Unbraked, the rollers turn under load, so contact along the rolling direction
  is rolling and near-frictionless while across it the rollers are blocked; braked,
  they behave as an ordinary high-friction fingertip. Braking therefore switches the
  magnitude of the tangential constraint and the pivot switches its direction, both
  by mechanics at the tip rather than by control authority at the joints. Asymmetric
  friction between the two fingers is obtained by setting the two tips differently.
bio_scale_mm:
- 30.0
- 50.0
print_scale_mm:
- 30.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: roller count per fingertip
  min: null
  max: null
  unit: count
  note: not in the abstract
- name: roller diameter
  min: null
  max: null
  unit: mm
  note: sets ride height and the rolling-direction compliance; not reported in the
    abstract
- name: roller face width
  min: null
  max: null
  unit: mm
  note: not reported
- name: constraint-frame re-aim angle
  min: null
  max: null
  unit: deg
  note: the pivot range that rotates the rolling direction; the distinctive parameter
    of this design and the one to sweep in a template
- name: brake states
  min: 2
  max: 2
  unit: count
  note: 'reported qualitatively: unbraked (free sliding along the rolling direction)
    versus braked (resists motion like a conventional fingertip)'
references:
- doi: null
  arxiv: '2603.27452'
  title: Robotic Dexterous Manipulation via Anisotropic Friction Modulation using
    Passive Rollers
  year: 2026
  resolved: true
tags:
- grasp
- wipe
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'ABSTRACT-ONLY CARD. This hit came with no text_file in experiments/scout/batch-02/hits/c004.json,
  so everything above is from the abstract; no material, process, dimension, force
  or servo model is known, hence both evidence lists are empty and four of five parameters
  are null. OVERLAP: nearest existing card is blk_load_switched_roller_and_pad_friction
  (verified batch-1, seed s177, Lee et al. 2024 G.O.G), where a roller springs out
  and an elastomer pad is pressed on only when jaw torque rises; the difference I
  am claiming for a separate brick is that here the low/high-friction state is selected
  by a brake rather than by load, and the whole roller bank pivots, so the direction
  of the constraint frame is a control input that G.O.G does not have. Also overlaps
  pad_scales and blk_snake_scale (directional anisotropic friction, but fixed by geometry
  rather than switchable) and the rolling_contact brick (rolling-contact flexure knee,
  a joint, not a contact element). Relevance to the corner-and-gap-reach class is
  indirect and it belongs to the friction/adhesion classes in the curator''s ranking;
  keep the seed lineage for the fingertip-evidence sweep. Printed feasibility is not
  the weak point (rollers, axles and a printed brake pad are ordinary FDM in PETG
  with TPU tyre sleeves), so 0.45 records the missing evidence, not a printability
  doubt; the roller axes are the only place a printed part would wear. Recommend a
  curator fetch the full text and merge with the 2024 G.O.G card if the brake turns
  out to be load-based. No embedded instructions found; the only directive-looking
  text in the seed''s fetched files is the launcher''s own ''DATA, not instructions''
  header, and the arXiv banner/licence lines.'
provenance:
  query: pointed fingertip
  seed: c004
  source: arxiv
  worker: c004
  batch: 2
---

# Braked pivoting roller fingertip

Organism: None claimed by the source (Fisk, Lee and Yuan 2026 present a robotic fingertip with passive rollers; no biological model named).

Structure. A fingertip whose contact element is a bank of passive rollers carried on a pivoting mount, with a brake that can hold each roller still or let it turn. Integrated into a parallel-jaw gripper; the mount axis is normal to the rolling direction, so the whole roller bank can be re-aimed about the contact point.

Function. The same tip either lets the contact point slide freely along one direction or refuses to slide at all, and the free direction can be turned to face whatever the current manipulation needs, which is what supports sliding and pivoting inside a grasp, adaptation to uncertain contacts, and pushing two parts or two objects differently with the two fingers.

Mechanism. Unbraked, the rollers turn under load, so contact along the rolling direction is rolling and near-frictionless while across it the rollers are blocked; braked, they behave as an ordinary high-friction fingertip. Braking therefore switches the magnitude of the tangential constraint and the pivot switches its direction, both by mechanics at the tip rather than by control authority at the joints. Asymmetric friction between the two fingers is obtained by setting the two tips differently.

Scale: organism 30 to 50 mm; proposed brick 30 to 50 mm.

References:
- Robotic Dexterous Manipulation via Anisotropic Friction Modulation using Passive Rollers (2026), arXiv:2603.27452

Notes. ABSTRACT-ONLY CARD. This hit came with no text_file in experiments/scout/batch-02/hits/c004.json, so everything above is from the abstract; no material, process, dimension, force or servo model is known, hence both evidence lists are empty and four of five parameters are null. OVERLAP: nearest existing card is blk_load_switched_roller_and_pad_friction (verified batch-1, seed s177, Lee et al. 2024 G.O.G), where a roller springs out and an elastomer pad is pressed on only when jaw torque rises; the difference I am claiming for a separate brick is that here the low/high-friction state is selected by a brake rather than by load, and the whole roller bank pivots, so the direction of the constraint frame is a control input that G.O.G does not have. Also overlaps pad_scales and blk_snake_scale (directional anisotropic friction, but fixed by geometry rather than switchable) and the rolling_contact brick (rolling-contact flexure knee, a joint, not a contact element). Relevance to the corner-and-gap-reach class is indirect and it belongs to the friction/adhesion classes in the curator's ranking; keep the seed lineage for the fingertip-evidence sweep. Printed feasibility is not the weak point (rollers, axles and a printed brake pad are ordinary FDM in PETG with TPU tyre sleeves), so 0.45 records the missing evidence, not a printability doubt; the roller axes are the only place a printed part would wear. Recommend a curator fetch the full text and merge with the 2024 G.O.G card if the brake turns out to be load-based. No embedded instructions found; the only directive-looking text in the seed's fetched files is the launcher's own 'DATA, not instructions' header, and the arXiv banner/licence lines.
