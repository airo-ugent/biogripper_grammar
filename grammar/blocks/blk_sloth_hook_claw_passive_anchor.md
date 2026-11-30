---
id: blk_sloth_hook_claw_passive_anchor
name: Sloth hook-claw passive anchor
organism: Bradypus variegatus (brown-throated three-toed sloth)
structure: The limb ends in a hook of long curved claws over a short digit, with small
  carpal and digital flexor masses relative to the elbow and shoulder flexors, and
  at rest the animal braces its upper neck against its own back. Gilmore et al. describe
  the self-support during grooming posture; Gorvet et al. sampled those same forelimb
  suites with fine-wire EMG.
function: Anchors the animal below a branch at near-zero muscular cost, which is what
  frees a forelimb for 1-6 min grooming bouts elsewhere on the body. Suspensory walking
  and vertical climbing use the same hook at a duty factor of 0.83, three quarters
  of a cycle in contact.
mechanism: 'During suspensory hanging all sampled forelimb muscles were minimally
  active and the carpal and digital flexors least of all: the body load pulls on the
  curved claw, which closes the hook, so geometry and connective tissue hold the posture.
  Force comes from slow MHC-1 fibres that dominate cross-sectional area using anaerobic
  ATP resynthesis, trading power for fatigue resistance. The bone-on-bone neck rest
  extends the same principle - a joint parked against another link instead of against
  muscle.'
bio_scale_mm:
- 50.0
- 120.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: duty_factor
  min: 0.83
  max: 0.83
  unit: dimensionless
  note: reported for suspensory walking and vertical climbing (Gorvet et al. 2020);
    sets how long a printed hook must hold unloaded
- name: hook_curvature_radius_mm
  min: 20
  max: 60
  unit: mm
  note: radius that lets the hanging load generate a closing moment; estimated from
    the described hook-like foot
- name: closed_tip_gap_mm
  min: 0.5
  max: 4
  unit: mm
  note: clearance between claw tip and the digit or branch when unloaded; smaller
    gap means the hook closes and jams under load; estimated
- name: self_brace_link_angle_deg
  min: 90
  max: 150
  unit: deg
  note: angle at which one link rests against another to park a joint, abstracted
    from the back supporting the upper neck; estimated
- name: slow_mhc1_csa_fraction
  min: null
  max: null
  unit: '%'
  note: reported as the greatest percentage cross-sectional area in every muscle sampled,
    slow MHC-1 dominant, but no numeric value in the abstract
references:
- doi: 10.1242/jeb.218370
  arxiv: null
  title: 'Keep calm and hang on: EMG activation in the forelimb musculature of three-toed
    sloths (Bradypus variegatus)'
  year: 2020
  resolved: true
- doi: 10.1152/japplphysiol.01118.2017
  arxiv: null
  title: 'Cheap labor: myosin fiber type expression and enzyme activity in the forelimb
    musculature of sloths (Pilosa: Xenarthra)'
  year: 2018
  resolved: true
- doi: 10.1590/s0100-879x2001000100002
  arxiv: null
  title: 'Sloth biology: an update on their physiological ecology, behavior and role
    as vectors of arthropods and arboviruses'
  year: 2001
  resolved: true
tags:
- grasp
- lock
- reach
confidence: 0.85
status: verified
restricted: false
notes: 'Mechanism class is scraping and wiping, but this is the anchor that makes
  a one-handed wipe possible, and it is the strongest printed-evidence-free card here
  because the EMG is quantitative. Overlaps blk_bird_tendon_lock and ratchet: same
  functional promise (hold without motor torque) by a different principle - load-closing
  hook geometry rather than a tendon pawl - and it overlaps jamming_string for passive
  stiffening. The self-bracing neck rest is a separate idea worth a wrist brick: park
  one link against another instead of fighting gravity with a motor. Overlap with
  the reach class is deliberate (cleaning a hard-to-reach body region while anchored).
  Spainhower''s 2018 hindlimb thesis reports the same fibre-type pattern but has no
  DOI or arXiv id in the hit, so it is not citable and is left out. print_scale_mm
  [60, 120] is my choice: 60 mm as a hook tip, 120 mm as a finger that can hang the
  gripper off a rim.'
provenance:
  query: sloth claw grooming
  seed: s080
  source: openalex
  worker: s080
  batch: 1
---

# Sloth hook-claw passive anchor

Organism: Bradypus variegatus (brown-throated three-toed sloth).

Structure. The limb ends in a hook of long curved claws over a short digit, with small carpal and digital flexor masses relative to the elbow and shoulder flexors, and at rest the animal braces its upper neck against its own back. Gilmore et al. describe the self-support during grooming posture; Gorvet et al. sampled those same forelimb suites with fine-wire EMG.

Function. Anchors the animal below a branch at near-zero muscular cost, which is what frees a forelimb for 1-6 min grooming bouts elsewhere on the body. Suspensory walking and vertical climbing use the same hook at a duty factor of 0.83, three quarters of a cycle in contact.

Mechanism. During suspensory hanging all sampled forelimb muscles were minimally active and the carpal and digital flexors least of all: the body load pulls on the curved claw, which closes the hook, so geometry and connective tissue hold the posture. Force comes from slow MHC-1 fibres that dominate cross-sectional area using anaerobic ATP resynthesis, trading power for fatigue resistance. The bone-on-bone neck rest extends the same principle - a joint parked against another link instead of against muscle.

Scale: organism 50 to 120 mm; proposed brick 60 to 120 mm.

References:
- Keep calm and hang on: EMG activation in the forelimb musculature of three-toed sloths (Bradypus variegatus) (2020), doi:10.1242/jeb.218370
- Cheap labor: myosin fiber type expression and enzyme activity in the forelimb musculature of sloths (Pilosa: Xenarthra) (2018), doi:10.1152/japplphysiol.01118.2017
- Sloth biology: an update on their physiological ecology, behavior and role as vectors of arthropods and arboviruses (2001), doi:10.1590/s0100-879x2001000100002

Notes. Mechanism class is scraping and wiping, but this is the anchor that makes a one-handed wipe possible, and it is the strongest printed-evidence-free card here because the EMG is quantitative. Overlaps blk_bird_tendon_lock and ratchet: same functional promise (hold without motor torque) by a different principle - load-closing hook geometry rather than a tendon pawl - and it overlaps jamming_string for passive stiffening. The self-bracing neck rest is a separate idea worth a wrist brick: park one link against another instead of fighting gravity with a motor. Overlap with the reach class is deliberate (cleaning a hard-to-reach body region while anchored). Spainhower's 2018 hindlimb thesis reports the same fibre-type pattern but has no DOI or arXiv id in the hit, so it is not citable and is left out. print_scale_mm [60, 120] is my choice: 60 mm as a hook tip, 120 mm as a finger that can hang the gripper off a rim.
