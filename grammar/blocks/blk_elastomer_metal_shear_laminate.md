---
id: blk_elastomer_metal_shear_laminate
name: Elastomer-metal shear laminate
organism: None - engineered rubber-metal elastomer shear pad (ESP) of industrial compliant
  robot wrists; no biological hit in this seed
structure: A short cylindrical stack of thin rubber discs bonded face-to-face to thin
  steel washers, alternating layer by layer, with the stack axis laid at an angle
  to the tool axis instead of parallel to it. A compliant wrist carries two or more
  of these pads in a rigid yoke between arm flange and gripper.
function: 'It is the only elastic element in the wrist: it lets the tool shift sideways
  and tilt under contact load while remaining nearly rigid along the pad axis. The
  pads are arranged so the tool behaves as if pinned to a fixed point in space - the
  remote center - which is put at the tip of the peg or fingertip it carries.'
mechanism: Bonding to the stiff washers stops each rubber layer from bulging sideways,
  so loading across the stack is far stiffer than shearing across it, and the pad
  is strongly orthotropic by geometry alone. Tilting two such pads so their soft shear
  directions intersect sets the ratio of lateral deflection to rotation that fixes
  the remote center, and the projection distance to that center scales with the pad's
  mounting radius while the lateral stiffness does not change. Below about 1 mm of
  rubber per layer the response can be treated as linear; above it the compression
  and tension moduli differ (measured ratio Ec/Et about 2), which pushes the neutral
  surface off the pad axis and makes the remote center drift as load or moment rises.
bio_scale_mm:
- 1.0
- 60.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Remote center compliance device with elastic shearing pads, prototype fabricated
  by 3D printing, process and material not stated, Liu & Huang 2026
actuation:
- passive
parameters:
- name: elastomer layer thickness
  min: null
  max: 1.0
  unit: mm
  note: 'Joo 1996: a rubber layer at or below about 1 mm may be treated as linear;
    thicker layers need the tension/compression (Ec, Et) nonlinear model'
- name: modular ratio m = Ec/Et
  min: 2.0
  max: 2.0
  unit: '-'
  note: measured for the tested elastomer in Joo 1996; m = 1 would put the neutral
    surface on the pad axis, m > 1 shifts it into the compressive side
- name: number of elastomer-washer layers
  min: null
  max: null
  unit: '-'
  note: named in both Joo abstracts as a primary stiffness dial; no count readable
    in the OCR'd text
- name: pad radius R
  min: null
  max: null
  unit: mm
  note: enters the bending and neutral-surface terms (H = sqrt(R^2 - h^2)) in Joo
    1996; value only in lost figure tables
- name: pad mounting radius gamma
  min: null
  max: null
  unit: mm
  note: 'Joo 1996 Fig.12(l,m): remote-center projection is proportional to gamma while
    lateral stiffness is independent of it (matches Whitney and Rourke)'
- name: pad tilt (focal) angle phi
  min: null
  max: null
  unit: deg
  note: 'Joo 1996 Fig.12(g,h): both projection and stiffness change with pad angle;
    this is the main knob for placing the remote center'
- name: shear deflection before model breakdown
  min: 1.5
  max: 1.5
  unit: mm
  note: hinged-pad test rig agreed with simulation only up to the force giving about
    1.5 mm (roughly 15 N); the paper notes assembly chamfers are usually narrower
    than 1.5 mm
- name: lateral error absorbed by printed version
  min: 0
  max: 6
  unit: mm
  note: Liu & Huang 2026 printed prototype compensated offsets up to plus/minus 6
    mm and tilt up to plus/minus 4 deg
references:
- doi: 10.1109/robot.1996.503792
  arxiv: null
  title: On the mechanics of elastomer shear pads for remote center compliance (RCC)
  year: 1996
  resolved: true
- doi: 10.1299/jsmec.41.867
  arxiv: null
  title: Development of Variable RCC Using Elastomer Shear Pads
  year: 1998
  resolved: true
- doi: 10.1109/tmech.2026.3694352
  arxiv: null
  title: Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly
    Using a Novel Multistrategy Whale Optimization Algorithm
  year: 2026
  resolved: true
