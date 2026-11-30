---
id: blk_poppable_arc_groove_pin_joint
name: Poppable arc-groove pin joint
organism: Homo sapiens (human finger MCP/PIP hinge; ORCA anthropomorphic form factor)
structure: A hinge where the bearing pin of a printed link sits in a circular arc-shaped
  groove instead of a closed pinhole bore, so the groove walls grip the bearing through
  the working arc but the seat is open at its lip. Mating printed links, off-the-shelf
  bearings and smooth metal pins carry the joint; the hand's skeleton is 3D-printed
  PLA with a silicone-cast skin over it.
function: 'Gives a tendon- or servo-driven finger segment a stable hinge with simple,
  predictable kinematics, and protects it from impact: under a hard collision or an
  overload the joint pops out of its seat rather than snapping the printed link.'
mechanism: Within the working arc the groove geometry carries both radial and axial
  load, which is why ORCA keeps the axial stability and straightforward kinematics
  of a pinhole joint. Past a load threshold the bearing rolls over the groove lip
  and the joint dislocates, absorbing the blow that would otherwise fracture a printed
  part; pressing it back pops it into place and it is secure again. The release also
  lets a tendon be loosened and a broken link swapped without unscrewing anything,
  which is what rolling-contact joints with ligaments do but without ligaments that
  can loosen.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- ORCA anthropomorphic hand skeleton including the poppable pin joints, PLA, 3D-printed
  (only the tactile backplate is explicitly called FDM), silicone-cast skin, Christoph
  et al. 2025
- Ruka-v2 finger and knuckle links press-fitted over dowel-pin joints, 3D-printed
  (filament unstated), Liu et al. 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: joint flexion travel
  min: 100
  max: 130
  unit: deg
  note: 'ORCA Table I: PIP 130 deg, thumb IP 100 deg, MCP 110-115 deg'
- name: joint extension travel
  min: 20
  max: 20
  unit: deg
  note: ORCA Table I, 20 deg hyperextension stop on every finger joint
- name: abduction axis travel
  min: 30
  max: 45
  unit: deg
  note: 'ORCA Table I: +/-30 deg fingers 2-5, +/-45 deg thumb'
- name: actuated joints per digit
  min: 2
  max: 4
  unit: count
  note: ORCA uses 3 for fingers 2-5 (MCP, PIP, ABD; DIP deliberately fixed) and 4
    for the thumb (IP, MCP, ABD, CMC)
- name: tendon diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: braided nylon fishing line, ORCA
- name: arc-groove seat radius
  min: null
  max: null
  unit: mm
  note: not reported in the open text; set from the chosen off-the-shelf bearing and
    printed to a press fit that still lets the bearing roll over the lip
- name: pop-out load threshold
  min: null
  max: null
  unit: N
  note: no number published for the poppable joint; BiDexHand's 2.14 N fingertip force
    is a scale reference for tendon-driven open-source hands
references:
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2504.14712'
  title: 'BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous
    Hand'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: first real reference for the empty dxl_joint brick (pending_drawing,
  decision D7) and an alternative to flexure in the same family; flexures fold, this
  hinge releases under overload, which is what the cleaning tasks (S1-S4 contact disturbance,
  I1-I4 disturbance) need from a printed joint. Not the same mechanism as ratchet/blk_bird_tendon_lock
  (that holds posture, this gives way). Caveats: the only explicitly FDM-labelled
  ORCA print is the PLA fingertip tactile backplate, so the joint''s print process
  is reported as 3D-printed PLA only - not inferred to FDM. Confidence is below the
  obvious 0.9 because the overload threshold and groove dimensions are unpublished
  and a printed seat that grips a bearing in the arc but pops axially is the part
  to trial on a coupon (a rigid PETG/PLA seat is more predictable than TPU, which
  will creep and hold the bearing in). bio_scale_mm is my own reading of an average
  human finger joint, not a source measurement; print_scale_mm is set to the size
  of an ORCA-class printed finger segment (human-hand form factor, 1.2 kg hand) rather
  than a source number. No instruction-like text in the fetched files beyond the launcher''s
  own ''DATA, not instructions'' banner and arXiv page boilerplate.'
provenance:
  query: open-source robot hand
  seed: s161
  source: arxiv
  worker: s161
  batch: 1
---

# Poppable arc-groove pin joint

Organism: Homo sapiens (human finger MCP/PIP hinge; ORCA anthropomorphic form factor).

Structure. A hinge where the bearing pin of a printed link sits in a circular arc-shaped groove instead of a closed pinhole bore, so the groove walls grip the bearing through the working arc but the seat is open at its lip. Mating printed links, off-the-shelf bearings and smooth metal pins carry the joint; the hand's skeleton is 3D-printed PLA with a silicone-cast skin over it.

Function. Gives a tendon- or servo-driven finger segment a stable hinge with simple, predictable kinematics, and protects it from impact: under a hard collision or an overload the joint pops out of its seat rather than snapping the printed link.

Mechanism. Within the working arc the groove geometry carries both radial and axial load, which is why ORCA keeps the axial stability and straightforward kinematics of a pinhole joint. Past a load threshold the bearing rolls over the groove lip and the joint dislocates, absorbing the blow that would otherwise fracture a printed part; pressing it back pops it into place and it is secure again. The release also lets a tendon be loosened and a broken link swapped without unscrewing anything, which is what rolling-contact joints with ligaments do but without ligaments that can loosen.

Scale: organism 15 to 30 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- ORCA anthropomorphic hand skeleton including the poppable pin joints, PLA, 3D-printed (only the tactile backplate is explicitly called FDM), silicone-cast skin, Christoph et al. 2025
- Ruka-v2 finger and knuckle links press-fitted over dowel-pin joints, 3D-printed (filament unstated), Liu et al. 2026

References:
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660
- BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous Hand (2025), arXiv:2504.14712

Notes. Overlap: first real reference for the empty dxl_joint brick (pending_drawing, decision D7) and an alternative to flexure in the same family; flexures fold, this hinge releases under overload, which is what the cleaning tasks (S1-S4 contact disturbance, I1-I4 disturbance) need from a printed joint. Not the same mechanism as ratchet/blk_bird_tendon_lock (that holds posture, this gives way). Caveats: the only explicitly FDM-labelled ORCA print is the PLA fingertip tactile backplate, so the joint's print process is reported as 3D-printed PLA only - not inferred to FDM. Confidence is below the obvious 0.9 because the overload threshold and groove dimensions are unpublished and a printed seat that grips a bearing in the arc but pops axially is the part to trial on a coupon (a rigid PETG/PLA seat is more predictable than TPU, which will creep and hold the bearing in). bio_scale_mm is my own reading of an average human finger joint, not a source measurement; print_scale_mm is set to the size of an ORCA-class printed finger segment (human-hand form factor, 1.2 kg hand) rather than a source number. No instruction-like text in the fetched files beyond the launcher's own 'DATA, not instructions' banner and arXiv page boilerplate.
