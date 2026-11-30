---
id: blk_fabric_ply_buckling_limited_layer_catch
name: Fabric ply buckling-limited layer catch
organism: None (plain-weave textile ply; the source is a textile-engineering study)
structure: A narrow stiff edge or lip pressed onto the top ply of a stack of thin
  plain-weave plies, each around 0.4-0.5 mm thick, so that the loaded ply fails in
  bending and rises as a wrinkle the tip can capture.
function: Lets a manipulator lift exactly one layer out of a stack on the first attempt,
  which is the prerequisite for handling stacked cloths, wipes or cleaning media.
mechanism: 'A thin ply under a point normal load gives way by buckling long before
  it stretches, and the critical buckling load is dominated by thickness: the empirical
  fit is Pcr = 0.238 + 2.634 t^3 - 0.228 E/rho, with thickness a better predictor
  than yarn density. Euler-style values taken from the standard bend tests (ASTM D1388,
  ISO 9073-7) over-predict for stacked plies, so a tip sized on the standard will
  undershoot the press force it actually needs. Once the ply buckles, the raised wrinkle
  becomes a geometric catch for a lip, cusp or hook, and separation follows if the
  pull-out load stays under the interlayer grip of the neighbouring plies.'
bio_scale_mm:
- 0.41
- 0.5
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: ply thickness t
  min: 0.41
  max: 0.5
  unit: mm
  note: Measured plies in the seed's full text (Yilmaz 2022); Pcr scales with t^3,
    so thicker plies need disproportionately more press force.
- name: critical buckling force Pcr
  min: 0.238
  max: null
  unit: N
  note: Intercept of the empirical model Pcr = 0.238 + 2.634 t^3 - 0.228 E/rho; add
    2.634 t^3 and subtract 0.228 E/rho for a given fabric.
- name: yarn density
  min: 24
  max: 52
  unit: yarns/cm
  note: Ends and picks of the tested wovens; a weaker predictor of buckling than thickness.
- name: catching edge radius
  min: null
  max: null
  unit: mm
  note: No source value; must stay smaller than the height of the buckled wrinkle
    it is meant to catch.
references:
- doi: 10.1108/ijcst-08-2025-0136
  arxiv: null
  title: Calculation model of critical buckling force of plain weave fabric for textile
    grasping by soft gripper
  year: 2026
  resolved: true
- doi: 10.3390/biomimetics7040249
  arxiv: null
  title: Effect of Segment Types on Characterization of Soft Sensing Textile Actuators
    for Soft Wearable Robots
  year: 2022
  resolved: true
tags:
- grasp
- capture
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: shares the fingertip slot with tip_nail_scoop (blk_nail_backed_slanted_peeling_lip,
  blk_primate_fingernail_scooping_edge) and blk_thumb_index_snap_pinch_fabric_cusp_grasp
  - the contribution here is a load law rather than a new shape: it tells you the
  press force a lip or hook must reach to raise one ply, and warns that standard bend-test
  buckling values over-predict for stacks. Only the 2026 paper''s abstract was available
  (no open-access text in the hits), so the geometry of the catching edge is not sourced
  and is left null. bio_scale_mm is the ply thickness, not an organism dimension.
  No source printed anything; a PETG lip on a TPU pad is my proposal.'
provenance:
  query: microspine gripper fabric textile grasping
  seed: o008
  source: s2
  worker: o008
  batch: 2
---

# Fabric ply buckling-limited layer catch

Organism: None (plain-weave textile ply; the source is a textile-engineering study).

Structure. A narrow stiff edge or lip pressed onto the top ply of a stack of thin plain-weave plies, each around 0.4-0.5 mm thick, so that the loaded ply fails in bending and rises as a wrinkle the tip can capture.

Function. Lets a manipulator lift exactly one layer out of a stack on the first attempt, which is the prerequisite for handling stacked cloths, wipes or cleaning media.

Mechanism. A thin ply under a point normal load gives way by buckling long before it stretches, and the critical buckling load is dominated by thickness: the empirical fit is Pcr = 0.238 + 2.634 t^3 - 0.228 E/rho, with thickness a better predictor than yarn density. Euler-style values taken from the standard bend tests (ASTM D1388, ISO 9073-7) over-predict for stacked plies, so a tip sized on the standard will undershoot the press force it actually needs. Once the ply buckles, the raised wrinkle becomes a geometric catch for a lip, cusp or hook, and separation follows if the pull-out load stays under the interlayer grip of the neighbouring plies.

Scale: organism 0.41 to 0.5 mm; proposed brick 25 to 70 mm.

References:
- Calculation model of critical buckling force of plain weave fabric for textile grasping by soft gripper (2026), doi:10.1108/ijcst-08-2025-0136
- Effect of Segment Types on Characterization of Soft Sensing Textile Actuators for Soft Wearable Robots (2022), doi:10.3390/biomimetics7040249

Notes. Overlap: shares the fingertip slot with tip_nail_scoop (blk_nail_backed_slanted_peeling_lip, blk_primate_fingernail_scooping_edge) and blk_thumb_index_snap_pinch_fabric_cusp_grasp - the contribution here is a load law rather than a new shape: it tells you the press force a lip or hook must reach to raise one ply, and warns that standard bend-test buckling values over-predict for stacks. Only the 2026 paper's abstract was available (no open-access text in the hits), so the geometry of the catching edge is not sourced and is left null. bio_scale_mm is the ply thickness, not an organism dimension. No source printed anything; a PETG lip on a TPU pad is my proposal.
