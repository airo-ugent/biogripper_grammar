---
id: blk_magnet_clamped_interchangeable_bristle
name: Magnet-clamped interchangeable bristle base
organism: None reported (synthetic fastening; the detachable cap parallels an arthropod
  sclerite sitting on its membrane, loosely)
structure: Two printed shells, a bristle-carrying base and a cover cap, each with
  matching cylindrical slots at opposite ends of the body's long axis, holding small
  cylinder neodymium magnets; the smaller circular body uses screws and a locating
  notch for the same job.
function: It closes the assembly with no visible fasteners and lets the whole bristle
  base be swapped for another gait in seconds, while the cap's low side wall partly
  shrouds the bristles to keep the body stable in motion.
mechanism: 'The clamp resists peeling by magnet shear across two diametrically opposed
  slots, so the pair fixes rotation as well as separation; a screw version does the
  same with hardware but blocks quick change. The shroud is a second function of the
  same wall: its remaining height below the cap rim sets how much of each bristle
  is free to bend, i.e. an engagement-length stop that stops the brush snagging in
  a gap.'
bio_scale_mm:
- 25.0
- 90.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence:
- Base and cap with magnet and screw slots printed in PLA by FDM (Flying Bear Ghost
  5), Dmitriev et al. 2023 (arXiv 2305.13510)
other_print_evidence: []
actuation:
- passive
parameters:
- name: magnet count
  min: 2
  max: 2
  unit: count
  note: at opposite ends of the larger axis
- name: magnet diameter and height
  min: null
  max: null
  unit: mm
  note: cylindrical magnets are specified but both numerals are dropped in our extract
- name: cap wall thickness
  min: 1.2
  max: 2.4
  unit: mm
  note: PROPOSED; source states a wall thickness, numeral lost
- name: shroud height below cap rim
  min: 1
  max: 8
  unit: mm
  note: PROPOSED; this is the bristle engagement-length stop, so it is the real brush-depth
    knob
- name: pillar height from base to cap top
  min: null
  max: null
  unit: mm
  note: reported in the source but not legible; sets the whole head stack-up
- name: slot clearance for printed magnet pocket
  min: 0.15
  max: 0.4
  unit: mm
  note: PROPOSED print allowance, our own template value, not from the paper
references:
- doi: 10.1109/access.2025.3640538
  arxiv: '2305.13510'
  title: 'Swarmodroid & AMPy: Reconfigurable Bristle-Bots and Software Package for
    Robotic Active Matter Studies'
  year: 2023
  resolved: true
tags:
- brush
- clean
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps the mount/tip edge of the library (iso50, rm49, rq85_finger, and
  the pad_* tips) rather than any biological brick: the new content is a quick-change
  brush head plus the shroud-as-depth-stop, which no existing bristle card mentions.
  Lowest confidence here because magnet pockets want a rigid PETG/PLA plate and pull
  out of TPU, and because the source never tests swapping bristle bases on a gripper
  load path - it is a swarm-robot convenience. Flagged for the orchestrator as a fastening
  idea, not a mechanism.'
provenance:
  query: printed bristles
  seed: t007
  source: arxiv
  worker: t007
  batch: 2
---

# Magnet-clamped interchangeable bristle base

Organism: None reported (synthetic fastening; the detachable cap parallels an arthropod sclerite sitting on its membrane, loosely).

Structure. Two printed shells, a bristle-carrying base and a cover cap, each with matching cylindrical slots at opposite ends of the body's long axis, holding small cylinder neodymium magnets; the smaller circular body uses screws and a locating notch for the same job.

Function. It closes the assembly with no visible fasteners and lets the whole bristle base be swapped for another gait in seconds, while the cap's low side wall partly shrouds the bristles to keep the body stable in motion.

Mechanism. The clamp resists peeling by magnet shear across two diametrically opposed slots, so the pair fixes rotation as well as separation; a screw version does the same with hardware but blocks quick change. The shroud is a second function of the same wall: its remaining height below the cap rim sets how much of each bristle is free to bend, i.e. an engagement-length stop that stops the brush snagging in a gap.

Scale: organism 25 to 90 mm; proposed brick 40 to 100 mm.

FDM evidence:
- Base and cap with magnet and screw slots printed in PLA by FDM (Flying Bear Ghost 5), Dmitriev et al. 2023 (arXiv 2305.13510)

References:
- Swarmodroid & AMPy: Reconfigurable Bristle-Bots and Software Package for Robotic Active Matter Studies (2023), doi:10.1109/access.2025.3640538

Notes. Overlaps the mount/tip edge of the library (iso50, rm49, rq85_finger, and the pad_* tips) rather than any biological brick: the new content is a quick-change brush head plus the shroud-as-depth-stop, which no existing bristle card mentions. Lowest confidence here because magnet pockets want a rigid PETG/PLA plate and pull out of TPU, and because the source never tests swapping bristle bases on a gripper load path - it is a swarm-robot convenience. Flagged for the orchestrator as a fastening idea, not a mechanism.
