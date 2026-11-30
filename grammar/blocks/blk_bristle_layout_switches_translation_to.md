---
id: blk_bristle_layout_switches_translation_to
name: Bristle layout switches translation to spin
organism: None reported (synthetic vibration bristle-bot; annelid setae and arthropod
  leg bristles are the biological analogue)
structure: A thin printed plate whose underside carries several short bristles, all
  tilted the same way off the surface normal. The identical bristles are placed either
  in two straight rows across the plate or in one closed loop around the plate rim.
function: It decides whether the vibrating body drives in a straight line or spins
  on the spot, with no change to the drive electronics and no change to the bristles.
  For a gripper it turns a passive tip into either a pusher or a rotating scrubber
  purely by re-laying the bristle field.
mechanism: Because each bristle is inclined, the oscillating load on it sticks and
  slips asymmetrically, so every vibration cycle delivers a net shear impulse along
  the tilt direction. In straight rows those impulses add to one translation; arranged
  around the rim each impulse acts on a moment arm and they sum into a torque, with
  the tilt sign selecting clockwise or counter-clockwise. The chosen tilt is an optimum,
  not a free variable - the source picks the angle that gave the highest angular velocity.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- Cap, base and inclined bristles of the Swarmodroid bristle-bot, PLA, FDM on a Flying
  Bear Ghost 5, Dmitriev et al. 2023 (arXiv 2305.13510)
other_print_evidence: []
actuation:
- other
- passive
- host_jaw
parameters:
- name: bristle inclination from surface normal
  min: null
  max: null
  unit: deg
  note: one optimum per bristle material; the numeral is missing from our extract,
    do not copy a value from elsewhere
- name: number of bristle sets
  min: 2
  max: 3
  unit: count
  note: two rows give efficient translation; the oval base has three grooves and the
    two outermost suffice
- name: bristle set pattern
  min: null
  max: null
  unit: null
  note: two straight parallel rows (translation) versus one closed rim loop (spin);
    binary switch, not a scale
- name: tilt sign
  min: null
  max: null
  unit: null
  note: slope direction alone sets spin chirality
- name: plate diameter, rim-loop version
  min: 30
  max: 90
  unit: mm
  note: PROPOSED fingertip-brush range for our gripper, not a source value
- name: bristle free length
  min: 3
  max: 15
  unit: mm
  note: PROPOSED; sets how far the brush reaches into a gap before it stalls
- name: bristles per rim loop
  min: null
  max: null
  unit: count
  note: not legible in our extract; scales torque roughly linearly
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
- scrape
confidence: 0.7
status: merged
restricted: false
notes: 'OVERLAP with blk_angled_bristle_array_anisotropic (same underlying tilted-bristle
  anisotropic friction); this card adds the FDM PLA build and, more importantly, the
  layout switch rows-vs-rim-loop and chirality-from-tilt-sign, which that brick does
  not carry. Also related to blk_diameter_graded_bristle_sets_steer_by, where the
  control knob is frequency/diameter rather than array geometry. SCALE CAVEAT: bio_scale_mm
  is my bracket for a coin-to-palm-sized bristle-bot footprint, not a reported figure
  - every numeral inside units is dropped in experiments/scout/batch-02/hits/t007/00.txt
  (e.g. ''a single bristle has dimensions of mm''), verified by a digit+unit grep
  with zero hits. print_scale_mm chosen as a fingertip brush plate a cobot gripper
  can press into a corner. The mechanism is synthetic engineering, so the organism
  field is honest rather than forced.'
provenance:
  query: printed bristles
  seed: t007
  source: arxiv
  worker: t007
  batch: 2
---

# Bristle layout switches translation to spin

Organism: None reported (synthetic vibration bristle-bot; annelid setae and arthropod leg bristles are the biological analogue).

Structure. A thin printed plate whose underside carries several short bristles, all tilted the same way off the surface normal. The identical bristles are placed either in two straight rows across the plate or in one closed loop around the plate rim.

Function. It decides whether the vibrating body drives in a straight line or spins on the spot, with no change to the drive electronics and no change to the bristles. For a gripper it turns a passive tip into either a pusher or a rotating scrubber purely by re-laying the bristle field.

Mechanism. Because each bristle is inclined, the oscillating load on it sticks and slips asymmetrically, so every vibration cycle delivers a net shear impulse along the tilt direction. In straight rows those impulses add to one translation; arranged around the rim each impulse acts on a moment arm and they sum into a torque, with the tilt sign selecting clockwise or counter-clockwise. The chosen tilt is an optimum, not a free variable - the source picks the angle that gave the highest angular velocity.

Scale: organism 20 to 80 mm; proposed brick 30 to 90 mm.

FDM evidence:
- Cap, base and inclined bristles of the Swarmodroid bristle-bot, PLA, FDM on a Flying Bear Ghost 5, Dmitriev et al. 2023 (arXiv 2305.13510)

References:
- Swarmodroid & AMPy: Reconfigurable Bristle-Bots and Software Package for Robotic Active Matter Studies (2023), doi:10.1109/access.2025.3640538

Notes. OVERLAP with blk_angled_bristle_array_anisotropic (same underlying tilted-bristle anisotropic friction); this card adds the FDM PLA build and, more importantly, the layout switch rows-vs-rim-loop and chirality-from-tilt-sign, which that brick does not carry. Also related to blk_diameter_graded_bristle_sets_steer_by, where the control knob is frequency/diameter rather than array geometry. SCALE CAVEAT: bio_scale_mm is my bracket for a coin-to-palm-sized bristle-bot footprint, not a reported figure - every numeral inside units is dropped in experiments/scout/batch-02/hits/t007/00.txt (e.g. 'a single bristle has dimensions of mm'), verified by a digit+unit grep with zero hits. print_scale_mm chosen as a fingertip brush plate a cobot gripper can press into a corner. The mechanism is synthetic engineering, so the organism field is honest rather than forced.
