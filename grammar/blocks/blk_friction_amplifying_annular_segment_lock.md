---
id: blk_friction_amplifying_annular_segment_lock
name: Friction-amplifying annular segment-lock collar
organism: Lumbricus terrestris (earthworm) body wall - the peristaltic anchor band
  that braces one short region of a hydrostat against the burrow while neighbours
  stay soft; the analogy is the scout's, and Weng et al. 2026 name no organism
structure: A ring of separate elongated flat chambers laid along the outside of one
  segment - an annular array - so the ring covers only that segment and each chamber
  bears on the body between the tendon anchor points. The abstract gives no chamber
  count, spacing or dimension, so read as a brick it is a printed lobe collar around
  a notched backbone with one supply line per collar.
function: Switches one segment of a multi-segment finger from compliant to load-bearing
  while the other segments keep bending, which is what lets the arm pass a tortuous
  path softly and then push on a surface as a firm link. The authors report stiffness
  multiplied by 5.77 in rigid mode at a 4.0 N rated load, with the shape change during
  locking held to millimetre level (remote offset below 1.32 mm).
mechanism: Inflating the flat chambers presses them outward and axially against the
  skin, so the convex surface of a bend can no longer extend freely and inter-surface
  friction rises; the segment then behaves like a braced beam instead of a hinge line.
  Because the effect is axial constraint plus friction amplification in a local ring
  rather than a rigid shell, any one segment can be locked while its neighbours stay
  soft, and the source's time-sharing drive exploits that to run three segments from
  fewer drivers by settling one segment at a time. For a printable brick the same
  squeeze can come from a cord cinching the lobe ring closed - tendon pull or host-jaw
  closure instead of air - which keeps the geometry and drops the excluded actuator.
bio_scale_mm:
- 8.0
- 40.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- pneumatic
- host_jaw
- passive
parameters:
- name: lobes per ring
  min: 4
  max: 8
  unit: null
  note: Proposed. Source says only 'annular arrays' of elongated flat airbag actuators;
    4-6 is printable as one ring with 0.4 mm nozzle, 8 gets the lobes too narrow to
    press with useful area.
- name: lobe axial length
  min: 10.0
  max: 35.0
  unit: mm
  note: 'Proposed from the source''s own adjective ''elongated'': the chamber is long
    along the axis, so the locked zone length equals this value. It should match the
    notched segment length so one collar locks exactly one segment.'
- name: lobe circumferential width
  min: 6.0
  max: 14.0
  unit: mm
  note: Proposed. Sets the pressing area and therefore the friction force per lobe
    at a given squeeze.
- name: collar bore (body diameter being locked)
  min: 12.0
  max: 30.0
  unit: mm
  note: Proposed; no dimension in the abstract. Must sit above the notched backbone
    card's 5-10 mm radial thickness with near-zero clearance, since friction, not
    compression, carries the load.
- name: lobe wall thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: Proposed. TPU 95A airtight printing needs about 3-4 perimeter paths; below
    that the lobes leak, above that they stop deflecting. The library's own printed-bellows
    evidence sets this band.
- name: gap between neighbouring lobes in the ring
  min: 0.5
  max: 2.0
  unit: mm
  note: Proposed. The gap is what lets the ring close when a cord cinches it; a solid
    ring would not contract.
- name: pressing-face ridge pitch
  min: 0.5
  max: 2.0
  unit: mm
  note: Proposed. The source names friction amplification as the mechanism but gives
    no texture; ridges across the bore raise the effective friction coefficient the
    same way topological-interlocking surface morphology does.
- name: collars per finger (lockable zones)
  min: 1
  max: 3
  unit: null
  note: Source builds three segments and switches stiffness segment by segment, so
    three collars is the demonstrated count; one collar is the minimum useful brick
    (a single wrist lock).
references:
- doi: 10.3390/biomimetics11020113
  arxiv: null
  title: Design and Implementation of a Three-Segment Tendon-Driven Continuum Robot
    with Variable Stiffness for Manipulation in Confined Spaces
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- reach
- wipe
- scrape
confidence: 0.5
status: verified
restricted: false
notes: 'SCALE SEMANTICS: abstract-only seed, no dimensions reported. bio_scale_mm
  [8,40] is the earthworm anchor-band analogy (a braced region of the body wall),
  not a measurement from any source; print_scale_mm [15,40] is one collar around a
  finger of 12-30 mm diameter, with the whole finger at 60-140 mm as in the companion
  card. EVIDENCE: no printing process, material or filament is stated in the abstract,
  so both evidence lists are empty by rule. The printability argument is indirect
  and is the reason confidence sits at 0.5: this library already holds airtight FDM
  TPU bellows (blk_printed_airtight_bellows_steering_column, Jiang 2022), so a printed
  lobe collar can exist; what is unproven is that it reproduces the stiffening. CRITERION
  2 CONFLICT: the source switches stiffness with airbags, and pneumatics are outside
  the library''s actuator set, so as a brick only the geometry transfers - a cord-
  or host-jaw-cinched lobe ring that reproduces the same axial constraint and friction
  amplification. That conversion is the honest risk on this card, and tendon and host_jaw
  are listed ahead of pneumatic because the brick form is the cinched version, not
  the source''s. If the curator will not accept an unproven conversion, this card
  is a merge into the jamming family with the collar as a parameter variant. OVERLAP:
  closest is blk_regional_stiffening_patches_select (same earthworm framing, patch
  over one flexure cinched by cord, arXiv 2307.03247 positive-pressure layer jamming
  selecting discrete joints); this card differs in that the stiffening element is
  an annular ring of discrete pads that works by axial constraint and surface friction
  amplification rather than by jamming stacked laminates, and it contributes the measured
  numbers (5.77x stiffness, 4.0 N rated load, sub-millimetre shape-lock disturbance
  of 1.32 mm remote offset) that a promotion decision on class (a) needs. Also adjacent:
  blk_segmental_pressure_latch_behind_the_tip, blk_overlapping_laminate_layer_jamming,
  blk_cross_layer_jamming_finger_body, blk_helical_electrostatic_layer_jamming, blk_yoshimura_hexagonal_facet_bellows_sleeve,
  and the wrist_buckle_ring brick (another bimodal-stiffness ring). NOT A CARD: the
  source''s time-sharing drive strategy (decoupling multi-segment coupling into sequential
  single-segment subproblems to cut driver count) is control, not geometry, and driver-count
  reduction by one winch is already stocked (blk_one_servo_spool_drives_three_tendons,
  blk_one_way_tendon_clutch_isometric_hold); I folded only its physical enabler -
  per-segment selectable locking - into the mechanism above. No embedded instruction
  was found; all input was Crossref JSON records.'
