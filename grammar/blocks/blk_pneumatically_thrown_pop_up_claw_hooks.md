---
id: blk_pneumatically_thrown_pop_up_claw_hooks
name: Pneumatically thrown pop-up claw hooks
organism: Felis catus (domestic cat) retractable claw with digital pad, combined with
  insect pretarsal hooks
structure: A rigid pop-up hook linkage designed on the principle of cat claw extension,
  mounted on a spring-reinforced flexible pneumatic actuator and paired with a flexible
  cup standing in for the soft paw pad.
function: Gives a soft robot dependable attachment on both smooth and rough surfaces,
  and the same device is used for grasping and for supported walking.
mechanism: Pressurising the actuator bends it, and that bending stroke drives the
  linkage out to a deployed position where the rigid hooks catch on surface asperities
  instead of relying on the contact material. The compliant pad element does the smooth-surface
  job, so the two are sized to work together, and the reported attachment on rough
  substrates comes from hook locking acting in concert with pad adhesion. The authors
  build a kinematic model of the actuator to set the deployment geometry, and the
  hooks themselves are rigid rather than friction-dependent.
bio_scale_mm:
- 10.0
- 45.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- prototype of the hybrid claw-hook and suction-cup actuator, materials and process
  not stated in the abstract, Wang et al. 2024
actuation:
- pneumatic
- passive
- vacuum
parameters:
- name: hook deployment stroke
  min: null
  max: null
  unit: mm
  note: governed by the actuator bending model; no value in the abstract
- name: actuator bending angle at full hook deployment
  min: null
  max: null
  unit: degrees
  note: not reported in the abstract
- name: operating pressure
  min: null
  max: null
  unit: MPa
  note: not reported in the abstract
- name: substrate classes served
  min: 2
  max: 2
  unit: classes
  note: smooth (pad) and rough (hook lock); the hybrid exists precisely because neither
    covers both
references:
- doi: 10.1088/1748-3190/ad3ff7
  arxiv: null
  title: Design of an actuator with bionic claw hook–suction cup hybrid structure
    for soft robot
  year: 2024
  resolved: true
tags:
- adhere
- lock
- grasp
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract only - no text_file, so every geometric parameter is null and the
  entry is a design pointer rather than a template. Overlaps blk_cat_paw_claw_and_pad_climbing_grip
  (cat claw plus pad), blk_claw_hook_and_pad_substrate_switch (substrate switching
  between hook and pad) and blk_actively_retractable_setae_friction_gate (actively
  deployed friction elements). Scope warning for this batch: the pad half of the device
  is a SUCTION cup, so only the pop-up hook linkage qualifies for the ''adhesion and
  friction without vacuum'' class; if the brick keeps the pad it needs a pneumatic
  or vacuum supply, which is why ''vacuum'' appears in actuation. bio_scale_mm is
  my estimate for a cat''s claw sheath and digital pad; the source reports no biology
  dimensions. The hook linkage is rigid and the bellows elastomeric, so a printed
  version is plausible in PETG plus TPU but nothing here proves FDM, and confidence
  is accordingly low.'
provenance:
  query: fly pulvilli claw attachment rough surface
  seed: b008
  source: s2
  worker: b008
  batch: 3
---

# Pneumatically thrown pop-up claw hooks

Organism: Felis catus (domestic cat) retractable claw with digital pad, combined with insect pretarsal hooks.

Structure. A rigid pop-up hook linkage designed on the principle of cat claw extension, mounted on a spring-reinforced flexible pneumatic actuator and paired with a flexible cup standing in for the soft paw pad.

Function. Gives a soft robot dependable attachment on both smooth and rough surfaces, and the same device is used for grasping and for supported walking.

Mechanism. Pressurising the actuator bends it, and that bending stroke drives the linkage out to a deployed position where the rigid hooks catch on surface asperities instead of relying on the contact material. The compliant pad element does the smooth-surface job, so the two are sized to work together, and the reported attachment on rough substrates comes from hook locking acting in concert with pad adhesion. The authors build a kinematic model of the actuator to set the deployment geometry, and the hooks themselves are rigid rather than friction-dependent.

Scale: organism 10 to 45 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- prototype of the hybrid claw-hook and suction-cup actuator, materials and process not stated in the abstract, Wang et al. 2024

References:
- Design of an actuator with bionic claw hook–suction cup hybrid structure for soft robot (2024), doi:10.1088/1748-3190/ad3ff7

Notes. Abstract only - no text_file, so every geometric parameter is null and the entry is a design pointer rather than a template. Overlaps blk_cat_paw_claw_and_pad_climbing_grip (cat claw plus pad), blk_claw_hook_and_pad_substrate_switch (substrate switching between hook and pad) and blk_actively_retractable_setae_friction_gate (actively deployed friction elements). Scope warning for this batch: the pad half of the device is a SUCTION cup, so only the pop-up hook linkage qualifies for the 'adhesion and friction without vacuum' class; if the brick keeps the pad it needs a pneumatic or vacuum supply, which is why 'vacuum' appears in actuation. bio_scale_mm is my estimate for a cat's claw sheath and digital pad; the source reports no biology dimensions. The hook linkage is rigid and the bellows elastomeric, so a printed version is plausible in PETG plus TPU but nothing here proves FDM, and confidence is accordingly low.
