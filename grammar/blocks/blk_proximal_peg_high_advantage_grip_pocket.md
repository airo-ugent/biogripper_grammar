---
id: blk_proximal_peg_high_advantage_grip_pocket
name: Proximal peg high-advantage grip pocket
organism: Necora puber (velvet swimming crab), crusher chela
structure: A single large peg sits proximally on the crusher dactylus, and just behind
  it the jaws close into a deep narrow pocket; the tooth row thins out toward the
  wide-open distal tip. The pocket is the part of the chela with the least clearance
  and the most muscle behind it.
function: Prey that will not break at the tip is pushed back into the pocket so the
  peg bears on it at the highest force the animal can produce, and the same pocket
  then holds a reduced item securely while the tip stays free to manipulate and re-orient.
mechanism: Moving the contact toward the pivot shortens the load arm, so the same
  actuator force gives a much larger normal force on the object; the peg then concentrates
  that load on a small area. Slip is exploited rather than avoided - the prey rides
  over the peg, shearing material off it, until its shape fits the pocket. A wide
  gape at the tip is precisely what makes large items slip, so grip quality and item
  size are matched by where along the jaw the item is held.
bio_scale_mm:
- 3.0
- 27.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- tendon
- servo
- passive
parameters:
- name: pocket gape when closed
  min: 2
  max: 15
  unit: mm
  note: proposed; sized for a folded cloth stack up to a soaked sponge
- name: peg diameter
  min: 4
  max: 12
  unit: mm
  note: proposed, one or two pegs per jaw
- name: peg contact radius (bluntness)
  min: 1.5
  max: 5
  unit: mm
  note: blunt so the clamp presses rather than pierces weave fibres
- name: pocket centre distance from knuckle
  min: 0.1
  max: 0.35
  unit: fraction of finger length
  note: 'derived: the high-advantage end of the lever'
- name: tip gape
  min: 20
  max: 45
  unit: mm
  note: proposed wide-open manipulation zone
- name: load-arm ratio, tip to pocket
  min: 2
  max: 5
  unit: ratio
  note: derived from the geometry implied by pushing the prey to the back of the chela
- name: pocket wall taper angle
  min: 5
  max: 25
  unit: deg
  note: proposed; gives the camming that pulls the item inward as the jaw closes
references:
- doi: 10.3354/meps025063
  arxiv: null
  title: Handling methods used by the velvet swimming crab Liocarcinus puber when
    feeding on molluscs and shore crabs
  year: 1985
  resolved: true
tags:
- grasp
- lock
- wipe
- stiffen
confidence: 0.62
status: verified
restricted: false
notes: 'Proposed brick: a deep recess at the base of a printed finger with one or
  two blunt pegs facing a matching anvil on the mate finger, so a cloth bundle or
  sponge pulled into it is clamped at high force for low actuator torque - useful
  when the wiping pad must be pressed hard with a small tendon or a low-torque servo
  joint. Overlap: blk_crab_cheliped_single_finger_grasp (same appendage, different
  feature), blk_low_mechanical_advantage_beak_pinch_leverage (same lever physics quoted
  for a bird beak), blk_peg_studded_dimpled_pad_face (frog-pad dimples for wet adhesion,
  a different reason for a peg). No printed version in any source. bio_scale_mm is
  cheliped height as reported in Silva 2010 (10.3354/meps08777), not a number this
  1985 paper gives.'
provenance:
  query: crab claw grasping soft prey
  seed: m016
  source: openalex
  worker: m016
  batch: 3
---

# Proximal peg high-advantage grip pocket

Organism: Necora puber (velvet swimming crab), crusher chela.

Structure. A single large peg sits proximally on the crusher dactylus, and just behind it the jaws close into a deep narrow pocket; the tooth row thins out toward the wide-open distal tip. The pocket is the part of the chela with the least clearance and the most muscle behind it.

Function. Prey that will not break at the tip is pushed back into the pocket so the peg bears on it at the highest force the animal can produce, and the same pocket then holds a reduced item securely while the tip stays free to manipulate and re-orient.

Mechanism. Moving the contact toward the pivot shortens the load arm, so the same actuator force gives a much larger normal force on the object; the peg then concentrates that load on a small area. Slip is exploited rather than avoided - the prey rides over the peg, shearing material off it, until its shape fits the pocket. A wide gape at the tip is precisely what makes large items slip, so grip quality and item size are matched by where along the jaw the item is held.

Scale: organism 3 to 27 mm; proposed brick 50 to 90 mm.

References:
- Handling methods used by the velvet swimming crab Liocarcinus puber when feeding on molluscs and shore crabs (1985), doi:10.3354/meps025063

Notes. Proposed brick: a deep recess at the base of a printed finger with one or two blunt pegs facing a matching anvil on the mate finger, so a cloth bundle or sponge pulled into it is clamped at high force for low actuator torque - useful when the wiping pad must be pressed hard with a small tendon or a low-torque servo joint. Overlap: blk_crab_cheliped_single_finger_grasp (same appendage, different feature), blk_low_mechanical_advantage_beak_pinch_leverage (same lever physics quoted for a bird beak), blk_peg_studded_dimpled_pad_face (frog-pad dimples for wet adhesion, a different reason for a peg). No printed version in any source. bio_scale_mm is cheliped height as reported in Silva 2010 (10.3354/meps08777), not a number this 1985 paper gives.
