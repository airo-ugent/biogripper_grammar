---
id: blk_knit_loop_pitched_compliant_hook_array
name: Knit-loop-pitched compliant hook array
organism: 'None in these hits (fibrous substrate side only: weft-knit and plain-weave
  faces; biological hook analogues are already held as separate bricks)'
structure: A fingertip pad carrying an array of short backward-raked compliant hooks
  whose pitch and tip size are set to the fabric it must catch. A weft-knit face presents
  open loops at 26-50 courses and wales per cm across a 0.48-0.50 mm sheet; a plain
  weave presents crimped yarn floats at 24-52 ends and picks per cm across 0.41-0.45
  mm.
function: 'Gives a gripper one-way engagement on cloth, pile or foam: pressed down
  the hooks slide over the face, pulled back they catch yarn loops so a limp ply lifts
  without a crease to pinch. Release is passive - lifting straight off lets the fabric
  go.'
mechanism: A hook works only if its tip radius and spacing are comparable to or finer
  than the yarn spacing of the target fabric, otherwise the array rides over the face
  instead of entering it. When several loops are engaged the load shares across them
  and the compliant sheet bends with the hooks, so the yarn rather than the whole
  cloth resists the pull. Because the engaged loop, not the hook, limits hold force,
  one hook geometry behaves quite differently on knit, woven and pile surfaces, and
  the weave class has to be sensed or chosen before the tip is selected.
bio_scale_mm:
- 0.41
- 0.5
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: knit loop pitch (course/wale spacing)
  min: 0.2
  max: 0.38
  unit: mm
  note: Inverted from 26-50 courses and wales per cm (Yilmaz 2022). Coarser than a
    0.4 mm FDM feature, so a printed hook spans several loops.
- name: woven yarn pitch (end/pick spacing)
  min: 0.19
  max: 0.42
  unit: mm
  note: From 24-52 yarns per cm (Yilmaz 2022); finer than printable hooks, so tight
    plain weave is caught by float/crimp snagging rather than loop entry.
- name: engaged sheet thickness
  min: 0.41
  max: 0.5
  unit: mm
  note: Yilmaz 2022 knit and woven sample thicknesses.
- name: hook height above pad
  min: 0.5
  max: 2.0
  unit: mm
  note: No source value; proposed at one or more sheet thicknesses so a loop is captured,
    and kept above a 0.4 mm nozzle floor.
- name: hook pad footprint
  min: 25
  max: 60
  unit: mm
  note: Proposed brick size, not a source value.
- name: substrate areal density
  min: 165
  max: 235
  unit: g/m2
  note: GSM of the tested fabrics (Yilmaz 2022); proxy for loop density and load the
    engaged loops can carry.
references:
- doi: 10.3390/biomimetics7040249
  arxiv: null
  title: Effect of Segment Types on Characterization of Soft Sensing Textile Actuators
    for Soft Wearable Robots
  year: 2022
  resolved: true
- doi: 10.1108/ijcst-08-2025-0136
  arxiv: null
  title: Calculation model of critical buckling force of plain weave fabric for textile
    grasping by soft gripper
  year: 2026
  resolved: true
- doi: 10.1109/jsen.2026.3656234
  arxiv: null
  title: Vision-Tactile Sensor Fusion System for Fabric Sorting and Robotic Grasping
    in Textile Recycling
  year: 2026
  resolved: true
tags:
- grasp
- capture
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: this is the substrate-side companion of pad_microspine (blk_hinged_microspine_array_in_soft_pad,
  blk_hinged_microspine_carrier_array) and of blk_burdock_burr_hook_on_a_fibre_loop;
  it adds no new biology but does add measured loop/wale/crimp pitch, sheet thickness
  and GSM, which are the numbers needed to choose hook pitch per fabric class. The
  query returned no microspine paper at all, so this card was built from the fabric
  half of the mechanism. Confidence is capped because true knit-loop-pitch hooks (~0.2-0.4
  mm) are at or below FDM feature resolution in TPU; a coarser hook that spans several
  loops is printable and still engages pile and foam. bio_scale_mm here is the substrate
  sheet thickness, not an organism measurement, and print_scale_mm is my proposal.
  No print evidence in any source. The tactile weave-classification dataset (191 weaving-pattern
  categories, Li 2026) is cited as the selection rule for swapping hook pads.'
provenance:
  query: microspine gripper fabric textile grasping
  seed: o008
  source: s2
  worker: o008
  batch: 2
---

# Knit-loop-pitched compliant hook array

Organism: None in these hits (fibrous substrate side only: weft-knit and plain-weave faces; biological hook analogues are already held as separate bricks).

Structure. A fingertip pad carrying an array of short backward-raked compliant hooks whose pitch and tip size are set to the fabric it must catch. A weft-knit face presents open loops at 26-50 courses and wales per cm across a 0.48-0.50 mm sheet; a plain weave presents crimped yarn floats at 24-52 ends and picks per cm across 0.41-0.45 mm.

Function. Gives a gripper one-way engagement on cloth, pile or foam: pressed down the hooks slide over the face, pulled back they catch yarn loops so a limp ply lifts without a crease to pinch. Release is passive - lifting straight off lets the fabric go.

Mechanism. A hook works only if its tip radius and spacing are comparable to or finer than the yarn spacing of the target fabric, otherwise the array rides over the face instead of entering it. When several loops are engaged the load shares across them and the compliant sheet bends with the hooks, so the yarn rather than the whole cloth resists the pull. Because the engaged loop, not the hook, limits hold force, one hook geometry behaves quite differently on knit, woven and pile surfaces, and the weave class has to be sensed or chosen before the tip is selected.

Scale: organism 0.41 to 0.5 mm; proposed brick 25 to 60 mm.

References:
- Effect of Segment Types on Characterization of Soft Sensing Textile Actuators for Soft Wearable Robots (2022), doi:10.3390/biomimetics7040249
- Calculation model of critical buckling force of plain weave fabric for textile grasping by soft gripper (2026), doi:10.1108/ijcst-08-2025-0136
- Vision-Tactile Sensor Fusion System for Fabric Sorting and Robotic Grasping in Textile Recycling (2026), doi:10.1109/jsen.2026.3656234

Notes. Overlap: this is the substrate-side companion of pad_microspine (blk_hinged_microspine_array_in_soft_pad, blk_hinged_microspine_carrier_array) and of blk_burdock_burr_hook_on_a_fibre_loop; it adds no new biology but does add measured loop/wale/crimp pitch, sheet thickness and GSM, which are the numbers needed to choose hook pitch per fabric class. The query returned no microspine paper at all, so this card was built from the fabric half of the mechanism. Confidence is capped because true knit-loop-pitch hooks (~0.2-0.4 mm) are at or below FDM feature resolution in TPU; a coarser hook that spans several loops is printable and still engages pile and foam. bio_scale_mm here is the substrate sheet thickness, not an organism measurement, and print_scale_mm is my proposal. No print evidence in any source. The tactile weave-classification dataset (191 weaving-pattern categories, Li 2026) is cited as the selection rule for swapping hook pads.