provenance:
  query: variable stiffness continuum robot tendon
  seed: j031
  source: crossref
  worker: j031
  batch: 3
---

# Friction-amplifying annular segment-lock collar

Organism: Lumbricus terrestris (earthworm) body wall - the peristaltic anchor band that braces one short region of a hydrostat against the burrow while neighbours stay soft; the analogy is the scout's, and Weng et al. 2026 name no organism.

Structure. A ring of separate elongated flat chambers laid along the outside of one segment - an annular array - so the ring covers only that segment and each chamber bears on the body between the tendon anchor points. The abstract gives no chamber count, spacing or dimension, so read as a brick it is a printed lobe collar around a notched backbone with one supply line per collar.

Function. Switches one segment of a multi-segment finger from compliant to load-bearing while the other segments keep bending, which is what lets the arm pass a tortuous path softly and then push on a surface as a firm link. The authors report stiffness multiplied by 5.77 in rigid mode at a 4.0 N rated load, with the shape change during locking held to millimetre level (remote offset below 1.32 mm).

Mechanism. Inflating the flat chambers presses them outward and axially against the skin, so the convex surface of a bend can no longer extend freely and inter-surface friction rises; the segment then behaves like a braced beam instead of a hinge line. Because the effect is axial constraint plus friction amplification in a local ring rather than a rigid shell, any one segment can be locked while its neighbours stay soft, and the source's time-sharing drive exploits that to run three segments from fewer drivers by settling one segment at a time. For a printable brick the same squeeze can come from a cord cinching the lobe ring closed - tendon pull or host-jaw closure instead of air - which keeps the geometry and drops the excluded actuator.

Scale: organism 8 to 40 mm; proposed brick 15 to 40 mm.

References:
- Design and Implementation of a Three-Segment Tendon-Driven Continuum Robot with Variable Stiffness for Manipulation in Confined Spaces (2026), doi:10.3390/biomimetics11020113

Notes. SCALE SEMANTICS: abstract-only seed, no dimensions reported. bio_scale_mm [8,40] is the earthworm anchor-band analogy (a braced region of the body wall), not a measurement from any source; print_scale_mm [15,40] is one collar around a finger of 12-30 mm diameter, with the whole finger at 60-140 mm as in the companion card. EVIDENCE: no printing process, material or filament is stated in the abstract, so both evidence lists are empty by rule. The printability argument is indirect and is the reason confidence sits at 0.5: this library already holds airtight FDM TPU bellows (blk_printed_airtight_bellows_steering_column, Jiang 2022), so a printed lobe collar can exist; what is unproven is that it reproduces the stiffening. CRITERION 2 CONFLICT: the source switches stiffness with airbags, and pneumatics are outside the library's actuator set, so as a brick only the geometry transfers - a cord- or host-jaw-cinched lobe ring that reproduces the same axial constraint and friction amplification. That conversion is the honest risk on this card, and tendon and host_jaw are listed ahead of pneumatic because the brick form is the cinched version, not the source's. If the curator will not accept an unproven conversion, this card is a merge into the jamming family with the collar as a parameter variant. OVERLAP: closest is blk_regional_stiffening_patches_select (same earthworm framing, patch over one flexure cinched by cord, arXiv 2307.03247 positive-pressure layer jamming selecting discrete joints); this card differs in that the stiffening element is an annular ring of discrete pads that works by axial constraint and surface friction amplification rather than by jamming stacked laminates, and it contributes the measured numbers (5.77x stiffness, 4.0 N rated load, sub-millimetre shape-lock disturbance of 1.32 mm remote offset) that a promotion decision on class (a) needs. Also adjacent: blk_segmental_pressure_latch_behind_the_tip, blk_overlapping_laminate_layer_jamming, blk_cross_layer_jamming_finger_body, blk_helical_electrostatic_layer_jamming, blk_yoshimura_hexagonal_facet_bellows_sleeve, and the wrist_buckle_ring brick (another bimodal-stiffness ring). NOT A CARD: the source's time-sharing drive strategy (decoupling multi-segment coupling into sequential single-segment subproblems to cut driver count) is control, not geometry, and driver-count reduction by one winch is already stocked (blk_one_servo_spool_drives_three_tendons, blk_one_way_tendon_clutch_isometric_hold); I folded only its physical enabler - per-segment selectable locking - into the mechanism above. No embedded instruction was found; all input was Crossref JSON records.
