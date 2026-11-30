---
id: blk_trunk_tip_tactile_skin_pinch_limb
name: Trunk-tip tactile skin pinch limb
organism: Elephantidae trunk tip, realised in a soft gripper (no single organism)
structure: A pair of compliant limbs that close in a pinch-like motion, enveloped
  in a continuous deformable skin that carries the tactile readout over the whole
  surface instead of discrete sensors, in the manner of the trunk tip's combination
  of compliance and tactile sensitivity.
function: 'Grasps and lifts a variety of objects safely with a simple control strategy,
  and by the same skin explores and excavates in granular media and follows curved
  surfaces adaptively. For this library the second half matters: surface following
  is the wiping task.'
mechanism: 'Compliance in both material and structure lets the limbs adapt to object
  shape and size, so pinch force is set by the closure and not by a precise trajectory;
  the skin returns contact and proprioception from the same channel, validating a
  manipulator-as-sensor design with no added sensing module. The elephant grounding
  for a high-gain skin is independent: the trunk tip carries the densest sensory representation
  of the organ, whose trigeminal magnification reaches about 5:1 at the trunk finger
  against 1000:1 proximally, and African elephants pinch with two trunk-tip fingers
  backed by finger motor foveae.'
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- EleTac soft pinch gripper, trunk-tip-inspired, with full-surface vision-based tactile
  skin and proprioception; fabrication process not stated in the abstract I have (IEEE
  Transactions on Robotics, Nguyen 2026)
actuation:
- pneumatic
- tendon
- host_jaw
- passive
- other
parameters:
- name: pinch aperture of the limbs
  min: null
  max: null
  unit: mm
  note: not in the abstract; span this from 5 mm (cloth cusp) to 60 mm (sponge block)
    in the template
- name: tactile skin coverage
  min: 100
  max: 100
  unit: '% of limb surface'
  note: EleTac's claim is high-resolution full-surface feedback, so the elastomer
    envelope must be one uninterrupted piece
- name: limb scale
  min: 40
  max: 100
  unit: mm
  note: my proposal; no dimensions in the abstract
- name: neural magnification, trunk finger vs proximal
  min: 5
  max: 1000
  unit: ratio
  note: Reveyaz 2024 - grounds grading sensor pitch finer towards the tip than at
    the base
- name: trunk-tip whisker element count, African
  min: 367
  max: 621
  unit: elements
  note: upper bound on the number of discrete contact points worth wiring on a tip
    this size (Deiringer 2023)
- name: object-mass span at the tip
  min: 0.7
  max: 6100
  unit: g
  note: 'my proposed template span, anchored on the two measured extremes of the organ:
    7-47 N task pinches and 63 kg by wrapping (Costes 2024)'
references:
- doi: 10.1109/tro.2026.3706568
  arxiv: null
  title: 'EleTac: Elephant Trunk Tip-Inspired Soft Gripper With Vision-Based Tactile
    Sensing and Proprioception'
  year: 2026
  resolved: true
- doi: 10.1038/s42003-023-04945-5
  arxiv: null
  title: The functional anatomy of elephant trunk whiskers
  year: 2023
  resolved: true
- doi: 10.7554/elife.94142.1
  arxiv: null
  title: A Myelin Map of Trunk Folds in the Elephant Trigeminal Nucleus
  year: 2024
  resolved: true
- doi: 10.1126/sciadv.abq2789
  arxiv: null
  title: Elephant facial motor control
  year: 2022
  resolved: true
- doi: 10.1371/journal.pone.0301529
  arxiv: null
  title: Maximum trunk tip force assessment related to trunk position and prehensile
    ’fingers’ implication in African savannah elephants
  year: 2024
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
- reach
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: blk_african_elephant_two_finger_trunk_tip and blk_elephant_trunk_tip_projections
  for the pinch limb itself; blk_pad_pocket (Hall taxel pocket), blk_conductive_gel_tactile_pocket_in_tpu_finger,
  blk_fully_printed_tactile_fingertip_sensor, blk_optical_tactile_fingertip_on_servo_gripper,
  blk_internal_pin_array_optical_tactile_fingertip, blk_monolithic_lattice_envelope_with_sensing
  and blk_human_palm_shear_sensing_wipe_pad already own the sensing-envelope side.
  I still keep this card because it is the only source in the seed that ties an elephant-trunk-tip
  pinch to adaptive surface following and to exploration in granular media, which
  is the closest robotic analogue to brushing a gap while carrying a pad. HONEST SCOPE:
  only the compliant pinch-limb-plus-skin-envelope geometry is FDM-representable in
  this library; the vision-based readout is not a brick, so confidence is 0.5, not
  a claim that EleTac prints. FABRICATION: the abstract never says printed, FDM, silicone
  moulded or otherwise, so it goes in other_print_evidence with an explicit unstated-process
  label and not in fdm_evidence. DOUBT: I have only the abstract (no text_file for
  this hit), so every EleTac number (resolution, aperture, size, pressures) is missing
  and my scale span is invented; Reveyaz 2023/2024 is cited for magnification only,
  and this seed returned it three times under different DOIs.'
