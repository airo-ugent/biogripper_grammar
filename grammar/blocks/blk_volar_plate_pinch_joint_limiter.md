---
id: blk_volar_plate_pinch_joint_limiter
name: Volar plate pinch joint limiter
organism: Homo sapiens (fibrocartilaginous volar plate of the finger, which the source
  names as its model for limiting joint overextension)
structure: Passive joint limiters fitted to an open-source, predominantly 3D-printed
  two-finger parallel-linkage gripper, positioned so the linkage cannot be driven
  past a set extension into mechanically undesirable configurations; at contact the
  limiter becomes part of the load-bearing structure of the pinch.
function: In the finger it stops the joint hyperextending under load; in the gripper
  the same stop excludes bad configurations from the reachable set, carries part of
  the pinch load when the fingers press on an object, and reshapes the operating region
  so a reinforcement-learning policy can be trained on it.
mechanism: Closed-chain linkages couple both actuators and contain singularities,
  so position alone does not say what the jaws will do; the limiter converts that
  problem into a hard mechanical boundary. When a joint runs onto the limiter, further
  motion is blocked by contact and the force path diverts through the limiter into
  the frame, which is why it participates in load transmission during pinch grasping.
  With the undesirable postures mechanically removed, the same gripper achieved pose
  adjustments within 5 mm and 5 deg and caught rolling balls by pinch grasp with a
  72.5% average success rate.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- D-PALI-E parallel linkage pinch gripper, predominantly 3D-printed including the
  passive joint limiters (process and material not stated in the abstract), Jin et
  al. 2026
actuation:
- servo
- passive
parameters:
- name: limiter stop angle
  min: null
  max: null
  unit: deg
  note: the source's key design value but not given in the abstract; a template must
    expose it as the extension limit, by analogy 0-10 deg shy of the linkage singularity
- name: finger link length
  min: 40
  max: 90
  unit: mm
  note: my proposal for a planar pinch gripper finger; no part dimensions reported
- name: achieved pose adjustment accuracy
  min: 5
  max: 5
  unit: mm
  note: stated, with 5 deg, for quasi-static reorientation and repositioning
- name: dynamic pinch success on rolling balls
  min: 72.5
  max: 72.5
  unit: '%'
  note: stated average across ball sizes and roll directions
references:
- doi: 10.1002/aisy.70542
  arxiv: null
  title: Reinforcement Learning With a Low-Cost Parallel Linkage Gripper for Static
    and Dynamic Planar In-Hand Manipulation
  year: 2026
  resolved: true
tags:
- grasp
- lock
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: same biological model as blk_volar_plate_tethered_glide_stop (human
  PIP volar plate as a stop), but that brick tethers the glide like a ligament, whereas
  here the limiter is a hard contact face that joins the load path and prunes the
  policy''s configuration space; treat this as that brick''s printed implementation
  reference and a candidate merge. bio_scale_mm 15-30 mm is my estimate of a human
  finger joint span - the source reports no anatomical dimension - and print_scale_mm
  40-90 mm my proposal for the finger of a planar pinch gripper. Abstract only, no
  full text supplied, so stop geometry, material and process are unverified and nothing
  entered fdm_evidence.'
provenance:
  query: single servo linkage finger 3D printed gripper
  seed: k006
  source: s2
  worker: k006
  batch: 2
---

# Volar plate pinch joint limiter

Organism: Homo sapiens (fibrocartilaginous volar plate of the finger, which the source names as its model for limiting joint overextension).

Structure. Passive joint limiters fitted to an open-source, predominantly 3D-printed two-finger parallel-linkage gripper, positioned so the linkage cannot be driven past a set extension into mechanically undesirable configurations; at contact the limiter becomes part of the load-bearing structure of the pinch.

Function. In the finger it stops the joint hyperextending under load; in the gripper the same stop excludes bad configurations from the reachable set, carries part of the pinch load when the fingers press on an object, and reshapes the operating region so a reinforcement-learning policy can be trained on it.

Mechanism. Closed-chain linkages couple both actuators and contain singularities, so position alone does not say what the jaws will do; the limiter converts that problem into a hard mechanical boundary. When a joint runs onto the limiter, further motion is blocked by contact and the force path diverts through the limiter into the frame, which is why it participates in load transmission during pinch grasping. With the undesirable postures mechanically removed, the same gripper achieved pose adjustments within 5 mm and 5 deg and caught rolling balls by pinch grasp with a 72.5% average success rate.

Scale: organism 15 to 30 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- D-PALI-E parallel linkage pinch gripper, predominantly 3D-printed including the passive joint limiters (process and material not stated in the abstract), Jin et al. 2026

References:
- Reinforcement Learning With a Low-Cost Parallel Linkage Gripper for Static and Dynamic Planar In-Hand Manipulation (2026), doi:10.1002/aisy.70542

Notes. OVERLAP: same biological model as blk_volar_plate_tethered_glide_stop (human PIP volar plate as a stop), but that brick tethers the glide like a ligament, whereas here the limiter is a hard contact face that joins the load path and prunes the policy's configuration space; treat this as that brick's printed implementation reference and a candidate merge. bio_scale_mm 15-30 mm is my estimate of a human finger joint span - the source reports no anatomical dimension - and print_scale_mm 40-90 mm my proposal for the finger of a planar pinch gripper. Abstract only, no full text supplied, so stop geometry, material and process are unverified and nothing entered fdm_evidence.
