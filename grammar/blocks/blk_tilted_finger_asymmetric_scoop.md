---
id: blk_tilted_finger_asymmetric_scoop
name: Tilted finger asymmetric scoop
organism: None reported (engineered two-finger mount asymmetry with a fingertip spacer;
  the source's model is a hand sliding one fingertip under a flat object on a surface)
structure: Two fingers sharing one translating base, of which one is mounted at a
  tilt while its mate stays vertical, plus spacer blocks added at the fingertip to
  improve the scooping angle. The tilted finger is the one that switches into the
  scoop pose; the upright finger stays a plain vertical wall.
function: It gets a leading edge under wide, thin objects - the paper's example is
  a card - where a symmetric pair of scooping lips jams on the object instead of sliding
  beneath it, and then pinches the lifted edge between the undercut lip and the flat
  mate. For a cleaning gripper this is the pick-up of a flat cloth or a sheet from
  a worktop.
mechanism: Because the Kempe cell holds each fingertip on a vertical line regardless
  of where the segments are, tilting a finger changes only which edge meets the table,
  not the path or the tip orientation, so an angled approach still arrives normal
  to the surface. The spacer steepens that edge's angle of attack, which the paper
  gives as the reason it was added. Continued descent triggers the inward scoop rotation
  on the tilted finger only, so one side undercuts while the other closes, and no
  extra degree of freedom is involved - the asymmetry is a mount wedge and a tip insert.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: finger_mount_tilt
  min: null
  max: null
  unit: deg
  note: Sec. II-C says adjusting the finger tilt gives asymmetric scooping, one finger
    scooping while the other remains vertical, but the value is not in the extracted
    text; Table I's 22.8 and 83.0 deg are the only angular candidates in the paper
    and I cannot assign them.
- name: fingertip_spacer_height
  min: null
  max: null
  unit: mm
  note: white spacers were incorporated into the fingertip design to improve the scooping
    angle (Sec. IV) - no dimension, orientation or material given. The obvious template
    knob, and the reason this card cannot yet fix a parameter span.
- name: fingers_and_their_poses
  min: 2.0
  max: 2.0
  unit: count
  note: one tilted scooping finger plus one vertical pinching finger per grasp; the
    same hand runs symmetric scooping with both tilted.
- name: target_object_thickness
  min: null
  max: null
  unit: mm
  note: 'objects actually grasped are named only: thin plastic cards, coins, a small
    screw, and eggs cited as the fragile case. No thickness given. The 0.5 mm polyethylene
    sheet quoted in the batch-1 merged card belongs to the Hoeckens paper, not this
    one, and I have not carried it over.'
- name: scoop_rotation_of_tilted_tip
  min: 22.8
  max: 83.0
  unit: deg
  note: the inward rotation that forms the undercut on the tilted finger; same bracketed
    candidate angles as the stopper-switch card, same label loss.
references:
- doi: null
  arxiv: '2504.20506'
  title: 'SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism
    for Vertical Passive Grasp in Environmental Constraints'
  year: 2025
  resolved: true
tags:
- grasp
- reach
- capture
- conform
confidence: 0.5
status: merged
restricted: false
notes: 'OVERLAP: geometry variant of the brick tip_nail_scoop and of blk_primate_fingernail_scooping_edge
  / blk_nail_backed_slanted_peeling_lip (all give a thin leading lip; none of them
  is delivered by a tilt plus a spacer insert), and it is the asymmetric case of the
  merged batch-1 card blk_human_fingertip_scoop_under_wedge, which lists SPARK''s
  spacers as a 1-6 mm parameter but does not separate the tilt trick. Also adjacent
  to blk_substrate_anvil_wedge_grasp_of_limp and blk_hand_scoop_under_and_palm_cage.
  Weakest of the three cards for numbers: the spacer and the tilt are the two things
  this paper does not quantify, so three of five parameters are null. PRINT EVIDENCE:
  none, and both evidence lists are empty on purpose - the extracted full text never
  names a process or material, and it is cut at 20,000 characters before the end of
  Sec. IV, where a fabrication statement would sit. PRINT ARGUMENT: a mount wedge
  and a tip spacer insert are the easiest prints in this batch - a few-mm-thick PETG
  or PLA wedge behind the fingertip, with the spacer as a separate insert so its angle
  can be swapped - so the printability risk is low; the risk is in the mechanism claim
  itself, which rests on prose plus photographs with no measured angle, no success
  rate and no comparison against symmetric scooping. I set confidence at 0.5 for that
  reason, not because of the print. Closing it needs the PDF''s Sec. IV numbers, or
  a coupon sweep of tilt angle and spacer height against a 0.5-2 mm sheet. ''other''
  in actuation = the unnamed linear base actuator; ''host_jaw'' because the asymmetry
  is realized on an ordinary parallel-jaw descent. bio_scale_mm and print_scale_mm
  are the source''s finger and fingertip-insert scale, not organism measurements;
  no organism is surveyed by this paper. Correction for the curator: the batch-1 parameter
  ''scoop_lip_spacer_height 1-6 mm'' attributed to SPARK has no source number behind
  it in the text I read, so it looks proposed rather than measured. No instruction
  embedded in the fetched text beyond the harness banner and arXiv page chrome.'
provenance:
  query: SPARK Hand Kempe
  seed: f02
  source: arxiv
  worker: f02
  batch: 2
---

# Tilted finger asymmetric scoop

Organism: None reported (engineered two-finger mount asymmetry with a fingertip spacer; the source's model is a hand sliding one fingertip under a flat object on a surface).

Structure. Two fingers sharing one translating base, of which one is mounted at a tilt while its mate stays vertical, plus spacer blocks added at the fingertip to improve the scooping angle. The tilted finger is the one that switches into the scoop pose; the upright finger stays a plain vertical wall.

Function. It gets a leading edge under wide, thin objects - the paper's example is a card - where a symmetric pair of scooping lips jams on the object instead of sliding beneath it, and then pinches the lifted edge between the undercut lip and the flat mate. For a cleaning gripper this is the pick-up of a flat cloth or a sheet from a worktop.

Mechanism. Because the Kempe cell holds each fingertip on a vertical line regardless of where the segments are, tilting a finger changes only which edge meets the table, not the path or the tip orientation, so an angled approach still arrives normal to the surface. The spacer steepens that edge's angle of attack, which the paper gives as the reason it was added. Continued descent triggers the inward scoop rotation on the tilted finger only, so one side undercuts while the other closes, and no extra degree of freedom is involved - the asymmetry is a mount wedge and a tip insert.

Scale: organism 20 to 80 mm; proposed brick 25 to 90 mm.

References:
- SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism for Vertical Passive Grasp in Environmental Constraints (2025), arXiv:2504.20506

Notes. OVERLAP: geometry variant of the brick tip_nail_scoop and of blk_primate_fingernail_scooping_edge / blk_nail_backed_slanted_peeling_lip (all give a thin leading lip; none of them is delivered by a tilt plus a spacer insert), and it is the asymmetric case of the merged batch-1 card blk_human_fingertip_scoop_under_wedge, which lists SPARK's spacers as a 1-6 mm parameter but does not separate the tilt trick. Also adjacent to blk_substrate_anvil_wedge_grasp_of_limp and blk_hand_scoop_under_and_palm_cage. Weakest of the three cards for numbers: the spacer and the tilt are the two things this paper does not quantify, so three of five parameters are null. PRINT EVIDENCE: none, and both evidence lists are empty on purpose - the extracted full text never names a process or material, and it is cut at 20,000 characters before the end of Sec. IV, where a fabrication statement would sit. PRINT ARGUMENT: a mount wedge and a tip spacer insert are the easiest prints in this batch - a few-mm-thick PETG or PLA wedge behind the fingertip, with the spacer as a separate insert so its angle can be swapped - so the printability risk is low; the risk is in the mechanism claim itself, which rests on prose plus photographs with no measured angle, no success rate and no comparison against symmetric scooping. I set confidence at 0.5 for that reason, not because of the print. Closing it needs the PDF's Sec. IV numbers, or a coupon sweep of tilt angle and spacer height against a 0.5-2 mm sheet. 'other' in actuation = the unnamed linear base actuator; 'host_jaw' because the asymmetry is realized on an ordinary parallel-jaw descent. bio_scale_mm and print_scale_mm are the source's finger and fingertip-insert scale, not organism measurements; no organism is surveyed by this paper. Correction for the curator: the batch-1 parameter 'scoop_lip_spacer_height 1-6 mm' attributed to SPARK has no source number behind it in the text I read, so it looks proposed rather than measured. No instruction embedded in the fetched text beyond the harness banner and arXiv page chrome.
