---
id: blk_inrolled_lobe_rims_retain_prey
name: Inrolled lobe rims retain prey
organism: Aldrovanda vesiculosa (waterwheel plant)
structure: The two trap lobes are convex as seen from outside and their margins are
  folded inward, so the shut trap presents two overlapping soft lips around a narrow
  central seam, with the trigger hairs standing inside that rim.
function: 'Supports capture and retention once the trap has fired: the closing convex
  lobes move water and prey toward the middle instead of squirting it out, and the
  inrolled rims close off the escape path along the lobe edge, holding slippery animals
  inside.'
mechanism: 'Purely passive geometry of a closing soft shell: outward convexity converts
  lobe travel into inward migration of anything caught between the lobes, and the
  rolled lips overhang the seam so an item pulling outward catches behind the edge
  instead of sliding straight out. It is imperfect - 9 of 14 recorded capture attempts
  succeeded (about 64%), and the escapes were prey already outside the triggered trap,
  prey that freed itself after closure, or prey pressed out by the closing lobes,
  which is exactly the failure mode the rim geometry is meant to limit.'
bio_scale_mm:
- 3.0
- 5.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: rim lip radius
  min: 1
  max: 4
  unit: mm
  note: printed; the plant's infold is reported qualitatively, not dimensioned, so
    this is a fingertip-scale proposal
- name: rim overhang depth behind the seam
  min: 1.5
  max: 5
  unit: mm
  note: printed; how far the rolled margin reaches past the closing plane - the retention
    feature proper
- name: seam gap when closed
  min: 0
  max: 2
  unit: mm
  note: printed; the two lips should overlap, not meet flush
- name: lobe outer curvature radius
  min: 20
  max: 70
  unit: mm
  note: printed; convex-from-outside is the stated feature, its radius is not measured
    in the sources
- name: trap length of the organ
  min: 3
  max: 5
  unit: mm
  note: biological reference size for the whole trap carrying the rims
references:
- doi: 10.1038/s41598-019-54857-w
  arxiv: null
  title: Prey capture analyses in the carnivorous aquatic waterwheel plant (Aldrovanda
    vesiculosa L., Droseraceae)
  year: 2019
  resolved: true
- doi: 10.1093/aob/mcaa135
  arxiv: null
  title: Functional-morphological analyses of the delicate snap-traps of the aquatic
    carnivorous waterwheel plant (Aldrovanda vesiculosa) with 2D and 3D imaging techniques
  year: 2020
  resolved: true
- doi: 10.1103/physreve.84.041928
  arxiv: null
  title: Different mechanics of snap-trapping in the two closely related carnivorous
    plants Dionaea muscipula and Aldrovanda vesiculosa
  year: 2011
  resolved: true
tags:
- capture
- grasp
- lock
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: card 1 above is the same organ and the actuation half of it; this
  card isolates the retention half, which no existing brick covers for snap traps
  - blk_venus_flytrap_bistable_snapping_lobe and blk_flytrap_lobe_thickness_gradient_snap
  take the closing shell only, and blk_form_enclosing_finger_boundary_profile and
  blk_thumb_index_snap_pinch_for_limp_sheets get retention from a finger outline or
  a pinch cusp, not from an inrolled soft lip. The 64% figure is worth carrying into
  a template as an honest warning: rim geometry reduces, but does not remove, squeeze-out.
  Highest confidence of the seed because it is a printed surface feature in TPU requiring
  no actuation - propose it as a fingertip rim insert (25-60 mm) that clips or bonds
  onto a plain pad, usable on a host jaw. Only read the abstract of the 2019 prey-capture
  paper, so the rim description stays at the level its conclusion states it.'
provenance:
  query: Aldrovanda snap trap
  seed: b016
  source: openalex
  worker: b016
  batch: 3
---

# Inrolled lobe rims retain prey

Organism: Aldrovanda vesiculosa (waterwheel plant).

Structure. The two trap lobes are convex as seen from outside and their margins are folded inward, so the shut trap presents two overlapping soft lips around a narrow central seam, with the trigger hairs standing inside that rim.

Function. Supports capture and retention once the trap has fired: the closing convex lobes move water and prey toward the middle instead of squirting it out, and the inrolled rims close off the escape path along the lobe edge, holding slippery animals inside.

Mechanism. Purely passive geometry of a closing soft shell: outward convexity converts lobe travel into inward migration of anything caught between the lobes, and the rolled lips overhang the seam so an item pulling outward catches behind the edge instead of sliding straight out. It is imperfect - 9 of 14 recorded capture attempts succeeded (about 64%), and the escapes were prey already outside the triggered trap, prey that freed itself after closure, or prey pressed out by the closing lobes, which is exactly the failure mode the rim geometry is meant to limit.

Scale: organism 3 to 5 mm; proposed brick 25 to 60 mm.

References:
- Prey capture analyses in the carnivorous aquatic waterwheel plant (Aldrovanda vesiculosa L., Droseraceae) (2019), doi:10.1038/s41598-019-54857-w
- Functional-morphological analyses of the delicate snap-traps of the aquatic carnivorous waterwheel plant (Aldrovanda vesiculosa) with 2D and 3D imaging techniques (2020), doi:10.1093/aob/mcaa135
- Different mechanics of snap-trapping in the two closely related carnivorous plants Dionaea muscipula and Aldrovanda vesiculosa (2011), doi:10.1103/physreve.84.041928

Notes. Overlap: card 1 above is the same organ and the actuation half of it; this card isolates the retention half, which no existing brick covers for snap traps - blk_venus_flytrap_bistable_snapping_lobe and blk_flytrap_lobe_thickness_gradient_snap take the closing shell only, and blk_form_enclosing_finger_boundary_profile and blk_thumb_index_snap_pinch_for_limp_sheets get retention from a finger outline or a pinch cusp, not from an inrolled soft lip. The 64% figure is worth carrying into a template as an honest warning: rim geometry reduces, but does not remove, squeeze-out. Highest confidence of the seed because it is a printed surface feature in TPU requiring no actuation - propose it as a fingertip rim insert (25-60 mm) that clips or bonds onto a plain pad, usable on a host jaw. Only read the abstract of the 2019 prey-capture paper, so the rim description stays at the level its conclusion states it.
