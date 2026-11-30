---
id: blk_cutter_and_crusher_chela_pair
name: Cutter and crusher chela pair
organism: Necora puber (= Liocarcinus puber, velvet swimming crab), Portunidae
structure: 'One animal carries two differently shaped chelae: a larger crusher with
  big rounded tubercles, a stout proximal peg on the dactylus and small distal teeth,
  and a slender cutter whose dactylus and propodus both carry fine, regular spine-like
  serrations. Rows of teeth differ between the two jaws and between the two chelae
  of the same animal.'
function: The crusher supplies the high force that breaks or presses tough items,
  while the cutter supports, turns and hands over small or soft pieces without crushing
  them. Soft-bodied prey are therefore held by the fine tool and only the load-bearing
  contact uses the coarse tool.
mechanism: 'Grip force per unit of closing effort follows the lever ratio along the
  jaw, so the stocky short crusher trades reach for force and the long thin cutter
  trades force for a fine pinch. The two tools work together: one fixes and reacts
  the load at one end of the item like an anvil while the other applies load at a
  chosen point, and the item is re-oriented between repeated load applications until
  it fails.'
bio_scale_mm:
- 3.0
- 27.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
- tendon
- passive
parameters:
- name: cheliped height, source scale
  min: 3
  max: 27
  unit: mm
  note: cheliped heights 3-27 mm at carapace widths 16-77 mm (Silva 2010); the 1985/86
    crabs were 28-86 mm carapace width
- name: press-zone to hold-zone tooth height ratio
  min: 2
  max: 5
  unit: ratio
  note: derived; source only says crusher tubercles are much larger than the dactylar
    teeth
- name: hold-zone ridge pitch
  min: 1.2
  max: 4
  unit: mm
  note: proposed print value for a thin folded wipe sheet
- name: press-zone peg diameter
  min: 4
  max: 12
  unit: mm
  note: proposed print value, scaled from the single large proximal peg
- name: zone boundary position along finger
  min: 0.4
  max: 0.8
  unit: fraction of finger length
  note: derived from the cutter-tip/crusher-base division of labour
- name: object size to jaw height threshold
  min: 0.9
  max: 0.9
  unit: ratio
  note: prey length / crusher chela height; below 0.9 breaking time is size-independent
    (1985, Fig. 2)
- name: lateral-versus-dorsoventral load split
  min: 0.38
  max: 0.62
  unit: fraction
  note: 60 lateral vs 37 dorsoventral force applications in 100 mussel presentations
    - both orientations must be printable on one face
references:
- doi: 10.3354/meps025063
  arxiv: null
  title: Handling methods used by the velvet swimming crab Liocarcinus puber when
    feeding on molluscs and shore crabs
  year: 1985
  resolved: true
- doi: 10.3354/meps029045
  arxiv: null
  title: 'Size selection by the crab Liocarcinus puber feeding on mussels Mytilus
    edulis and on shore crabs Carcinus maenas: the importance of mechanical factors'
  year: 1986
  resolved: true
- doi: 10.3354/meps08777
  arxiv: null
  title: Preferential feeding by the crab Necora puber on differing sizes of the intertidal
    limpet Patella vulgata
  year: 2010
  resolved: true
tags:
- grasp
- lock
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Proposed brick: one fingertip (or one finger of a pair) with two working zones
  along its length - distal fine blunt ridges that hold cloth or a thin sponge lamella
  without piercing it, proximal stout pegs that press or scrape - so the gripper never
  has to swap tools mid-wipe. Overlap: blk_crab_cheliped_single_finger_grasp already
  takes the chela as a single finger, this card adds the dimorphic pair and the anvil/press
  division; also overlaps blk_dual_stiffness_fingertip_contact_shell and blk_mixed_stiffness_scratch_and_gather_tooth_row.
  Zoology-grounding card: no source printed it, so both evidence lists are empty and
  confidence is limited by the two-material zone having to print as one part. Liocarcinus
  puber in the 1985/86 papers is the same species as Necora puber in Silva 2010; the
  cheliped-height numbers come from the latter.'
provenance:
  query: crab claw grasping soft prey
  seed: m016
  source: openalex
  worker: m016
  batch: 3
---

# Cutter and crusher chela pair

Organism: Necora puber (= Liocarcinus puber, velvet swimming crab), Portunidae.

Structure. One animal carries two differently shaped chelae: a larger crusher with big rounded tubercles, a stout proximal peg on the dactylus and small distal teeth, and a slender cutter whose dactylus and propodus both carry fine, regular spine-like serrations. Rows of teeth differ between the two jaws and between the two chelae of the same animal.

Function. The crusher supplies the high force that breaks or presses tough items, while the cutter supports, turns and hands over small or soft pieces without crushing them. Soft-bodied prey are therefore held by the fine tool and only the load-bearing contact uses the coarse tool.

Mechanism. Grip force per unit of closing effort follows the lever ratio along the jaw, so the stocky short crusher trades reach for force and the long thin cutter trades force for a fine pinch. The two tools work together: one fixes and reacts the load at one end of the item like an anvil while the other applies load at a chosen point, and the item is re-oriented between repeated load applications until it fails.

Scale: organism 3 to 27 mm; proposed brick 40 to 70 mm.

References:
- Handling methods used by the velvet swimming crab Liocarcinus puber when feeding on molluscs and shore crabs (1985), doi:10.3354/meps025063
- Size selection by the crab Liocarcinus puber feeding on mussels Mytilus edulis and on shore crabs Carcinus maenas: the importance of mechanical factors (1986), doi:10.3354/meps029045
- Preferential feeding by the crab Necora puber on differing sizes of the intertidal limpet Patella vulgata (2010), doi:10.3354/meps08777

Notes. Proposed brick: one fingertip (or one finger of a pair) with two working zones along its length - distal fine blunt ridges that hold cloth or a thin sponge lamella without piercing it, proximal stout pegs that press or scrape - so the gripper never has to swap tools mid-wipe. Overlap: blk_crab_cheliped_single_finger_grasp already takes the chela as a single finger, this card adds the dimorphic pair and the anvil/press division; also overlaps blk_dual_stiffness_fingertip_contact_shell and blk_mixed_stiffness_scratch_and_gather_tooth_row. Zoology-grounding card: no source printed it, so both evidence lists are empty and confidence is limited by the two-material zone having to print as one part. Liocarcinus puber in the 1985/86 papers is the same species as Necora puber in Silva 2010; the cheliped-height numbers come from the latter.
