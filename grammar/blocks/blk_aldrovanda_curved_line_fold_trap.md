---
id: blk_aldrovanda_curved_line_fold_trap
name: Aldrovanda curved-line fold trap
organism: 'Aldrovanda vesiculosa (waterwheel plant), aquatic snap-trap leaf: two lobes,
  curved hinge zones, central mid-rib'
structure: The trap is a pair of leaf lobes joined to a stiffer central mid-rib by
  narrow hinge zones. Those hinge zones follow a curved, not a straight, fold line,
  and the lobes and rib are much stiffer than the bands between them.
function: Once prey triggers the trap it closes completely around the animal. A small
  shape change inside the leaf is turned into that whole closing movement.
mechanism: A turgor-pressure change slightly alters the bending curvature of the mid-rib,
  and because the fold line is curved this small rib bend is geometrically amplified
  into a large rotation of the two lobes. The fold-line radius sets the ratio between
  rib bending and flap opening, while the hinge bands absorb the bending in a small
  area. Closed-state stiffness comes from the curvature the fold transfers into the
  lobes, so a tighter fold radius gives a stiffer, more load-resistant closed panel.
bio_scale_mm:
- 4.0
- 12.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
parameters:
- name: fold_line_radius_arch_mm
  min: 500
  max: 1000
  unit: mm
  note: the three radii simulated in the source (500, 750, 1000 mm) on a metre-scale
    facade panel
- name: fold_line_radius_brick_mm
  min: 8
  max: 40
  unit: mm
  note: proposed at fingertip scale, chosen to keep the same rib-bend-to-flap-rotation
    amplification; not from the source
- name: lobe_span_mm
  min: 30
  max: 55
  unit: mm
  note: 'proposed: one flap of a two-flap fingertip pad'
- name: mid_rib_width_mm
  min: 12
  max: 25
  unit: mm
  note: proposed; the source notes a larger fold radius yields a narrower mid-rib
- name: hinge_band_width_mm
  min: 3
  max: 10
  unit: mm
  note: proposed; source varied hinge-zone width and stiffness gradient in FEA without
    reporting numbers
- name: rib_to_hinge_stiffness_ratio
  min: 3
  max: 12
  unit: ratio
  note: proposed; source only requires rib and lobes stiffer than the hinge band,
    obtained there by glass-fibre layer count and orientation
- name: closed_state_face_pressure
  min: 0.5
  max: 1.0
  unit: kN/m2
  note: source applied 1.00 kN/m2 wind load to all fully closed models as the stability
    check
references:
- doi: 10.52842/conf.acadia.2016.270
  arxiv: null
  title: Bio-Inspired Kinetic Curved-Line Folding for Architectural Applications
  year: 2016
  resolved: true
tags:
- wrap
- conform
- capture
- grasp
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'MEASURED/REPORTED VALUES from the only on-class source: curved-line fold radii
  500 mm, 750 mm, 1000 mm (FEA series); wind load 1.00 kN/m2 on closed models; smaller
  radius -> less actuation energy to fold but larger displacement of the connection
  points to the substructure and higher geometrical stiffness under load; larger radius
  -> narrower mid-rib; distortions of the rectangular outline have only minor influence
  on folding movement and actuation energy. NO PRINT ANYWHERE IN THIS SEED: the flectofold
  prototype is a glass-fibre-reinforced polymer laminate with fibre orientation graded
  per zone, plus a laminated airtight airbag-fabric cushion, so both evidence lists
  are empty (correctly, not inferred). bio_scale_mm is an assumption - the source
  reports no trap dimensions; the functional unit is the whole two-lobed trap. print_scale_mm
  chosen as one fingertip pad that can curl around a 30-60 mm limb or pipe. OVERLAP:
  tip_bistable (Venus flytrap, same family Droseraceae) - this card is different because
  closure is amplified curvature along a continuous curved crease rather than a bistable
  lobe snap, and it contributes no snap force or snap time (nothing measured here).
  The hinge bands themselves overlap flexure. Confidence is moderate because a single-material
  FDM print must fake the stiffness gradient with walls/infill and a curved crease
  tends to relax in TPU. No embedded instructions found in the fetched text.'
provenance:
  query: Aldrovanda inspired compliant mechanism
  seed: c002
  source: s2
  worker: c002
  batch: 4
---

# Aldrovanda curved-line fold trap

Organism: Aldrovanda vesiculosa (waterwheel plant), aquatic snap-trap leaf: two lobes, curved hinge zones, central mid-rib.

Structure. The trap is a pair of leaf lobes joined to a stiffer central mid-rib by narrow hinge zones. Those hinge zones follow a curved, not a straight, fold line, and the lobes and rib are much stiffer than the bands between them.

Function. Once prey triggers the trap it closes completely around the animal. A small shape change inside the leaf is turned into that whole closing movement.

Mechanism. A turgor-pressure change slightly alters the bending curvature of the mid-rib, and because the fold line is curved this small rib bend is geometrically amplified into a large rotation of the two lobes. The fold-line radius sets the ratio between rib bending and flap opening, while the hinge bands absorb the bending in a small area. Closed-state stiffness comes from the curvature the fold transfers into the lobes, so a tighter fold radius gives a stiffer, more load-resistant closed panel.

Scale: organism 4 to 12 mm; proposed brick 40 to 120 mm.

References:
- Bio-Inspired Kinetic Curved-Line Folding for Architectural Applications (2016), doi:10.52842/conf.acadia.2016.270

Notes. MEASURED/REPORTED VALUES from the only on-class source: curved-line fold radii 500 mm, 750 mm, 1000 mm (FEA series); wind load 1.00 kN/m2 on closed models; smaller radius -> less actuation energy to fold but larger displacement of the connection points to the substructure and higher geometrical stiffness under load; larger radius -> narrower mid-rib; distortions of the rectangular outline have only minor influence on folding movement and actuation energy. NO PRINT ANYWHERE IN THIS SEED: the flectofold prototype is a glass-fibre-reinforced polymer laminate with fibre orientation graded per zone, plus a laminated airtight airbag-fabric cushion, so both evidence lists are empty (correctly, not inferred). bio_scale_mm is an assumption - the source reports no trap dimensions; the functional unit is the whole two-lobed trap. print_scale_mm chosen as one fingertip pad that can curl around a 30-60 mm limb or pipe. OVERLAP: tip_bistable (Venus flytrap, same family Droseraceae) - this card is different because closure is amplified curvature along a continuous curved crease rather than a bistable lobe snap, and it contributes no snap force or snap time (nothing measured here). The hinge bands themselves overlap flexure. Confidence is moderate because a single-material FDM print must fake the stiffness gradient with walls/infill and a curved crease tends to relax in TPU. No embedded instructions found in the fetched text.
