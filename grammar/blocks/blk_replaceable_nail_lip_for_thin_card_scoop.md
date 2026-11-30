---
id: blk_replaceable_nail_lip_for_thin_card_scoop
name: Replaceable nail lip for thin-card scoop
organism: Primates incl. Homo sapiens (nail-backed distal fingertip), replicated as
  a clamped PLA fingernail
structure: A hard, thin plate projecting forward from the volar side of the fingertip
  just below the soft pad; on the paper's gripper it is a separate PLA fingernail
  clamped onto the tactile fingertip so it can be swapped. The gel pad by itself is
  rounded and blunt, so the leading edge has to live on the added plate.
function: It gets a two-finger gripper beneath a thin flat object lying on a surface
  inside a confined workspace and peels it up without any motion of the robot arm.
  In the animal it is the nail that stiffens the fingertip while a leaf, hair or rind
  is pinched and lifted.
mechanism: Once the lip is under the card there are three contacts with the ground
  and the two fingers, and the nail pressure applied at a low contact height combines
  with table friction and table support into a single equivalent moment at the card's
  centre of mass. That moment keeps one sign through the maneuver, so the card rotates
  up onto the pad and the grip closes on it. The source's Eqs. 6-9 make the moment
  a function of the two friction coefficients, the contact height, the card length
  and thickness, and the angle between the nail force and the ground.
bio_scale_mm:
- 8.0
- 18.0
print_scale_mm:
- 20.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Replaceable scooping fingernail, PLA, process stated only as '3D printing' (not
  named as filament/FDM), Zhou, Zhou, Wang and She 2024 (arXiv:2408.00610)
- Gripper finger arms, PLA, process stated only as '3D printing', Zhou et al. 2024
  (arXiv:2408.00610)
actuation:
- passive
- host_jaw
- servo
parameters:
- name: lip projection ahead of the pad
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed for a printed nail; the source calls for a 'sharp fingertip' but
    its dimension was lost in text extraction
- name: leading-edge thickness
  min: 0.3
  max: 1.2
  unit: mm
  note: must undercut the object thickness; no numeral recoverable from the extracted
    text
- name: lip rake angle to the support surface
  min: 0
  max: 45
  unit: deg
  note: the angle between the nail pressure force and the ground is a constant of
    the source's flip-moment model; value stripped
- name: nail contact-point height above support
  min: 0.5
  max: 6.0
  unit: mm
  note: sets the flipping moment arm in Eqs. 6-9; value stripped in extraction
- name: object thickness handled
  min: 0.3
  max: 3.0
  unit: mm
  note: credit-card-class flat objects; the maneuver is stated to suit varying thicknesses
    but no range is given
- name: nail plate material class
  min: null
  max: null
  unit: null
  note: source uses rigid PLA; PETG or nylon for the lip against a TPU pad behind
    it is the design lever
- name: replaceable-mount fit clearance
  min: 0.05
  max: 0.3
  unit: mm
  note: proposed; the nail is described as replaceable but its fixturing is not dimensioned
references:
- doi: null
  arxiv: '2408.00610'
  title: In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper
  year: 2024
  resolved: true
tags:
- grasp
- scrape
- reach
- capture
confidence: 0.85
status: merged
restricted: false
notes: 'Overlaps brick tip_nail_scoop and its cards blk_nail_backed_slanted_peeling_lip,
  blk_primate_fingernail_scooping_edge, blk_primate_fingernail_leading_edge, blk_one_way_compliant_fingertip_edge,
  blk_human_fingertip_scoop_under_wedge (same biological mechanism, no new anatomy).
  What this reference adds: (1) the lip as a separate REPLACABLE part clamped onto
  a gel-sensing fingertip, which is exactly a brick interface rather than an integral
  finger; (2) an explicit force model (Eqs. 6-9) turning lip height, angle and friction
  into a design equation; (3) 100% reported success for scooping credit cards and
  inserting them. Also a caution for the library: the paper states the rounded flat
  sensor surface itself has no scooping edge, so a GelSight-style pad brick and a
  nail lip brick must coexist on one tip. print_scale_mm chosen as the footprint of
  a replaceable nail plate on a fingertip-class tactile pad, not from source numerals,
  which the HTML-to-text extraction stripped. PLA stated as ''3D printing'' with no
  named process, so filed under other_print_evidence rather than fdm_evidence per
  the no-inference rule.'
provenance:
  query: singulation scooping tactile
  seed: f01
  source: arxiv
  worker: f01
  batch: 2
---

# Replaceable nail lip for thin-card scoop

Organism: Primates incl. Homo sapiens (nail-backed distal fingertip), replicated as a clamped PLA fingernail.

Structure. A hard, thin plate projecting forward from the volar side of the fingertip just below the soft pad; on the paper's gripper it is a separate PLA fingernail clamped onto the tactile fingertip so it can be swapped. The gel pad by itself is rounded and blunt, so the leading edge has to live on the added plate.

Function. It gets a two-finger gripper beneath a thin flat object lying on a surface inside a confined workspace and peels it up without any motion of the robot arm. In the animal it is the nail that stiffens the fingertip while a leaf, hair or rind is pinched and lifted.

Mechanism. Once the lip is under the card there are three contacts with the ground and the two fingers, and the nail pressure applied at a low contact height combines with table friction and table support into a single equivalent moment at the card's centre of mass. That moment keeps one sign through the maneuver, so the card rotates up onto the pad and the grip closes on it. The source's Eqs. 6-9 make the moment a function of the two friction coefficients, the contact height, the card length and thickness, and the angle between the nail force and the ground.

Scale: organism 8 to 18 mm; proposed brick 20 to 35 mm.

Other print evidence (not FDM):
- Replaceable scooping fingernail, PLA, process stated only as '3D printing' (not named as filament/FDM), Zhou, Zhou, Wang and She 2024 (arXiv:2408.00610)
- Gripper finger arms, PLA, process stated only as '3D printing', Zhou et al. 2024 (arXiv:2408.00610)

References:
- In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper (2024), arXiv:2408.00610

Notes. Overlaps brick tip_nail_scoop and its cards blk_nail_backed_slanted_peeling_lip, blk_primate_fingernail_scooping_edge, blk_primate_fingernail_leading_edge, blk_one_way_compliant_fingertip_edge, blk_human_fingertip_scoop_under_wedge (same biological mechanism, no new anatomy). What this reference adds: (1) the lip as a separate REPLACABLE part clamped onto a gel-sensing fingertip, which is exactly a brick interface rather than an integral finger; (2) an explicit force model (Eqs. 6-9) turning lip height, angle and friction into a design equation; (3) 100% reported success for scooping credit cards and inserting them. Also a caution for the library: the paper states the rounded flat sensor surface itself has no scooping edge, so a GelSight-style pad brick and a nail lip brick must coexist on one tip. print_scale_mm chosen as the footprint of a replaceable nail plate on a fingertip-class tactile pad, not from source numerals, which the HTML-to-text extraction stripped. PLA stated as '3D printing' with no named process, so filed under other_print_evidence rather than fdm_evidence per the no-inference rule.
