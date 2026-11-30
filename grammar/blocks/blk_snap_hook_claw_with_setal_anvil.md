---
id: blk_snap_hook_claw_with_setal_anvil
name: Snap-hook claw with setal anvil
organism: Echinophthirius horridus (seal louse)
structure: A fused tibiotarsus ends in one strongly curved acuminate claw carrying
  blade-like ridges on the inner side of its distal half, with a soft euplantula wrapping
  the proximal half of the claw. Opposite the claw is a thumb-like process of the
  tibiotarsus bearing four highly sclerotised blade-shaped setae, plus a setose tibial
  pad on the claw pendant.
function: It clamps single guard hairs of seal fur so the louse survives host dives
  at ~18 km/h, 0-29 degC and high pressure. Pull-off forces give safety factors averaging
  about 4500 and peaking near 18000 times body weight, above other measured insect
  attachment systems.
mechanism: The claw swings past a hair and snaps closed so its tip overlaps the thumb-like
  counterpart, enclosing the fibre completely - form closure rather than surface adhesion.
  Loaded along the hair axis, the inner blade ridges and the four sclerotised setae
  bite the fibre, so release needs the hook to open against its own curvature or the
  fibre to fail; the soft euplantula and tibial pad conform to the hair and add friction,
  and the animal orients head-first to the hair root so drag loads the hooks in their
  strong direction.
bio_scale_mm:
- 0.05
- 1.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: hook opening (tip-to-anvil gap)
  min: 1.0
  max: 4.0
  unit: mm
  note: print proposal; set to 1-3x the target loop/fibre diameter, since the biological
    hook closes fully around one hair
- name: hook height (curvature depth)
  min: 2.0
  max: 6.0
  unit: mm
  note: print proposal, not a source measurement
- name: anvil setae per hook
  min: 2
  max: 4
  unit: count
  note: source describes four blade-like sculptured setae on the thumb counterpart
- name: ridge pitch on inner hook face
  min: 0.4
  max: 1.2
  unit: mm
  note: print-scale stand-in for the blade-like ridges on the distal inner half of
    the claw
- name: hook tip radius
  min: 0.25
  max: 0.6
  unit: mm
  note: near the FDM floor; real claw tips are far sharper and cannot be printed
- name: hook spacing along the pad
  min: 3.0
  max: 8.0
  unit: mm
  note: print proposal
- name: soft backing layer thickness
  min: 1.5
  max: 5.0
  unit: mm
  note: euplantula / tibial pad analogue in TPU behind the PETG hooks
- name: hooked zone width on fingertip
  min: 12.0
  max: 40.0
  unit: mm
  note: fits a cobot fingertip pad
references:
- doi: 10.1038/s42003-023-05722-0
  arxiv: null
  title: Attachment performance of the ectoparasitic seal louse Echinophthirius horridus
  year: 2024
  resolved: true
- doi: 10.3390/biomimetics8010085
  arxiv: null
  title: 'Advanced Bionic Attachment Equipment Inspired by the Attachment Performance
    of Aquatic Organisms: A Review'
  year: 2023
  resolved: true
tags:
- grasp
- lock
- capture
- adhere
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: blk_beetle_claw_spiny_interlocking_grip, blk_insect_claw_frictional_self_lock_on
  (both Coleoptera claws gripping protrusions) and blk_burdock_burr_hook_on_a_fibre_loop.
  This is a variant, not a copy: a hook that closes AROUND a fibre against a rigid
  setal anvil, rather than an open hook snagging a loop - the geometry that suits
  pile fabric and open-cell foam skin. Adds the highest claw-based safety factors
  I found in this seed and the orientation rule (load the hook from the root side).
  Only the first ~20k characters of the open text were available, so no absolute morphometrics:
  bio_scale_mm is my estimate for the pretarsal grasping organ of a louse of this
  family, and all print values are proposals. The mechanical argument for a coupon:
  a 3-5 mm J-hook in PETG with a 1.5 mm opening over a TPU backing prints unsupported
  at a shallow rake and is the standard hook-and-loop geometry at 1:1 scale, so this
  should print even though no source printed it. Cited review for context only (abstract
  plus a fragment grep): it is about negative-pressure aquatic suction attachment,
  and its one mention of horny hooks is a figure caption, so it carries no print evidence.
  Grounds gap 6 of the brief (pad_microspine on media rather than rock).'
provenance:
  query: beetle claw attachment rough fibrous substrate
  seed: o018
  source: openalex
  worker: o018
  batch: 2
---

# Snap-hook claw with setal anvil

Organism: Echinophthirius horridus (seal louse).

Structure. A fused tibiotarsus ends in one strongly curved acuminate claw carrying blade-like ridges on the inner side of its distal half, with a soft euplantula wrapping the proximal half of the claw. Opposite the claw is a thumb-like process of the tibiotarsus bearing four highly sclerotised blade-shaped setae, plus a setose tibial pad on the claw pendant.

Function. It clamps single guard hairs of seal fur so the louse survives host dives at ~18 km/h, 0-29 degC and high pressure. Pull-off forces give safety factors averaging about 4500 and peaking near 18000 times body weight, above other measured insect attachment systems.

Mechanism. The claw swings past a hair and snaps closed so its tip overlaps the thumb-like counterpart, enclosing the fibre completely - form closure rather than surface adhesion. Loaded along the hair axis, the inner blade ridges and the four sclerotised setae bite the fibre, so release needs the hook to open against its own curvature or the fibre to fail; the soft euplantula and tibial pad conform to the hair and add friction, and the animal orients head-first to the hair root so drag loads the hooks in their strong direction.

Scale: organism 0.05 to 1 mm; proposed brick 15 to 45 mm.

References:
- Attachment performance of the ectoparasitic seal louse Echinophthirius horridus (2024), doi:10.1038/s42003-023-05722-0
- Advanced Bionic Attachment Equipment Inspired by the Attachment Performance of Aquatic Organisms: A Review (2023), doi:10.3390/biomimetics8010085

Notes. Overlap: blk_beetle_claw_spiny_interlocking_grip, blk_insect_claw_frictional_self_lock_on (both Coleoptera claws gripping protrusions) and blk_burdock_burr_hook_on_a_fibre_loop. This is a variant, not a copy: a hook that closes AROUND a fibre against a rigid setal anvil, rather than an open hook snagging a loop - the geometry that suits pile fabric and open-cell foam skin. Adds the highest claw-based safety factors I found in this seed and the orientation rule (load the hook from the root side). Only the first ~20k characters of the open text were available, so no absolute morphometrics: bio_scale_mm is my estimate for the pretarsal grasping organ of a louse of this family, and all print values are proposals. The mechanical argument for a coupon: a 3-5 mm J-hook in PETG with a 1.5 mm opening over a TPU backing prints unsupported at a shallow rake and is the standard hook-and-loop geometry at 1:1 scale, so this should print even though no source printed it. Cited review for context only (abstract plus a fragment grep): it is about negative-pressure aquatic suction attachment, and its one mention of horny hooks is a figure caption, so it carries no print evidence. Grounds gap 6 of the brief (pad_microspine on media rather than rock).
