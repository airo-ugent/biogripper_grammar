---
id: blk_ontogenetic_bill_extension_reach_probe
name: Ontogenetic bill-extension reach probe
organism: Phoeniculus purpureus (green woodhoopoe), juveniles maturing into adult
  males
structure: 'One appendage whose reach class changes during growth rather than being
  replaced: on fledging both sexes have female-length bills, and juvenile males pass
  that length within about four months. The longer bill is the same structure, simply
  extended.'
function: Crossing the length threshold is what lets a bird switch from pecking to
  scaling bark and probing the ends of broken branches, so it gains deeper gap classes
  while its body and the force it can bring are still small. Juveniles forage exactly
  like adult females until their bills exceed that length, which pins the behaviour
  change on the geometry.
mechanism: Because depth reach rather than bite force is the limiting variable, the
  robotic analogue is a fingertip-mounted probe whose exposed length is adjustable
  and then locked, instead of a permanently long needle. A keyed slide or bayonet
  extender lets one finger body cover several of the ladder classes in the card above.
  When fully extended the exposed cantilever loses buckling margin, so the retracted
  sleeve must stay inboard to carry the load, the way the growing bill keeps its bony
  and muscular base.
bio_scale_mm:
- 30.0
- 70.0
print_scale_mm:
- 35.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
- servo
parameters:
- name: locked_length_mm
  min: 20
  max: 90
  unit: mm
  note: Retracted class, same span as the reach-ladder card.
- name: extension_stroke_mm
  min: 8
  max: 40
  unit: mm
  note: Extra exposed length; a 36% increase is the biological step, so the stroke
    should land on that ratio.
- name: extended_to_retracted_ratio
  min: 1.2
  max: 1.45
  unit: ratio
  note: Derived from the 36% bill-length difference between the classes.
- name: sleeve_wall_thickness_mm
  min: 1.6
  max: 3.6
  unit: mm
  note: The inboard sleeve is the buckling reserve; thicker than the probe itself.
- name: slide_clearance_mm
  min: 0.15
  max: 0.5
  unit: mm
  note: FDM fit for a sliding telescoping pair on PETG or PLA.
- name: key_engagement_angle_deg
  min: 15
  max: 45
  unit: deg
  note: Bayonet ramp angle that turns axial push into a locked length.
- name: lock_steps
  min: 2
  max: 4
  unit: count
  note: Discrete detents, so one brick spans several reach classes.
references:
- doi: 10.1046/j.1365-2656.2003.00697.x
  arxiv: null
  title: Bill dimorphism and foraging niche partitioning in the green woodhoopoe
  year: 2003
  resolved: true
- doi: 10.2307/1365712
  arxiv: null
  title: Sexual Dimorphism and Differential Niche Utilization in Birds
  year: 1966
  resolved: true
tags:
- reach
- clean
- capture
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Design inference, stated plainly: the source reports that bill length grows
  in steps and that technique changes once a threshold is crossed; it describes no
  extendable or telescoping structure, and a bird bill does not telescope. The brick
  abstraction is one finger body with several locked length classes, which is why
  tendon and servo appear in actuation although neither comes from the source. Overlap:
  blk_follow_the_leader_telescoping_gap_entry (line 1846, concentric-tube medical
  robots), blk_retractable_anti_buckling_sheath (line 3472) and blk_t_slot_extender_with_keyed_lock
  (line 4060) already own the telescoping and sheath mechanics, so this card adds
  only the biological evidence that a length threshold alone changes capability, plus
  the 36% detent spacing. No printing evidence; no absolute sizes in the source.'
provenance:
  query: bird bill probing crevices foraging morphology
  seed: c014
  source: openalex
  worker: c014
  batch: 2
---

# Ontogenetic bill-extension reach probe

Organism: Phoeniculus purpureus (green woodhoopoe), juveniles maturing into adult males.

Structure. One appendage whose reach class changes during growth rather than being replaced: on fledging both sexes have female-length bills, and juvenile males pass that length within about four months. The longer bill is the same structure, simply extended.

Function. Crossing the length threshold is what lets a bird switch from pecking to scaling bark and probing the ends of broken branches, so it gains deeper gap classes while its body and the force it can bring are still small. Juveniles forage exactly like adult females until their bills exceed that length, which pins the behaviour change on the geometry.

Mechanism. Because depth reach rather than bite force is the limiting variable, the robotic analogue is a fingertip-mounted probe whose exposed length is adjustable and then locked, instead of a permanently long needle. A keyed slide or bayonet extender lets one finger body cover several of the ladder classes in the card above. When fully extended the exposed cantilever loses buckling margin, so the retracted sleeve must stay inboard to carry the load, the way the growing bill keeps its bony and muscular base.

Scale: organism 30 to 70 mm; proposed brick 35 to 120 mm.

References:
- Bill dimorphism and foraging niche partitioning in the green woodhoopoe (2003), doi:10.1046/j.1365-2656.2003.00697.x
- Sexual Dimorphism and Differential Niche Utilization in Birds (1966), doi:10.2307/1365712

Notes. Design inference, stated plainly: the source reports that bill length grows in steps and that technique changes once a threshold is crossed; it describes no extendable or telescoping structure, and a bird bill does not telescope. The brick abstraction is one finger body with several locked length classes, which is why tendon and servo appear in actuation although neither comes from the source. Overlap: blk_follow_the_leader_telescoping_gap_entry (line 1846, concentric-tube medical robots), blk_retractable_anti_buckling_sheath (line 3472) and blk_t_slot_extender_with_keyed_lock (line 4060) already own the telescoping and sheath mechanics, so this card adds only the biological evidence that a length threshold alone changes capability, plus the 36% detent spacing. No printing evidence; no absolute sizes in the source.
