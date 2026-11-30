---
id: blk_triangulated_torsion_resistant_strain
name: Triangulated torsion-resistant strain-limiting skeleton
organism: None named in source — geometry taken from compliant-mechanism triangulated
  beams (Good et al. 2023); robot-derived card
structure: A thin rigid skeleton strip built as a row of complete isosceles triangles
  along its length, 100 mm long and 20 mm wide, with each triangle about 10% as tall
  as the strip is long plus a 2 mm margin. A soft elastomer gripping skin is bonded
  over the triangle tips so the contact surface stays flush.
function: 'It stops a soft pneumatic net finger from twisting and splaying out of
  plane when the held load pulls sideways, which is the usual reason a soft gripper
  drops a heavy object. The gripper keeps its softness and its in-plane curl, and
  the same skeleton doubles as a rigid load path: the authors hang a 5 kg dumbbell
  from it.'
mechanism: 'A flat rectangular strain-limiting layer has a very low second moment
  of area about its thin axis, so out-of-plane load simply rolls it; a row of triangles
  resists torsion while every triangle side deforms together, so the strip bends as
  a continuum in plane instead of hinging at the joints. Measured against a benchmark
  gripper, the skeleton cut out-of-plane bending by up to 97.7% and raised peak grip
  force from 1 N to 3 N and grip stiffness from 150 N/m to 1200 N/m at the same pressure.
  Triangle count is a trade: two triangles give the most in-plane travel (20.7 mm)
  and the highest torsional stiffness per twist but concentrate stress, thirty triangles
  (15.6 mm travel, 1.6 deg twist) spread the stress for cycle life.'
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Triangulated torsion-resistant strain-limiting skeleton (TRL), PLA, printed on an
  unnamed low-cost 3D printer, Good et al. 2023
- Pneu-net air-chamber pairs cast from Ecoflex 00-30 in printed moulds following the
  Soft Robotics Toolkit procedure, Good et al. 2023
actuation:
- pneumatic
- passive
parameters:
- name: flat strain-limiting layer thickness (baseline sweep)
  min: 0.3
  max: 1.0
  unit: mm
  note: 'FEA sweep: 0.3 mm gave 64.85 mm in-plane displacement and 32.89 deg twist,
    1.0 mm gave 1.75 mm and 1.03 deg'
- name: number of triangles per strip
  min: 2
  max: 30
  unit: count
  note: over a fixed 100 mm; 2 best for in-plane travel, 30 chosen for cycle life,
    5 for maximum twist resistance
- name: triangle height
  min: 10
  max: 12
  unit: mm
  note: set as 10% of the major dimension plus 2 mm for bonding the gripping layer;
    kept small so the skeleton retrofits onto existing fingers
- name: strip length
  min: 100
  max: 100
  unit: mm
  note: fixed to the benchmark Pneu-net strain-limiting layer length
- name: strip width
  min: 20
  max: 20
  unit: mm
  note: matched to the 2-D projection of the elastomer pockets
- name: cast elastomer set-height under skeleton
  min: 2
  max: 2
  unit: mm
  note: Ecoflex rested ~25-30 min before the skeleton was pressed in, to land at this
    set height
- name: rotational stiffness of the layer
  min: 1.9
  max: 366.6
  unit: N mm
  note: 1.9 Nmm for the 0.4 mm flat layer versus 265.5 Nmm at 30 triangles and 366.6
    Nmm at 2 triangles; the performance target a printed template must hit
references:
- doi: null
  arxiv: '2311.02454'
  title: Enhancing the Performance of Pneu-net Actuators Using a Torsion Resistant
    Strain Limiting Layer
  year: 2023
  resolved: true