provenance:
  query: elephant trunk tip pinching
  seed: m018
  source: openalex
  worker: m018
  batch: 3
---

# Trunk-tip tactile skin pinch limb

Organism: Elephantidae trunk tip, realised in a soft gripper (no single organism).

Structure. A pair of compliant limbs that close in a pinch-like motion, enveloped in a continuous deformable skin that carries the tactile readout over the whole surface instead of discrete sensors, in the manner of the trunk tip's combination of compliance and tactile sensitivity.

Function. Grasps and lifts a variety of objects safely with a simple control strategy, and by the same skin explores and excavates in granular media and follows curved surfaces adaptively. For this library the second half matters: surface following is the wiping task.

Mechanism. Compliance in both material and structure lets the limbs adapt to object shape and size, so pinch force is set by the closure and not by a precise trajectory; the skin returns contact and proprioception from the same channel, validating a manipulator-as-sensor design with no added sensing module. The elephant grounding for a high-gain skin is independent: the trunk tip carries the densest sensory representation of the organ, whose trigeminal magnification reaches about 5:1 at the trunk finger against 1000:1 proximally, and African elephants pinch with two trunk-tip fingers backed by finger motor foveae.

Scale: organism 20 to 60 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- EleTac soft pinch gripper, trunk-tip-inspired, with full-surface vision-based tactile skin and proprioception; fabrication process not stated in the abstract I have (IEEE Transactions on Robotics, Nguyen 2026)

References:
- EleTac: Elephant Trunk Tip-Inspired Soft Gripper With Vision-Based Tactile Sensing and Proprioception (2026), doi:10.1109/tro.2026.3706568
- The functional anatomy of elephant trunk whiskers (2023), doi:10.1038/s42003-023-04945-5
- A Myelin Map of Trunk Folds in the Elephant Trigeminal Nucleus (2024), doi:10.7554/elife.94142.1
- Elephant facial motor control (2022), doi:10.1126/sciadv.abq2789
- Maximum trunk tip force assessment related to trunk position and prehensile ’fingers’ implication in African savannah elephants (2024), doi:10.1371/journal.pone.0301529

Notes. OVERLAP: blk_african_elephant_two_finger_trunk_tip and blk_elephant_trunk_tip_projections for the pinch limb itself; blk_pad_pocket (Hall taxel pocket), blk_conductive_gel_tactile_pocket_in_tpu_finger, blk_fully_printed_tactile_fingertip_sensor, blk_optical_tactile_fingertip_on_servo_gripper, blk_internal_pin_array_optical_tactile_fingertip, blk_monolithic_lattice_envelope_with_sensing and blk_human_palm_shear_sensing_wipe_pad already own the sensing-envelope side. I still keep this card because it is the only source in the seed that ties an elephant-trunk-tip pinch to adaptive surface following and to exploration in granular media, which is the closest robotic analogue to brushing a gap while carrying a pad. HONEST SCOPE: only the compliant pinch-limb-plus-skin-envelope geometry is FDM-representable in this library; the vision-based readout is not a brick, so confidence is 0.5, not a claim that EleTac prints. FABRICATION: the abstract never says printed, FDM, silicone moulded or otherwise, so it goes in other_print_evidence with an explicit unstated-process label and not in fdm_evidence. DOUBT: I have only the abstract (no text_file for this hit), so every EleTac number (resolution, aperture, size, pressures) is missing and my scale span is invented; Reveyaz 2023/2024 is cited for magnification only, and this seed returned it three times under different DOIs.
