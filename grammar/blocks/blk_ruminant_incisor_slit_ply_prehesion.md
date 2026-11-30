---
id: blk_ruminant_incisor_slit_ply_prehesion
name: Ruminant incisor slit ply prehesion
organism: Bos taurus and Ovis aries (cattle, sheep) prehesion apparatus
structure: The lower incisors bite up against a hard upper dental pad, leaving a narrow
  slit, and the muscular tongue presses a bundle of grass blades into that slit and
  drags them in; the rostral tongue carries blunt papillae that add normal load and
  friction.
function: The animal seizes a few blades from a sward or a stack without any prehensile
  digit, then tears them at the incisor edge. It is the standard way a lip-and-tooth
  apparatus picks up a thin flexible sheet it cannot pinch.
mechanism: The tongue loads the sheet normally into the nip and pulls; the sheet is
  caught where it bends sharply over the tooth edge, and it does not feed through
  because the unsupported span between the grip point and the rest of the stack folds
  first. That makes buckling of the ply, not friction at the nip, the variable that
  sets how hard you must pull to lift one layer off a stack. Zhu 2026 measured this
  for plain-weave fabric in a soft-gripper grasp and found thickness to be the dominant
  predictor, giving Pcr = 0.238 + 2.634 t^3 - 0.228 E/rho from fabric properties,
  and noting that the standard bending tests (ASTM D1388, ISO 9073-7) misestimate
  it in a stacked-ply grasp.
bio_scale_mm:
- 60.0
- 160.0
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- host_jaw
- passive
parameters:
- name: ply_thickness_mm
  min: null
  max: null
  unit: mm
  note: the dominant variable in Zhu 2026's model (cubic term); the source gives no
    numeric range, so sweep 0.2-1.5 mm woven and knitted cloth and let the model set
    the pull force
- name: unsupported_span_mm
  min: 5
  max: 40
  unit: mm
  note: grip point to the stack edge; the shortest span is what makes first-ply separation
    possible, so the brick should reach the stack edge, not the middle
- name: nip_slit_width_mm
  min: 1
  max: 4
  unit: mm
  note: proposed gap between the hard edge and the compliant lip, from the incisor-to-dental-pad
    slit
- name: backing_lip_radius_mm
  min: 1
  max: 4
  unit: mm
  note: radius of the soft lip the ply bends over; small radius = high local bending
    = the ply is held by fold rather than by friction
- name: edge_radius_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed radius of the rigid tooth edge (PETG or PLA); a TPU 95A edge will
    roll rather than crease the ply
- name: normal_load_ratio
  min: 0.2
  max: 1
  unit: '-'
  note: tongue normal force to pull force; not reported by any source here, a coupon-test
    parameter
- name: first_ply_success_rate
  min: null
  max: null
  unit: '%'
  note: the target metric - Zhu 2026's stated aim is first-attempt success of layer-by-layer
    ply separation
references:
- doi: 10.1108/ijcst-08-2025-0136
  arxiv: null
  title: Calculation model of critical buckling force of plain weave fabric for textile
    grasping by soft gripper
  year: 2026
  resolved: true
tags:
- grasp
- capture
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Targets M1: lifting one cloth from a flat stack, the hardest media-handling
  case, and the answer is geometric - grip at the stack edge over a short unsupported
  span and crease the ply against a small-radius hard edge backed by a soft lip. OVERLAP
  WARNING: seeds s185 and s187 (fingernail-inspired thin-object pinch), s179 (single-layer
  textile grasping) and s072 (cattle tongue papillae, scraping class) will all land
  near this; the distinct contribution here is the buckling limit as the design variable
  plus the empirical Pcr model, which no other seed is likely to return. Only the
  abstract of the Zhu paper was visible (no full text), so the model''s units and
  the coefficient meaning are unverifiable from what I read - treat the equation as
  a pointer to be checked, not as a template constant. Ruminant prehesion anatomy
  is my general knowledge, uncited in these hits; curator must resolve a prehesion
  paper (the brief lists Francis''s suggested cattle-tongue work) before promotion.'
provenance:
  query: needle gripper textile
  seed: s191
  source: s2
  worker: s191
  batch: 1
---

# Ruminant incisor slit ply prehesion

Organism: Bos taurus and Ovis aries (cattle, sheep) prehesion apparatus.

Structure. The lower incisors bite up against a hard upper dental pad, leaving a narrow slit, and the muscular tongue presses a bundle of grass blades into that slit and drags them in; the rostral tongue carries blunt papillae that add normal load and friction.

Function. The animal seizes a few blades from a sward or a stack without any prehensile digit, then tears them at the incisor edge. It is the standard way a lip-and-tooth apparatus picks up a thin flexible sheet it cannot pinch.

Mechanism. The tongue loads the sheet normally into the nip and pulls; the sheet is caught where it bends sharply over the tooth edge, and it does not feed through because the unsupported span between the grip point and the rest of the stack folds first. That makes buckling of the ply, not friction at the nip, the variable that sets how hard you must pull to lift one layer off a stack. Zhu 2026 measured this for plain-weave fabric in a soft-gripper grasp and found thickness to be the dominant predictor, giving Pcr = 0.238 + 2.634 t^3 - 0.228 E/rho from fabric properties, and noting that the standard bending tests (ASTM D1388, ISO 9073-7) misestimate it in a stacked-ply grasp.

Scale: organism 60 to 160 mm; proposed brick 35 to 80 mm.

References:
- Calculation model of critical buckling force of plain weave fabric for textile grasping by soft gripper (2026), doi:10.1108/ijcst-08-2025-0136

Notes. Targets M1: lifting one cloth from a flat stack, the hardest media-handling case, and the answer is geometric - grip at the stack edge over a short unsupported span and crease the ply against a small-radius hard edge backed by a soft lip. OVERLAP WARNING: seeds s185 and s187 (fingernail-inspired thin-object pinch), s179 (single-layer textile grasping) and s072 (cattle tongue papillae, scraping class) will all land near this; the distinct contribution here is the buckling limit as the design variable plus the empirical Pcr model, which no other seed is likely to return. Only the abstract of the Zhu paper was visible (no full text), so the model's units and the coefficient meaning are unverifiable from what I read - treat the equation as a pointer to be checked, not as a template constant. Ruminant prehesion anatomy is my general knowledge, uncited in these hits; curator must resolve a prehesion paper (the brief lists Francis's suggested cattle-tongue work) before promotion.
