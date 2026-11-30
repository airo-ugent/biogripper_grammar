---
id: blk_weaver_fibre_pull_out_inspection_grip
name: Weaver fibre pull-out inspection grip
organism: Ploceus philippinus (Baya weaver), family Ploceidae
structure: A slender, tapering bill whose tip is thin enough to be pushed between
  the woven strips of a nest wall, with the narrow closed tomia at the tip forming
  a small point-first wedge that can catch a single looped fibre from underneath.
  The functional unit is the whole bill used as a probe and hook, not the cutting
  edge itself.
function: 'The inspecting female pokes her beak into the wall of a finished nest and
  pulls: a fibre that comes away tells her the building is not up to standard and
  she rejects that nest architect, while a wall that resists her withdrawal passes.
  It is a grip that both samples the material and tests the joint it belongs to.'
mechanism: A thin tapered tongue is inserted into a woven lattice, rotated or lifted
  so its underside engages one loop, then loaded in withdrawal; the loop rolls down
  the taper and tightens, so holding force grows with the pull instead of with the
  insert force. The engagement is reversible only by pushing the fibre back along
  the taper, which gives the grip a built-in one-way character and, in a print, a
  slip event that reads as feedback that no medium is held.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- tendon
parameters:
- name: probe_tongue_length_mm
  min: 8
  max: 25
  unit: mm
  note: Proposed; sized to the passerine bill scale, long enough to reach under a
    laid cloth edge
- name: probe_tip_thickness_mm
  min: 1.2
  max: 3.5
  unit: mm
  note: Proposed; must pass between the weft of a wipe cloth or into a woven lattice
    without spreading it
- name: undercut_hook_depth_mm
  min: 0.4
  max: 1.8
  unit: mm
  note: Proposed; stand-off of the undercut below the tongue face, sets the smallest
    loop it can catch
- name: loop_capture_gap_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: Proposed; loop or cloth-edge bundle that can enter the hook before loading
- name: tongue_taper_half_angle_deg
  min: 6
  max: 20
  unit: deg
  note: Proposed; shallow enough to self-tighten under withdrawal rather than act
    as a wedge that opens the weave
- name: engaged_fibre_diameter_mm
  min: 0.2
  max: 3.0
  unit: mm
  note: Proposed; spans a nest-plant fibre at the low end and a folded cloth or tape
    edge at the high end
- name: hook_wall_thickness_mm
  min: 1.6
  max: 3.0
  unit: mm
  note: Proposed; minimum single-wall TPU/PETG section before the hook peels on first
    withdrawal
references:
- doi: 10.59467/jebs.2024.38.75
  arxiv: null
  title: Selection of Nesting Platform and Architectural Design Significantly Impact
    on Mate Choice in Baya Weaver Bird, Ploceus philippinus Linnaeus 1766
  year: 2024
  resolved: true
- doi: 10.1016/j.cub.2022.06.078
  arxiv: null
  title: Nests and nest building in birds.
  year: 2022
  resolved: true
tags:
- grasp
- capture
- lock
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: strong with blk_weaver_beak_knot_loop_strand_anchor (weaver beak
  anchoring a strand during weaving) and partly with blk_perching_claw_hook_form_closure;
  what this card adds is the withdrawal-loaded undercut as a grip-state test, from
  the female''s poke-and-pull-out inspection described in the 2024 Baya weaver abstract,
  which no existing brick name covers. No numeric morphology in any source: the abstract
  reports the behaviour only, so bio_scale_mm [10,20] is my estimate of a small weaver''s
  bill length from general knowledge, not from the text, and every parameter is a
  proposed print value. Self-tightening of a loop on a taper is my mechanical inference.
  Print scale 20-60 mm chosen as a fingertip-length probing tongue that can reach
  under a cloth laid on a curved surface; printable in one TPU wall with the hook
  as a monolithic part. Risk: an undercut that thin is the first thing to tear, so
  the template should offer the hook as a replaceable insert.'
provenance:
  query: weaver bird nest building beak
  seed: m013
  source: s2
  worker: m013
  batch: 3
---

# Weaver fibre pull-out inspection grip

Organism: Ploceus philippinus (Baya weaver), family Ploceidae.

Structure. A slender, tapering bill whose tip is thin enough to be pushed between the woven strips of a nest wall, with the narrow closed tomia at the tip forming a small point-first wedge that can catch a single looped fibre from underneath. The functional unit is the whole bill used as a probe and hook, not the cutting edge itself.

Function. The inspecting female pokes her beak into the wall of a finished nest and pulls: a fibre that comes away tells her the building is not up to standard and she rejects that nest architect, while a wall that resists her withdrawal passes. It is a grip that both samples the material and tests the joint it belongs to.

Mechanism. A thin tapered tongue is inserted into a woven lattice, rotated or lifted so its underside engages one loop, then loaded in withdrawal; the loop rolls down the taper and tightens, so holding force grows with the pull instead of with the insert force. The engagement is reversible only by pushing the fibre back along the taper, which gives the grip a built-in one-way character and, in a print, a slip event that reads as feedback that no medium is held.

Scale: organism 10 to 20 mm; proposed brick 20 to 60 mm.

References:
- Selection of Nesting Platform and Architectural Design Significantly Impact on Mate Choice in Baya Weaver Bird, Ploceus philippinus Linnaeus 1766 (2024), doi:10.59467/jebs.2024.38.75
- Nests and nest building in birds. (2022), doi:10.1016/j.cub.2022.06.078

Notes. Overlap: strong with blk_weaver_beak_knot_loop_strand_anchor (weaver beak anchoring a strand during weaving) and partly with blk_perching_claw_hook_form_closure; what this card adds is the withdrawal-loaded undercut as a grip-state test, from the female's poke-and-pull-out inspection described in the 2024 Baya weaver abstract, which no existing brick name covers. No numeric morphology in any source: the abstract reports the behaviour only, so bio_scale_mm [10,20] is my estimate of a small weaver's bill length from general knowledge, not from the text, and every parameter is a proposed print value. Self-tightening of a loop on a taper is my mechanical inference. Print scale 20-60 mm chosen as a fingertip-length probing tongue that can reach under a cloth laid on a curved surface; printable in one TPU wall with the hook as a monolithic part. Risk: an undercut that thin is the first thing to tear, so the template should offer the hook as a replaceable insert.