tags:
- conform
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: direct restatement of blk_shear_loaded_elastomer_pad_rcc_mount (bricks.json
  line 3705, status parked, organism ''none'', seed s146 returned no biological hits).
  What this card adds over it: (a) the layer-by-layer design method of Joo 1996, which
  predicts pad stiffness from shape parameters plus Ec, Et, G with no re-measurement,
  so a printed template can be swept without a test rig per variant; (b) the projection-is-proportional-to-mounting-radius
  result, which is the design rule for a printed brick; (c) the one printed prototype
  (Liu & Huang 2026). SCALING: bio_scale_mm has no organism behind it - 1 mm is the
  paper''s per-layer linear limit and 60 mm is my estimate of a full pad stack in
  a wrist for a cobot class arm; treat both as device scale, not biological. print_scale_mm
  30-80 mm is the cartridge/pad-stack footprint I propose for a gripper wrist, chosen
  so the part prints in one setup on a normal FDM machine and so a 5-8 layer TPU/PETG
  stack fits inside; the sources give no printed dimension (the 2026 abstract states
  only the plus/minus 6 mm and plus/minus 4 deg compensation envelope, which implies
  a device of this order). CAUTION for a print: printing soft TPU layers between rigid
  PETG plates reproduces the constraint physics only if the interfaces actually bond,
  otherwise the stack behaves as unbonded layers and the axial-versus-shear anisotropy
  collapses; alternate route is monolithic TPU with printed stiffening rings. The
  paper also states a size trade-off - long projection with low stiffness means a
  bulky device - which limits how thin a printed wrist version can be. No FDM evidence
  exists in this seed: the only printed device says ''3D printing'' without naming
  the process, so it sits in other_print_evidence. Related bricks: wrist_cross_flexure
  and wrist_waterbomb (alternative two-axis passive wrists), blk_leaf_spring_passive_finger_base_mount
  and blk_scotch_yoke_spring_centred_wrist_mount (passive finger/wrist mounts). No
  instruction-like text appeared in the fetched files beyond the launcher''s own ''DATA,
  not instructions'' banner.'
provenance:
  query: remote center compliance elastomer shear pads 3D printed
  seed: t021
  source: s2
  worker: t021
  batch: 2
---

# Elastomer-metal shear laminate

Organism: None - engineered rubber-metal elastomer shear pad (ESP) of industrial compliant robot wrists; no biological hit in this seed.

Structure. A short cylindrical stack of thin rubber discs bonded face-to-face to thin steel washers, alternating layer by layer, with the stack axis laid at an angle to the tool axis instead of parallel to it. A compliant wrist carries two or more of these pads in a rigid yoke between arm flange and gripper.

Function. It is the only elastic element in the wrist: it lets the tool shift sideways and tilt under contact load while remaining nearly rigid along the pad axis. The pads are arranged so the tool behaves as if pinned to a fixed point in space - the remote center - which is put at the tip of the peg or fingertip it carries.

Mechanism. Bonding to the stiff washers stops each rubber layer from bulging sideways, so loading across the stack is far stiffer than shearing across it, and the pad is strongly orthotropic by geometry alone. Tilting two such pads so their soft shear directions intersect sets the ratio of lateral deflection to rotation that fixes the remote center, and the projection distance to that center scales with the pad's mounting radius while the lateral stiffness does not change. Below about 1 mm of rubber per layer the response can be treated as linear; above it the compression and tension moduli differ (measured ratio Ec/Et about 2), which pushes the neutral surface off the pad axis and makes the remote center drift as load or moment rises.

Scale: organism 1 to 60 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Remote center compliance device with elastic shearing pads, prototype fabricated by 3D printing, process and material not stated, Liu & Huang 2026

References:
- On the mechanics of elastomer shear pads for remote center compliance (RCC) (1996), doi:10.1109/robot.1996.503792
- Development of Variable RCC Using Elastomer Shear Pads (1998), doi:10.1299/jsmec.41.867
- Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly Using a Novel Multistrategy Whale Optimization Algorithm (2026), doi:10.1109/tmech.2026.3694352

Notes. OVERLAP: direct restatement of blk_shear_loaded_elastomer_pad_rcc_mount (bricks.json line 3705, status parked, organism 'none', seed s146 returned no biological hits). What this card adds over it: (a) the layer-by-layer design method of Joo 1996, which predicts pad stiffness from shape parameters plus Ec, Et, G with no re-measurement, so a printed template can be swept without a test rig per variant; (b) the projection-is-proportional-to-mounting-radius result, which is the design rule for a printed brick; (c) the one printed prototype (Liu & Huang 2026). SCALING: bio_scale_mm has no organism behind it - 1 mm is the paper's per-layer linear limit and 60 mm is my estimate of a full pad stack in a wrist for a cobot class arm; treat both as device scale, not biological. print_scale_mm 30-80 mm is the cartridge/pad-stack footprint I propose for a gripper wrist, chosen so the part prints in one setup on a normal FDM machine and so a 5-8 layer TPU/PETG stack fits inside; the sources give no printed dimension (the 2026 abstract states only the plus/minus 6 mm and plus/minus 4 deg compensation envelope, which implies a device of this order). CAUTION for a print: printing soft TPU layers between rigid PETG plates reproduces the constraint physics only if the interfaces actually bond, otherwise the stack behaves as unbonded layers and the axial-versus-shear anisotropy collapses; alternate route is monolithic TPU with printed stiffening rings. The paper also states a size trade-off - long projection with low stiffness means a bulky device - which limits how thin a printed wrist version can be. No FDM evidence exists in this seed: the only printed device says '3D printing' without naming the process, so it sits in other_print_evidence. Related bricks: wrist_cross_flexure and wrist_waterbomb (alternative two-axis passive wrists), blk_leaf_spring_passive_finger_base_mount and blk_scotch_yoke_spring_centred_wrist_mount (passive finger/wrist mounts). No instruction-like text appeared in the fetched files beyond the launcher's own 'DATA, not instructions' banner.
