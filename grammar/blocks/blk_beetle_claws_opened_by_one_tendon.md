---
id: blk_beetle_claws_opened_by_one_tendon
name: Beetle claws opened by one tendon
organism: 'Mecynorhina torquata (groove-headed flower beetle, Scarabaeidae), pretarsus:
  paired claws and the unguitractor tendon'
structure: Two hard, sharply pointed, curved claws splayed left and right at the end
  of the tarsus, joined at a common flexed base. A single internal tendon runs in
  between them to that base, and elastic cuticular tissue holds them apart and swung
  up when the tendon is relaxed.
function: It is the beetle's attachment organ where its soft pads cannot work, gripping
  mesh, wool and plant surfaces. Because only one muscle drives it, the claw pair
  can attach and detach within a single step without an antagonistic muscle.
mechanism: 'The tendon enters between the two claw bases, so pulling it simultaneously
  draws the claws apart and rotates their tips downwards into the substrate: one input
  is a deploy command, and the bent, tension-stiffened tarsus holds them there. Release
  is passive - the elastic pretarsal body unloads and swings the tips back out of
  the asperity, which is why the beetle clears a mesh hole without struggling. The
  authors reproduced exactly this with a string and compression-spring mechanism that
  opened and rotated the claws on string pull and returned them when the string was
  released, switched by one AX12A servo.'
bio_scale_mm:
- 1.0
- 4.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Artificial pretarsus (two claws on a string-driven hinge) built as the distal element
  of the ABS tarsus printed on an ANYCUBIC Photon Mono (resin MSLA), pulled by string
  against 0.54 N/mm steel springs, Tran-Ngoc 2022
actuation:
- tendon
- passive
- servo
parameters:
- name: claw_count
  min: 2
  max: 2
  unit: count
  note: paired pretarsal claws, diverging left and right
- name: control_inputs
  min: 1
  max: 1
  unit: tendon
  note: a single cable opens, rotates down and holds the claws; release is passive
- name: return_spring_rate
  min: 0.54
  max: 0.54
  unit: N/mm
  note: spring standing in for the elastic pretarsal return; outer diameter 4.5 mm
- name: target_rod_dia_mm
  min: 5
  max: 5
  unit: mm
  note: stainless rod the claws were hooked on while measuring vertical and hooking
    force
- name: target_mesh_spacing_mm
  min: 2
  max: 25
  unit: mm
  note: 2 mm hexagonal polyester mesh (beetle) to 25 mm nylon square mesh (robot)
- name: deploy_rotation_deg
  min: null
  max: null
  unit: deg
  note: claws open and rotate downwards on pull; the rotation angle is not reported
    numerically
- name: hook_force_N
  min: null
  max: null
  unit: N
  note: measured on a SAUTER FH100 gauge (0-100 N range, 0.05 N resolution) up to
    claw slip or tarsus failure; the magnitudes lie past the 20k-character excerpt
    available here
- name: asperity_rule_ratio
  min: 1
  max: null
  unit: ratio
  note: claws are used once the mean surface protrusion radius exceeds the claw tip
    diameter
references:
- doi: 10.1088/1748-3190/ac78b5
  arxiv: '2203.10918'
  title: A robotic leg inspired from an insect leg
  year: 2022
  resolved: true
tags:
- grasp
- lock
- capture
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps pad_microspine (blk_hinged_microspine_array_in_soft_pad and its sprung-hook
  variants): same hinged-hook principle, but there it is 3-8 small hinged spines in
  a 15-40 mm pad, here it is a two-prong pretarsus at fingertip scale driven by one
  cable that opens the prongs while rotating them down. Loosely overlaps ratchet (tendon
  locking, avian digits) in that one pull holds engagement, but the release here is
  elastic rather than a pawl. Carded separately from the tarsal chain because the
  apparatus and the print design are different (tip brick vs finger chain), even though
  the organism is the same. The source''s motivation for active claw rotation is a
  published failure: DIGbot''s springed passive tarsus climbed 20 mm screen mesh but
  lost its spines when the leg angle changed during turns. print_scale_mm 30-70 mm
  follows the paper''s x8 scale-up of the beetle trajectory and its 5 mm rod / 25
  mm mesh targets; bio_scale_mm [1, 4] mm is an inference for the claw pair of a 50-70
  mm beetle - no claw dimension is reported. No FDM build in this source (ABS on a
  resin MSLA printer), so fdm_evidence is empty by the brief''s rule.'
provenance:
  query: insect-inspired claw
  seed: c025
  source: arxiv
  worker: c025
  batch: 4
---

# Beetle claws opened by one tendon

Organism: Mecynorhina torquata (groove-headed flower beetle, Scarabaeidae), pretarsus: paired claws and the unguitractor tendon.

Structure. Two hard, sharply pointed, curved claws splayed left and right at the end of the tarsus, joined at a common flexed base. A single internal tendon runs in between them to that base, and elastic cuticular tissue holds them apart and swung up when the tendon is relaxed.

Function. It is the beetle's attachment organ where its soft pads cannot work, gripping mesh, wool and plant surfaces. Because only one muscle drives it, the claw pair can attach and detach within a single step without an antagonistic muscle.

Mechanism. The tendon enters between the two claw bases, so pulling it simultaneously draws the claws apart and rotates their tips downwards into the substrate: one input is a deploy command, and the bent, tension-stiffened tarsus holds them there. Release is passive - the elastic pretarsal body unloads and swings the tips back out of the asperity, which is why the beetle clears a mesh hole without struggling. The authors reproduced exactly this with a string and compression-spring mechanism that opened and rotated the claws on string pull and returned them when the string was released, switched by one AX12A servo.

Scale: organism 1 to 4 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Artificial pretarsus (two claws on a string-driven hinge) built as the distal element of the ABS tarsus printed on an ANYCUBIC Photon Mono (resin MSLA), pulled by string against 0.54 N/mm steel springs, Tran-Ngoc 2022

References:
- A robotic leg inspired from an insect leg (2022), doi:10.1088/1748-3190/ac78b5

Notes. Overlaps pad_microspine (blk_hinged_microspine_array_in_soft_pad and its sprung-hook variants): same hinged-hook principle, but there it is 3-8 small hinged spines in a 15-40 mm pad, here it is a two-prong pretarsus at fingertip scale driven by one cable that opens the prongs while rotating them down. Loosely overlaps ratchet (tendon locking, avian digits) in that one pull holds engagement, but the release here is elastic rather than a pawl. Carded separately from the tarsal chain because the apparatus and the print design are different (tip brick vs finger chain), even though the organism is the same. The source's motivation for active claw rotation is a published failure: DIGbot's springed passive tarsus climbed 20 mm screen mesh but lost its spines when the leg angle changed during turns. print_scale_mm 30-70 mm follows the paper's x8 scale-up of the beetle trajectory and its 5 mm rod / 25 mm mesh targets; bio_scale_mm [1, 4] mm is an inference for the claw pair of a 50-70 mm beetle - no claw dimension is reported. No FDM build in this source (ABS on a resin MSLA printer), so fdm_evidence is empty by the brief's rule.
