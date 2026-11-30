---
id: blk_claw_self_lock_on_coarse_asperities
name: Claw self-lock on coarse asperities
organism: Mecynorhina torquata (groove-headed flower beetle, Scarabaeidae), paired
  tarsal claw tips on mesh and wool
structure: A pair of stiff, needle-sharp curved spines at the end of the tarsus, whose
  tip diameter is far smaller than the bumps of the ground the animal uses, mounted
  on joints that can be held at a fixed angle to the surface. In beetles they sit
  beyond the tarsal chain, where softer adhesive pads and hairy pads are useless.
function: They supply purchase on rough or open substrates - mesh, wool cloth, plant
  stems - by dropping tips between or through protrusions so the leg can push without
  slipping, which is how the beetle walks untroubled on a 2 mm hexagonal mesh.
mechanism: 'Engagement is a geometric wedge, not adhesion: a surface is usable by
  the claws when its mean protrusion radius is larger than the claw tip diameter,
  so the tip enters a gap and cannot be pulled straight back out. Load along the withdrawal
  direction rotates the curved spine harder against its asperity and the contact self-locks
  by friction; the joint only has to be rigid enough to hold the rake angle, which
  the tarsal tendon supplies. Detaching needs no antagonist force, only enough tarsal
  compliance to swing the tip out of the depression, which is why the flexible chain
  and the hooking tip are two halves of one system. The paper quantifies the engagement
  as a vertical force while bending the claws onto a 5 mm rod and a hooking force
  pulled until the claws slipped out or the printed tarsus broke.'
bio_scale_mm:
- 1.0
- 4.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Claw-tipped tarsus in ABS printed on an ANYCUBIC Photon Mono (resin MSLA) hooked
  a 5 mm stainless rod and a 25 mm nylon mesh while a digital force gauge read the
  hooking force, Tran-Ngoc 2022
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: asperity_over_tip_radius
  min: 1
  max: null
  unit: ratio
  note: engagement works once the mean protrusion radius exceeds the claw tip diameter;
    below that only pads adhere
- name: target_asperity_dia_mm
  min: 5
  max: 25
  unit: mm
  note: the printed version hooked a 5 mm rod and a 25 mm nylon mesh; size the prong
    gap to the substrate you want to grip
- name: fine_mesh_gap_mm
  min: 2
  max: 2
  unit: mm
  note: smallest asperity in the study (hexagonal polyester mesh walked by the beetle)
- name: rake_hold_stiffness
  min: null
  max: null
  unit: N/mm
  note: self-lock needs the supporting joint held rigid; the source shows a tubing-rigidified
    tarsus hooks securely but cannot detach, and a membrane-cut tarsus that cannot
    hook - the numeric stiffness threshold is beyond the available excerpt
- name: hook_force_N
  min: 0
  max: 100
  unit: N
  note: measurement envelope only (SAUTER FH100, 0-100 N, 0.05 N resolution, pulled
    to claw slip or tarsus destruction); no peak value readable here
- name: prong_count
  min: 2
  max: 2
  unit: count
  note: paired claws engage either side of an asperity; more prongs per tip are not
    tested in this source
- name: tip_radius_mm
  min: null
  max: null
  unit: mm
  note: not reported; FDM minimum for a sharp load-bearing tip in PETG or PLA is roughly
    0.4-0.8 mm and is the main printability risk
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
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps pad_microspine, most directly blk_squirrel_claw_asperity_hook_lock
  - the same frictional self-lock on asperities from a vertebrate claw - and to a
  lesser degree pad_bristle for hooked microfibre engagement. This card''s contribution
  over those is the sizing criterion (protrusion radius must exceed claw tip radius)
  and the fact that engagement fails without a rigid supporting joint, which reads
  as a template rule: pick prong gap and tip radius from the target surface (5 mm
  rod, 25 mm or 2 mm mesh here). Weaker evidence than the other two cards here - the
  criterion is stated in the introduction as a literature summary, and the experiment
  on this beetle only shows hooking on mesh and a rod. Confidence held at 0.5 because
  a 5-150 mm FDM print can reproduce the wedge geometry but a sharp sub-millimetre
  tip in TPU will not hold load while PETG or PLA at 0.4-0.8 mm tip resolution is
  the practical limit; no FDM build exists in this source (ABS on a resin MSLA printer),
  so fdm_evidence is empty by the brief''s rule. print_scale_mm 20-50 mm chosen so
  a prong gap can still bracket the 5 mm rod and 25 mm mesh the paper tested.'
provenance:
  query: insect-inspired claw
  seed: c025
  source: arxiv
  worker: c025
  batch: 4
---

# Claw self-lock on coarse asperities

Organism: Mecynorhina torquata (groove-headed flower beetle, Scarabaeidae), paired tarsal claw tips on mesh and wool.

Structure. A pair of stiff, needle-sharp curved spines at the end of the tarsus, whose tip diameter is far smaller than the bumps of the ground the animal uses, mounted on joints that can be held at a fixed angle to the surface. In beetles they sit beyond the tarsal chain, where softer adhesive pads and hairy pads are useless.

Function. They supply purchase on rough or open substrates - mesh, wool cloth, plant stems - by dropping tips between or through protrusions so the leg can push without slipping, which is how the beetle walks untroubled on a 2 mm hexagonal mesh.

Mechanism. Engagement is a geometric wedge, not adhesion: a surface is usable by the claws when its mean protrusion radius is larger than the claw tip diameter, so the tip enters a gap and cannot be pulled straight back out. Load along the withdrawal direction rotates the curved spine harder against its asperity and the contact self-locks by friction; the joint only has to be rigid enough to hold the rake angle, which the tarsal tendon supplies. Detaching needs no antagonist force, only enough tarsal compliance to swing the tip out of the depression, which is why the flexible chain and the hooking tip are two halves of one system. The paper quantifies the engagement as a vertical force while bending the claws onto a 5 mm rod and a hooking force pulled until the claws slipped out or the printed tarsus broke.

Scale: organism 1 to 4 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- Claw-tipped tarsus in ABS printed on an ANYCUBIC Photon Mono (resin MSLA) hooked a 5 mm stainless rod and a 25 mm nylon mesh while a digital force gauge read the hooking force, Tran-Ngoc 2022

References:
- A robotic leg inspired from an insect leg (2022), doi:10.1088/1748-3190/ac78b5

Notes. Overlaps pad_microspine, most directly blk_squirrel_claw_asperity_hook_lock - the same frictional self-lock on asperities from a vertebrate claw - and to a lesser degree pad_bristle for hooked microfibre engagement. This card's contribution over those is the sizing criterion (protrusion radius must exceed claw tip radius) and the fact that engagement fails without a rigid supporting joint, which reads as a template rule: pick prong gap and tip radius from the target surface (5 mm rod, 25 mm or 2 mm mesh here). Weaker evidence than the other two cards here - the criterion is stated in the introduction as a literature summary, and the experiment on this beetle only shows hooking on mesh and a rod. Confidence held at 0.5 because a 5-150 mm FDM print can reproduce the wedge geometry but a sharp sub-millimetre tip in TPU will not hold load while PETG or PLA at 0.4-0.8 mm tip resolution is the practical limit; no FDM build exists in this source (ABS on a resin MSLA printer), so fdm_evidence is empty by the brief's rule. print_scale_mm 20-50 mm chosen so a prong gap can still bracket the 5 mm rod and 25 mm mesh the paper tested.
