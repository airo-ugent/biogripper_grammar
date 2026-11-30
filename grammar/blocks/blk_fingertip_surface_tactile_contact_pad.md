---
id: blk_fingertip_surface_tactile_contact_pad
name: Fingertip-surface tactile contact pad
organism: Homo sapiens (fingertip digital pulp, with receptors seated just under the
  friction-ridge surface that makes contact)
structure: A thin tough skin over a compliant fingertip core, with the sensitive elements
  close to the surface that actually touches the object. RealDexUMI puts a piezoresistive
  array in every fingertip of its hand module and TacUMI puts visuo-tactile sensors
  at the tips of a handheld gripper jaw.
function: In the hand, the pulp reports contact, slip and force exactly where contact
  happens, which is what lets grip force be graded on fragile things. In a gripper,
  contact is observed on the same surface used during execution, so the policy need
  not infer contact from vision alone.
mechanism: 'A soft layer carries normal and shear deflection down to the sensing element
  a short distance below it, so pad thickness trades sensitivity against wear and
  against the print''s own squish. The measured payoff: dropping the tactile channel
  from RealDexUMI''s observation lowers mean task success from 88.75% to 70.00%, with
  the loss concentrated in plug insertion and picking thin objects, the contact states
  a wrist camera cannot see.'
bio_scale_mm:
- 10.0
- 18.0
print_scale_mm:
- 12.0
- 24.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: skin thickness over the sensing element
  min: 0.4
  max: 2.5
  unit: mm
  note: proposal for a printed soft skin; the sources give no layer thickness, and
    this is the sensitivity-versus-wear knob
- name: pad footprint width
  min: 10
  max: 20
  unit: mm
  note: proposal matched to a cobot fingertip; RealDexUMI gives no sensor or fingertip
    dimensions
- name: taxel pitch
  min: 2
  max: 6
  unit: mm
  note: proposal; array pitch not reported by either source
- name: sensing modality
  min: null
  max: null
  unit: null
  note: 'sourced: piezoresistive tactile array per fingertip (RealDexUMI); ViTac visuo-tactile
    sensors plus a force-torque sensor in a compact gripper (TacUMI)'
- name: tactile ablation gain
  min: 18
  max: 19
  unit: '% absolute task success'
  note: 'sourced: 88.75% with tactile versus 70.00% without it (RealDexUMI), which
    is the case for spending pad volume on a sensor pocket'
references:
- doi: null
  arxiv: '2606.06033'
  title: 'RealDexUMI: A Wearable Universal Manipulation Interface for Dexterous Robot
    Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2601.14550'
  title: 'TacUMI: A Multi-Modal Universal Manipulation Interface for Contact-Rich
    Tasks'
  year: 2026
  resolved: true
tags:
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: pad_pocket (Hall taxel pocket with Halberd header), blk_mammalian_fingertip_digital_pulp
  and blk_bump_and_uvula_printed_force_pocket already cover a sensor buried under
  a printed pad. What this card adds is two independent 2026 robot implementations
  that fix the sensing to the deployable contact surface, and one measured number
  for what that placement buys (88.75 to 70% success when tactile is removed), which
  is evidence for a standard sensor-pocket geometry across the pad family rather than
  a new mechanism. TacUMI is cited from its abstract only; no full text was available
  for it. No print evidence in either source, so both evidence lists are empty. Confidence
  is moderate: the pad geometry itself prints trivially in TPU, but the mechanism
  is only complete with embedded sensing, which FDM cannot produce.'
provenance:
  query: Universal Manipulation Interface
  seed: v008
  source: arxiv
  worker: v008
  batch: 2
---

# Fingertip-surface tactile contact pad

Organism: Homo sapiens (fingertip digital pulp, with receptors seated just under the friction-ridge surface that makes contact).

Structure. A thin tough skin over a compliant fingertip core, with the sensitive elements close to the surface that actually touches the object. RealDexUMI puts a piezoresistive array in every fingertip of its hand module and TacUMI puts visuo-tactile sensors at the tips of a handheld gripper jaw.

Function. In the hand, the pulp reports contact, slip and force exactly where contact happens, which is what lets grip force be graded on fragile things. In a gripper, contact is observed on the same surface used during execution, so the policy need not infer contact from vision alone.

Mechanism. A soft layer carries normal and shear deflection down to the sensing element a short distance below it, so pad thickness trades sensitivity against wear and against the print's own squish. The measured payoff: dropping the tactile channel from RealDexUMI's observation lowers mean task success from 88.75% to 70.00%, with the loss concentrated in plug insertion and picking thin objects, the contact states a wrist camera cannot see.

Scale: organism 10 to 18 mm; proposed brick 12 to 24 mm.

References:
- RealDexUMI: A Wearable Universal Manipulation Interface for Dexterous Robot Learning (2026), arXiv:2606.06033
- TacUMI: A Multi-Modal Universal Manipulation Interface for Contact-Rich Tasks (2026), arXiv:2601.14550

Notes. Overlap: pad_pocket (Hall taxel pocket with Halberd header), blk_mammalian_fingertip_digital_pulp and blk_bump_and_uvula_printed_force_pocket already cover a sensor buried under a printed pad. What this card adds is two independent 2026 robot implementations that fix the sensing to the deployable contact surface, and one measured number for what that placement buys (88.75 to 70% success when tactile is removed), which is evidence for a standard sensor-pocket geometry across the pad family rather than a new mechanism. TacUMI is cited from its abstract only; no full text was available for it. No print evidence in either source, so both evidence lists are empty. Confidence is moderate: the pad geometry itself prints trivially in TPU, but the mechanism is only complete with embedded sensing, which FDM cannot produce.
