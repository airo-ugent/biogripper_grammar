---
id: blk_sheet_insert_edge_with_flattening
name: Sheet-insert edge with flattening counter-finger
organism: Primates incl. Homo sapiens (nail-backed fingertip edge lifting a limp sheet;
  abstraction only, the source is an engineered hand)
structure: 'Two facing fingers on a two-axis servo hand: one ends in a 0.5 mm-thick
  stiff plate with a rounded top, the other a slightly compliant wooden (balsa) tip,
  and both travel on the upper half of a 20 mm-radius circular arc in a vertical plane.'
function: Separates a single piece of cloth from a 50-piece stack, holds it, and pulls
  it free without needles, adhesive or vacuum - the same operation a cleaning gripper
  needs to lift a wiping cloth off a bench or a堆 of cloths.
mechanism: 'The compliant counter-finger rolls while staying in contact at one spot,
  which flattens the surface layer without crumpling it, and while that rolling continues
  the plate edge is driven in between the layers, so the insertion length grows and
  the hold becomes stable. After the pinch, the hand peels the piece upward along
  the arc at 8 mm/s so a second layer stuck by electrostatic attraction falls off
  under its own weight rather than riding along. The whole method is limited by repeatability,
  not force: the arm positioned to +/-0.05 mm at the tip, which is why a 0.5 mm cloth
  separated reliably and 0.2 mm only under ideal position control.'
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: insert_edge_thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: bronze plate thickness = the layer spacing it can open; a printed analogue
    needs a 0.4-1.0 mm wall with a stiff polymer (PETG/PLA), not TPU
- name: min_separable_sheet_thickness
  min: 0.2
  max: 0.5
  unit: mm
  note: 0.2 mm under ideal position control, 0.5 mm demonstrated on cotton cloth
- name: sheet_thickness_span
  min: 0.1
  max: 3.0
  unit: mm
  note: cloth thicknesses the hand handled and gauged
- name: flattening_arc_radius
  min: 20
  max: 20
  unit: mm
  note: radius of the circular track the fingertips travel on during separation
- name: approach_and_peel_speed
  min: 7
  max: 8
  unit: mm/s
  note: 7 mm/s down onto the stack, 8 mm/s peel after the hold
- name: tip_positional_repeatability
  min: 0.01
  max: 0.05
  unit: mm
  note: must be small compared with sheet thickness; arm recognizability was 0.01-0.2
    mm depending on posture
- name: contact_detect_signal
  min: 35
  max: 35
  unit: mV
  note: strain-gauge output treated as first touch of the cloth layer; recalibrated
    per cloth type
- name: sheet_specimen_size
  min: 150
  max: 200
  unit: mm
  note: rectangular cloth pieces, 50 stacked
references:
- doi: 10.4188/jte1955.37.14
  arxiv: null
  title: Robot Hand with a Sensor for Cloth Handling
  year: 1991
  resolved: true
tags:
- grasp
- capture
- reach
confidence: 0.66
status: merged
restricted: false
notes: 'Overlap: tip_nail_scoop and its sources blk_primate_fingernail_scooping_edge
  / blk_nail_backed_slanted_peeling_lip, blk_one_way_compliant_fingertip_edge, plus
  the cloth-grasp lineages blk_point_line_plane_cloth_oppositional_grasp (this hand
  is literally a line contact on cloth), blk_substrate_anvil_wedge_grasp_of_limp_sheets
  and blk_human_fingertip_scoop_under_wedge. What it adds is not the edge but the
  paired motion and the numeric budget: a rolling flattening counter-finger ahead
  of a thin insert, and the tolerances (0.5 mm edge vs 0.05 mm repeatability, 7-8
  mm/s, 20 mm arc) that turn the existing scoop bricks into an operating recipe. The
  compliant counter-finger (balsa against bronze) is the part worth printing as a
  brick variant: one hard thin tip, one soft rolling tip on the same hand. Doubt:
  1991 hand, nothing printed, and the paper reports cloth sticking to cloth electrostatically
  during separation - a failure mode a printed polymer edge will inherit. Confidence
  held below the force-sensing brick because a 0.5 mm printed edge that also pierces
  a fabric layer is near the FDM resolution limit and will buckle.'
provenance:
  query: AX-12 servo robot hand
  seed: v048
  source: openalex
  worker: v048
  batch: 2
---

# Sheet-insert edge with flattening counter-finger

Organism: Primates incl. Homo sapiens (nail-backed fingertip edge lifting a limp sheet; abstraction only, the source is an engineered hand).

Structure. Two facing fingers on a two-axis servo hand: one ends in a 0.5 mm-thick stiff plate with a rounded top, the other a slightly compliant wooden (balsa) tip, and both travel on the upper half of a 20 mm-radius circular arc in a vertical plane.

Function. Separates a single piece of cloth from a 50-piece stack, holds it, and pulls it free without needles, adhesive or vacuum - the same operation a cleaning gripper needs to lift a wiping cloth off a bench or a堆 of cloths.

Mechanism. The compliant counter-finger rolls while staying in contact at one spot, which flattens the surface layer without crumpling it, and while that rolling continues the plate edge is driven in between the layers, so the insertion length grows and the hold becomes stable. After the pinch, the hand peels the piece upward along the arc at 8 mm/s so a second layer stuck by electrostatic attraction falls off under its own weight rather than riding along. The whole method is limited by repeatability, not force: the arm positioned to +/-0.05 mm at the tip, which is why a 0.5 mm cloth separated reliably and 0.2 mm only under ideal position control.

Scale: organism 12 to 25 mm; proposed brick 20 to 60 mm.

References:
- Robot Hand with a Sensor for Cloth Handling (1991), doi:10.4188/jte1955.37.14

Notes. Overlap: tip_nail_scoop and its sources blk_primate_fingernail_scooping_edge / blk_nail_backed_slanted_peeling_lip, blk_one_way_compliant_fingertip_edge, plus the cloth-grasp lineages blk_point_line_plane_cloth_oppositional_grasp (this hand is literally a line contact on cloth), blk_substrate_anvil_wedge_grasp_of_limp_sheets and blk_human_fingertip_scoop_under_wedge. What it adds is not the edge but the paired motion and the numeric budget: a rolling flattening counter-finger ahead of a thin insert, and the tolerances (0.5 mm edge vs 0.05 mm repeatability, 7-8 mm/s, 20 mm arc) that turn the existing scoop bricks into an operating recipe. The compliant counter-finger (balsa against bronze) is the part worth printing as a brick variant: one hard thin tip, one soft rolling tip on the same hand. Doubt: 1991 hand, nothing printed, and the paper reports cloth sticking to cloth electrostatically during separation - a failure mode a printed polymer edge will inherit. Confidence held below the force-sensing brick because a 0.5 mm printed edge that also pierces a fabric layer is near the FDM resolution limit and will buckle.
