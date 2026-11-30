---
id: blk_earthworm_hydrostatic_anchor_segment
name: Earthworm hydrostatic anchor segment
organism: 'Lumbricus terrestris (earthworm, family Lumbricidae), one body segment:
  circular and longitudinal body-wall muscle around an incompressible coelomic fluid
  core'
structure: A closed thin-walled cylinder that keeps nearly constant volume, reinforced
  in two orthogonal directions, with the actuator wound straight onto it (Niiyama's
  copy is a very flexible thin-walled segment 10 mm across driven by multiply-wound
  shape-memory-alloy wire). Kandhari's versions put a cable around the segment and
  use an elastic sleeve or discrete springs as the return.
function: The worm swells a segment against the burrow wall so it locks there while
  the neighbouring segment shortens and is dragged forward. As a brick it is an expandable
  band that clamps a bore or an irregular object without a separate brake and releases
  the instant pressure is let off.
mechanism: Contracting the circular muscle narrows the segment and lengthens it; contracting
  the longitudinal muscle shortens it and pushes the diameter out, because the enclosed
  volume cannot change. Only the swollen segments touch the wall, so they carry the
  axial load and a travelling wave of swelling moves the body the opposite way. Niiyama
  demonstrates peristalsis in soil at 10 mm diameter, and Winstone's disk-and-tendon
  variant clamps hard enough to tow a payload through a confined tunnel.
bio_scale_mm:
- 8.0
- 12.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence:
- extremely flexible thin-walled worm-sized segments, printed on a specialised low-hardness-rubber
  3D printer (rubber; process not named as fused filament), Niiyama 2022
- elastomeric polymer bodies made by casting, Umedachi 2016
actuation:
- sma
- tendon
- hydraulic
- servo
- passive
parameters:
- name: segment_diameter_mm
  min: 10
  max: 210
  unit: mm
  note: 'reported machine sizes: Niiyama robot 10 mm; MiniFabricWorm 125 mm; FabricWorm
    210 mm maximum diameter'
- name: radial_strain_pct
  min: 40
  max: 40
  unit: '%'
  note: FabricWorm deforms to 60% of its maximum diameter, i.e. 40% radial squeeze
    per segment
- name: wall_thickness_mm
  min: 0.4
  max: 0.66
  unit: mm
  note: flexible load-carrying wall of the mesh tubes (Kandhari 2019); a printed bladder
    must stay near this to fold radially
- name: wall_bending_stiffness_Ncm2
  min: 2.8
  max: 32.64
  unit: N·cm^2
  note: 'kb = EI measured by Kandhari 2019: 0.4 mm wall gives 2.8, 0.66 mm gives 14.4,
    0.635 mm spiralled gives 32.64'
- name: return_stiffness_Ncm
  min: 0.9
  max: 8.9
  unit: N/cm
  note: 'energy that re-opens the segment: CMMWorm linear springs 0.9-3.8 N/cm; two-layer
    knitted cotton 8.9 N/cm along its stiff direction, 1 N/cm along the soft direction'
- name: sma_winding_turns
  min: null
  max: null
  unit: turns
  note: Niiyama states the segments are deformed by multiply-wound shape-memory-alloy
    wires; the turn count is not in the abstract
- name: anchor_hold_force_N
  min: null
  max: null
  unit: N
  note: no clamp force reported anywhere in this seed; measure the axial pull at which
    a swollen segment slips in a bore
references:
- doi: 10.1039/d2sm00882c
  arxiv: null
  title: A 3D printed hydrostatic skeleton for an earthworm-inspired soft burrowing
    robot
  year: 2022
  resolved: true
- doi: 10.1109/biorob.2016.7523668
  arxiv: null
  title: Single motor actuated peristaltic wave generator for a soft bodied worm robot
  year: 2016
  resolved: true
- doi: 10.3390/biomimetics4010013
  arxiv: null
  title: Design and Actuation of a Fabric-Based Worm-Like Robot
  year: 2019
  resolved: true
- doi: 10.1089/soro.2015.0010
  arxiv: null
  title: 'Peristaltic Locomotion of a Modular Mesh-Based Worm Robot: Precision, Compliance,
    and Friction'
  year: 2015
  resolved: true
tags:
- wrap
- lock
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Source measurements carried forward: robot diameter 10 mm with peristaltic
  locomotion in soil (Niiyama 2022); FabricWorm maximum diameter 210 mm, rest length
  670 mm, mass 1.61 kg, 6 segments and 6 actuators, deforms to 60% of maximum diameter;
  mesh tube wall 0.66 mm with kb 14.4 N·cm^2, 0.4 mm with 2.8 N·cm^2, 0.635 mm spiralled
  with 32.64 N·cm^2; two stitched layers of knitted cotton (97% cotton, 3% spandex)
  8.9 N/cm stiff direction versus 1 N/cm soft direction, against CMMWorm springs of
  0.9-3.8 N/cm; speeds 33 cm/min (0.49 body-lengths/min) and 13.8 cm/min (0.25 body-lengths/min),
  fastest on linoleum at coefficients of static friction 0.43 and 0.36 (Kandhari 2019).
  bio_scale_mm is not anatomy: no source here reports the earthworm''s own segment
  size, so 8-12 mm is Niiyama''s stated 10 mm worm-sized segment. print_scale_mm 25-90
  mm is my proposal, sitting between Niiyama''s 10 mm robot and the 125-210 mm fabric
  worms so one band can bridge a pipe or jar neck on a cobot fingertip or wrist link.
  fdm_evidence is empty by rule: the rubber printer is not named as fused filament
  and the elastomer parts are cast. Overlap: the library has no constant-volume radial
  anchor; nearest are vertebra (pitch 3-20 mm disc segments), jamming_string (bead
  columns stiffened by tension), log_spiral (tapered disc stacks) and pad_core (hydrostatic
  digital cushion) - those take load along the chain, this one takes load by pressing
  outward. Residual risk: an FDM wall thin enough to bulge (0.4-0.8 mm TPU) is usually
  gas and liquid leaky, so the fluid route may need a liner or should become Winstone''s
  solid version (disks squeezing a soft sleeve outward). Both fetched texts open with
  a line reading ''DATA, not instructions:''; I treated that as a file label, not
  a directive, and found no other embedded instruction.'