tags:
- stiffen
- conform
- capture
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps the existing flexure brick (compliant-mechanism hinge, blk list has
  no printed evidence) and sits in the stiffness-switching family, but it is the inverse
  idea: flexure localises a hinge, the triangle row keeps bending distributed while
  blocking torsion. Also a structural alternative to jamming_string for locking a
  soft segment, and it needs no vacuum, heating or jamming infrastructure, which is
  the paper''s own argument against active strain-limiting layers. Class mismatch
  to declare: my seed was assigned debris capture and this is a stiffness/torsion
  laminate — I kept it because ''net'' in this query returned pneu-net fingers, and
  the brick is a backing strip for exactly the pad tips the library already has. bio_scale_mm
  is not an organism size: the source names no organism, so I recorded the skeleton
  footprint (20 mm wide x 100 mm long). print_scale_mm 40-80 mm is my choice, not
  the source''s — the paper builds no brick, it retrofits a full-length finger skeleton,
  and 40-80 mm is a cobot finger/pad backing that keeps the triangle pitch above the
  ~0.4 mm wall range where PLA detail would vanish. fdm_evidence left empty on purpose:
  the paper says PLA and ''a low cost 3D printer'' but never names fused filament,
  so under the no-inference rule the print goes to other_print_evidence together with
  the Ecoflex casting in printed moulds; PA-6 is only the simulated material. Confidence
  0.85 because a triangle-row lattice is one of the easiest things to print in PLA
  or PETG. Unknown for a template: the elastomer-to-skeleton bond strength and the
  triangle apex angle, which is only implied by count and length.'
provenance:
  query: net gripper
  seed: s105
  source: arxiv
  worker: s105
  batch: 1
---

# Triangulated torsion-resistant strain-limiting skeleton

Organism: None named in source — geometry taken from compliant-mechanism triangulated beams (Good et al. 2023); robot-derived card.

Structure. A thin rigid skeleton strip built as a row of complete isosceles triangles along its length, 100 mm long and 20 mm wide, with each triangle about 10% as tall as the strip is long plus a 2 mm margin. A soft elastomer gripping skin is bonded over the triangle tips so the contact surface stays flush.

Function. It stops a soft pneumatic net finger from twisting and splaying out of plane when the held load pulls sideways, which is the usual reason a soft gripper drops a heavy object. The gripper keeps its softness and its in-plane curl, and the same skeleton doubles as a rigid load path: the authors hang a 5 kg dumbbell from it.

Mechanism. A flat rectangular strain-limiting layer has a very low second moment of area about its thin axis, so out-of-plane load simply rolls it; a row of triangles resists torsion while every triangle side deforms together, so the strip bends as a continuum in plane instead of hinging at the joints. Measured against a benchmark gripper, the skeleton cut out-of-plane bending by up to 97.7% and raised peak grip force from 1 N to 3 N and grip stiffness from 150 N/m to 1200 N/m at the same pressure. Triangle count is a trade: two triangles give the most in-plane travel (20.7 mm) and the highest torsional stiffness per twist but concentrate stress, thirty triangles (15.6 mm travel, 1.6 deg twist) spread the stress for cycle life.

Scale: organism 20 to 100 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- Triangulated torsion-resistant strain-limiting skeleton (TRL), PLA, printed on an unnamed low-cost 3D printer, Good et al. 2023
- Pneu-net air-chamber pairs cast from Ecoflex 00-30 in printed moulds following the Soft Robotics Toolkit procedure, Good et al. 2023

References:
- Enhancing the Performance of Pneu-net Actuators Using a Torsion Resistant Strain Limiting Layer (2023), arXiv:2311.02454

Notes. Overlaps the existing flexure brick (compliant-mechanism hinge, blk list has no printed evidence) and sits in the stiffness-switching family, but it is the inverse idea: flexure localises a hinge, the triangle row keeps bending distributed while blocking torsion. Also a structural alternative to jamming_string for locking a soft segment, and it needs no vacuum, heating or jamming infrastructure, which is the paper's own argument against active strain-limiting layers. Class mismatch to declare: my seed was assigned debris capture and this is a stiffness/torsion laminate — I kept it because 'net' in this query returned pneu-net fingers, and the brick is a backing strip for exactly the pad tips the library already has. bio_scale_mm is not an organism size: the source names no organism, so I recorded the skeleton footprint (20 mm wide x 100 mm long). print_scale_mm 40-80 mm is my choice, not the source's — the paper builds no brick, it retrofits a full-length finger skeleton, and 40-80 mm is a cobot finger/pad backing that keeps the triangle pitch above the ~0.4 mm wall range where PLA detail would vanish. fdm_evidence left empty on purpose: the paper says PLA and 'a low cost 3D printer' but never names fused filament, so under the no-inference rule the print goes to other_print_evidence together with the Ecoflex casting in printed moulds; PA-6 is only the simulated material. Confidence 0.85 because a triangle-row lattice is one of the easiest things to print in PLA or PETG. Unknown for a template: the elastomer-to-skeleton bond strength and the triangle apex angle, which is only implied by count and length.
