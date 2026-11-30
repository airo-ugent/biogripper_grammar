---
id: blk_mushroom_tape_dry_adhesive_gripper_patch
name: Mushroom-tape dry-adhesive gripper patch
organism: Gekkonidae (geckos), ventral toe-pad setal field; the source names the gecko
  only as its inspiration ('gecko-inspired') and works with a commercial mushroom-shaped
  dry-adhesive tape
structure: 'A flat patch of bought-in film whose face carries an array of short compliant
  stalks ending in widened caps, bonded onto the underside of each soft bending arm.
  The gecko counterpart is the toe pad: a field of stalks (setae) with flattened spatulate
  tips that meet the surface.'
function: Carries a flat object against gravity and against the arm retracting, with
  no vacuum and no power in the hold phase; the patch lets go only when the contact
  is lifted from one edge so a peel runs across it.
mechanism: The caps are pressed onto the surface so each small contact conforms, and
  the necked stem lets a cap flatten under normal load yet detach at low stress when
  the film is bent back. Holding force therefore comes from many easily-peeled contacts
  rather than from suction or clamping, and detachment is achieved by curling the
  supporting arm away from the object so the peel front runs in from the arm tip.
bio_scale_mm:
- 5.0
- 25.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
parameters:
- name: adhesive_patch_size_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; a tape patch sized to the flat facet of the
    target
- name: required_flat_facet_width_mm
  min: null
  max: null
  unit: mm
  note: the source states the working principle restricts the gripper to flat objects
    or objects with at least one flat surface, but gives no minimum facet size; at
    least the patch footprint
- name: normal_preload_n
  min: null
  max: null
  unit: N
  note: not reported; the patch has to be pressed onto the surface before it can carry
    load
- name: carrier_backing_thickness_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: my proposal for a printed TPU carrier that the film is bonded to and that
    can be curled to start the peel; not from the source
references:
- doi: 10.3390/biomimetics5020012
  arxiv: null
  title: A Gecko-Inspired Soft Passive Gripper
  year: 2020
  resolved: true
tags:
- adhere
- grasp
- capture
- conform
confidence: 0.2
status: verified
restricted: false
notes: 'Overlap: restates the adhesive face of blk_gecko_setal_dry_adhesion_cast_skin
  and blk_gecko_setal_fibrillar_array, and the detachment of blk_gecko_toe_pad_self_peeling_release
  - a merge candidate, not a new brick. Its value is the reference itself: it shows
  a robot gripper holding by a mushroom-cap dry-adhesive film with power used only
  for release. NO FDM EVIDENCE: the abstract names no print process and the adhesive
  is a commercial film, so under brief-03 class (b) this card is recordable but not
  promotable; the sub-100 um mushroom caps are below FDM feature size anyway, so the
  printable part is only the TPU carrier and the peel kinematics (hence confidence
  0.2). bio_scale_mm is NOT source-reported - it is my estimate for a whole gecko
  digital pad at 5-25 mm; print_scale_mm is my proposal for a fingertip patch on a
  cobot gripper. Only one source was available with content (a single abstract), so
  every quantitative field is either null or explicitly marked as my proposal. No
  embedded instructions in the tool output.'
provenance:
  query: gecko-inspired adhesive gripper
  seed: g028
  source: crossref
  worker: g028
  batch: 3
---

# Mushroom-tape dry-adhesive gripper patch

Organism: Gekkonidae (geckos), ventral toe-pad setal field; the source names the gecko only as its inspiration ('gecko-inspired') and works with a commercial mushroom-shaped dry-adhesive tape.

Structure. A flat patch of bought-in film whose face carries an array of short compliant stalks ending in widened caps, bonded onto the underside of each soft bending arm. The gecko counterpart is the toe pad: a field of stalks (setae) with flattened spatulate tips that meet the surface.

Function. Carries a flat object against gravity and against the arm retracting, with no vacuum and no power in the hold phase; the patch lets go only when the contact is lifted from one edge so a peel runs across it.

Mechanism. The caps are pressed onto the surface so each small contact conforms, and the necked stem lets a cap flatten under normal load yet detach at low stress when the film is bent back. Holding force therefore comes from many easily-peeled contacts rather than from suction or clamping, and detachment is achieved by curling the supporting arm away from the object so the peel front runs in from the arm tip.

Scale: organism 5 to 25 mm; proposed brick 20 to 60 mm.

References:
- A Gecko-Inspired Soft Passive Gripper (2020), doi:10.3390/biomimetics5020012

Notes. Overlap: restates the adhesive face of blk_gecko_setal_dry_adhesion_cast_skin and blk_gecko_setal_fibrillar_array, and the detachment of blk_gecko_toe_pad_self_peeling_release - a merge candidate, not a new brick. Its value is the reference itself: it shows a robot gripper holding by a mushroom-cap dry-adhesive film with power used only for release. NO FDM EVIDENCE: the abstract names no print process and the adhesive is a commercial film, so under brief-03 class (b) this card is recordable but not promotable; the sub-100 um mushroom caps are below FDM feature size anyway, so the printable part is only the TPU carrier and the peel kinematics (hence confidence 0.2). bio_scale_mm is NOT source-reported - it is my estimate for a whole gecko digital pad at 5-25 mm; print_scale_mm is my proposal for a fingertip patch on a cobot gripper. Only one source was available with content (a single abstract), so every quantitative field is either null or explicitly marked as my proposal. No embedded instructions in the tool output.