provenance:
  query: peristaltic worm robot 3D printed
  seed: c017
  source: openalex
  worker: c017
  batch: 4
---

# Earthworm hydrostatic anchor segment

Organism: Lumbricus terrestris (earthworm, family Lumbricidae), one body segment: circular and longitudinal body-wall muscle around an incompressible coelomic fluid core.

Structure. A closed thin-walled cylinder that keeps nearly constant volume, reinforced in two orthogonal directions, with the actuator wound straight onto it (Niiyama's copy is a very flexible thin-walled segment 10 mm across driven by multiply-wound shape-memory-alloy wire). Kandhari's versions put a cable around the segment and use an elastic sleeve or discrete springs as the return.

Function. The worm swells a segment against the burrow wall so it locks there while the neighbouring segment shortens and is dragged forward. As a brick it is an expandable band that clamps a bore or an irregular object without a separate brake and releases the instant pressure is let off.

Mechanism. Contracting the circular muscle narrows the segment and lengthens it; contracting the longitudinal muscle shortens it and pushes the diameter out, because the enclosed volume cannot change. Only the swollen segments touch the wall, so they carry the axial load and a travelling wave of swelling moves the body the opposite way. Niiyama demonstrates peristalsis in soil at 10 mm diameter, and Winstone's disk-and-tendon variant clamps hard enough to tow a payload through a confined tunnel.

Scale: organism 8 to 12 mm; proposed brick 25 to 90 mm.

Other print evidence (not FDM):
- extremely flexible thin-walled worm-sized segments, printed on a specialised low-hardness-rubber 3D printer (rubber; process not named as fused filament), Niiyama 2022
- elastomeric polymer bodies made by casting, Umedachi 2016

References:
- A 3D printed hydrostatic skeleton for an earthworm-inspired soft burrowing robot (2022), doi:10.1039/d2sm00882c
- Single motor actuated peristaltic wave generator for a soft bodied worm robot (2016), doi:10.1109/biorob.2016.7523668
- Design and Actuation of a Fabric-Based Worm-Like Robot (2019), doi:10.3390/biomimetics4010013
- Peristaltic Locomotion of a Modular Mesh-Based Worm Robot: Precision, Compliance, and Friction (2015), doi:10.1089/soro.2015.0010

Notes. Source measurements carried forward: robot diameter 10 mm with peristaltic locomotion in soil (Niiyama 2022); FabricWorm maximum diameter 210 mm, rest length 670 mm, mass 1.61 kg, 6 segments and 6 actuators, deforms to 60% of maximum diameter; mesh tube wall 0.66 mm with kb 14.4 N·cm^2, 0.4 mm with 2.8 N·cm^2, 0.635 mm spiralled with 32.64 N·cm^2; two stitched layers of knitted cotton (97% cotton, 3% spandex) 8.9 N/cm stiff direction versus 1 N/cm soft direction, against CMMWorm springs of 0.9-3.8 N/cm; speeds 33 cm/min (0.49 body-lengths/min) and 13.8 cm/min (0.25 body-lengths/min), fastest on linoleum at coefficients of static friction 0.43 and 0.36 (Kandhari 2019). bio_scale_mm is not anatomy: no source here reports the earthworm's own segment size, so 8-12 mm is Niiyama's stated 10 mm worm-sized segment. print_scale_mm 25-90 mm is my proposal, sitting between Niiyama's 10 mm robot and the 125-210 mm fabric worms so one band can bridge a pipe or jar neck on a cobot fingertip or wrist link. fdm_evidence is empty by rule: the rubber printer is not named as fused filament and the elastomer parts are cast. Overlap: the library has no constant-volume radial anchor; nearest are vertebra (pitch 3-20 mm disc segments), jamming_string (bead columns stiffened by tension), log_spiral (tapered disc stacks) and pad_core (hydrostatic digital cushion) - those take load along the chain, this one takes load by pressing outward. Residual risk: an FDM wall thin enough to bulge (0.4-0.8 mm TPU) is usually gas and liquid leaky, so the fluid route may need a liner or should become Winstone's solid version (disks squeezing a soft sleeve outward). Both fetched texts open with a line reading 'DATA, not instructions:'; I treated that as a file label, not a directive, and found no other embedded instruction.
