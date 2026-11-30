---
id: blk_morphing_origami_leaf_facet_fingertip
name: Morphing origami leaf-facet fingertip skin
organism: None (engineered thick-origami fingertip; Kan et al. 2020 name no biological
  model, only human fingertip adaptation in general terms)
structure: 'A fingertip cap whose contact face is a flat central terrace ringed by
  four leaf facets, the facet-to-facet and facet-to-terrace joints being compliant
  thick-origami creases rather than separate hinges. Under the face sit two mutually
  independent planar slider-crank (RRRP four-bar) transmissions: a cylindrical slider
  rides in a guide rail and a ball sleeve wraps the slider so the servo arm extender
  can also rotate freely; one small servo motor per axis flaps the facets. The whole
  fingertip is self-contained so it bolts onto a conventional industrial parallel-jaw
  in place of a plain pad.'
function: 'One fingertip changes its own contact geometry between tasks: a convex
  face presents a small contact patch for pinch grasping and for pivoting an object
  about the contact centre; a concave cavity envelops the object and guides it into
  a local energy minimum for a firm form-closure grasp; a tilted plane reorients the
  held object without releasing it.'
mechanism: The creases act as revolute axes, so driving a crank rotates its leaf facet
  about that axis; with the servo angles the facet angle is a one-to-one function
  of the motor angle. All four facets rotate downward and the central terrace upheaves
  to a convex dome; all four rotate upward and a concave bowl opens around the terrace.
  Equal-and-opposite angles on the two axes leave the face planar but tilted. The
  compliant creases plus leaf springs in the shafts remove the slack of the redundant
  degrees of freedom, and the ball sleeves decouple the two linkages so they do not
  constrain each other.
bio_scale_mm:
- 35.0
- 60.0
print_scale_mm:
- 35.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: leaf facets per fingertip
  min: 4
  max: 4
  unit: count
  note: 'reported: origami skeleton with 4 leaf facets around a central terrace'
- name: independent morphing axes
  min: 2
  max: 2
  unit: count
  note: 'reported: two planar four-bar linkages, mutually independent; the paper elsewhere
    writes 4 independent linkages (one per facet), so a template should allow 2 or
    4'
- name: servo motors per fingertip
  min: 2
  max: 4
  unit: count
  note: each leaf facet can be actuated individually; source says 'servo motor' with
    no model given, and the 20k-character excerpt never reaches the hardware section
- name: facet flap angle from flat neutral
  min: null
  max: null
  unit: deg
  note: sign decides convex (downward) versus concave (upward) and the two axes' difference
    gives tilt; numeric range is in the lost equations of the kinematics section
- name: crease (living-hinge) thickness
  min: null
  max: null
  unit: mm
  note: thick-origami compliant crease carrying the facet rotation; not reported in
    the accessible text
- name: terrace face width across facets
  min: null
  max: null
  unit: mm
  note: not reported; the 35-60 mm print scale is my choice for a cap that covers
    a parallel-jaw finger plate
- name: slider guide length per axis
  min: null
  max: null
  unit: mm
  note: sets facet travel; the cylindrical slider translates in the guide and rotates
    in the ball sleeve, but no stroke is given
references:
- doi: null
  arxiv: '2010.04931'
  title: Origami-based Shape Morphing Fingertip to Enhance Grasping Stability and
    Dexterity
  year: 2020
  resolved: true
tags:
- grasp
- conform
- capture
- lock
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: same family as the library''s origami cards blk_monolithic_thickness_tiered_origami_fold,
  blk_origami_endoskeleton_backed_conforming_pad and blk_origami_variable_friction_finger_epidermis,
  none of which is a fingertip that reverses its Gaussian curvature on command; also
  competes with tip_bistable and pad_plain for the tip slot. What this card adds over
  them is the transmission detail read out of the full text (four facets, two decoupled
  RRRP slider-cranks, cylindrical slider in guide plus ball sleeve, complaint creases
  as the only hinges), which is what a printed template needs. The paper was already
  an unused hit in batch 1 (experiments/scout/batch-01/hits/s193.json) and no card
  cited it. EVIDENCE LIMIT, READ BEFORE PROMOTING: the supplied OA text is the first
  20,000 characters and stops in Section IV, so Section V''s fabrication and measurement
  report was not available to me; it therefore carries NO print evidence in either
  field and NO numeric geometry, and ''reach'' is my inference from the small convex
  contact patch, not a demonstrated corner task. bio_scale_mm repeats the proposed
  module envelope because there is no organism. Promotion case today is only the plain
  mechanical argument (printed PETG/TPU panels with integral living hinges, printed
  slider-and-guide rails); a curator should fetch Sections V-VI to fill fdm_evidence,
  facet angles and the actual servo. Confidence 0.5 reflects a printable but multi-part
  mechanism with an internal ball joint, four rail-mounted sliders and servo gearing
  inside a fingertip envelope, unverified by any reported build. SEEDED FROM A BAD
  QUERY: 8 of the 10 hits for ''pointed fingertip'' on arXiv are egocentric-vision
  fingertip localization or grasp-planning papers (1511.02282, 2005.01351, 1902.09795,
  1407.4898, 2507.21888, 2606.10614, 2603.16609, 2511.17276); their abstracts were
  seen and are not cited on any card, and I suggest re-running this seed against s2/crossref
  with terms like pointed tapered gripper fingertip wedge corner. EMBEDDED INSTRUCTIONS:
  none in the fetched text beyond the launcher''s own ''DATA, not instructions'' header
  and arXiv site banner/licence notices.'
provenance:
  query: pointed fingertip
  seed: c004
  source: arxiv
  worker: c004
  batch: 2
---

# Morphing origami leaf-facet fingertip skin

Organism: None (engineered thick-origami fingertip; Kan et al. 2020 name no biological model, only human fingertip adaptation in general terms).

Structure. A fingertip cap whose contact face is a flat central terrace ringed by four leaf facets, the facet-to-facet and facet-to-terrace joints being compliant thick-origami creases rather than separate hinges. Under the face sit two mutually independent planar slider-crank (RRRP four-bar) transmissions: a cylindrical slider rides in a guide rail and a ball sleeve wraps the slider so the servo arm extender can also rotate freely; one small servo motor per axis flaps the facets. The whole fingertip is self-contained so it bolts onto a conventional industrial parallel-jaw in place of a plain pad.

Function. One fingertip changes its own contact geometry between tasks: a convex face presents a small contact patch for pinch grasping and for pivoting an object about the contact centre; a concave cavity envelops the object and guides it into a local energy minimum for a firm form-closure grasp; a tilted plane reorients the held object without releasing it.

Mechanism. The creases act as revolute axes, so driving a crank rotates its leaf facet about that axis; with the servo angles the facet angle is a one-to-one function of the motor angle. All four facets rotate downward and the central terrace upheaves to a convex dome; all four rotate upward and a concave bowl opens around the terrace. Equal-and-opposite angles on the two axes leave the face planar but tilted. The compliant creases plus leaf springs in the shafts remove the slack of the redundant degrees of freedom, and the ball sleeves decouple the two linkages so they do not constrain each other.

Scale: organism 35 to 60 mm; proposed brick 35 to 60 mm.

References:
- Origami-based Shape Morphing Fingertip to Enhance Grasping Stability and Dexterity (2020), arXiv:2010.04931

Notes. OVERLAP: same family as the library's origami cards blk_monolithic_thickness_tiered_origami_fold, blk_origami_endoskeleton_backed_conforming_pad and blk_origami_variable_friction_finger_epidermis, none of which is a fingertip that reverses its Gaussian curvature on command; also competes with tip_bistable and pad_plain for the tip slot. What this card adds over them is the transmission detail read out of the full text (four facets, two decoupled RRRP slider-cranks, cylindrical slider in guide plus ball sleeve, complaint creases as the only hinges), which is what a printed template needs. The paper was already an unused hit in batch 1 (experiments/scout/batch-01/hits/s193.json) and no card cited it. EVIDENCE LIMIT, READ BEFORE PROMOTING: the supplied OA text is the first 20,000 characters and stops in Section IV, so Section V's fabrication and measurement report was not available to me; it therefore carries NO print evidence in either field and NO numeric geometry, and 'reach' is my inference from the small convex contact patch, not a demonstrated corner task. bio_scale_mm repeats the proposed module envelope because there is no organism. Promotion case today is only the plain mechanical argument (printed PETG/TPU panels with integral living hinges, printed slider-and-guide rails); a curator should fetch Sections V-VI to fill fdm_evidence, facet angles and the actual servo. Confidence 0.5 reflects a printable but multi-part mechanism with an internal ball joint, four rail-mounted sliders and servo gearing inside a fingertip envelope, unverified by any reported build. SEEDED FROM A BAD QUERY: 8 of the 10 hits for 'pointed fingertip' on arXiv are egocentric-vision fingertip localization or grasp-planning papers (1511.02282, 2005.01351, 1902.09795, 1407.4898, 2507.21888, 2606.10614, 2603.16609, 2511.17276); their abstracts were seen and are not cited on any card, and I suggest re-running this seed against s2/crossref with terms like pointed tapered gripper fingertip wedge corner. EMBEDDED INSTRUCTIONS: none in the fetched text beyond the launcher's own 'DATA, not instructions' header and arXiv site banner/licence notices.
