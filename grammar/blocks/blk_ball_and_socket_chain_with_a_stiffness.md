---
id: blk_ball_and_socket_chain_with_a_stiffness
name: Ball-and-socket chain with a stiffness muscle
organism: Ateles (spider monkey), prehensile caudal vertebral chain and its muscular
  lining
structure: A column of identical plastic links joined ball-and-socket so it articulates
  in any direction but cannot stretch along its axis - a commercial cable dress pack
  in the prototype, which the authors say could equally be printed link by link. Three
  mechanically identical muscle tubes are anchored at equal spacing around that column
  on a circular frame inside a soft wrapped skin, with printed clips, end caps and
  base.
function: The animal's tail doubles as a load-bearing column when it stands upright
  on a branch and as a light balancing appendage in a leap, by changing how hard its
  muscular lining preloads the skeleton underneath. In the gripper the same column
  lets a finger wrap objects of very different shape and then hold that wrapped shape
  through reorientation and transport, with no force sensing.
mechanism: 'The inextensible chain forbids axial length change, so any muscle that
  lengthens can only bend the column and the finger follows a circular arc. Two channels
  then cover the whole task space: the differential between them sets curvature, while
  raising the common-mode pressure of the muscles leaves the curvature unchanged and
  preloads the links, so sixteen stiffness values were mapped at four fixed shapes
  - about twofold at a given curvature (0.63 to 1.32 Nm/rad at 0.4 rad, 0.71 to 1.71
  Nm/rad at 0.6 rad), 0.63 to 2.58 Nm/rad over the map. Stiffness and shape are therefore
  decoupled on the same three actuators, which is what a compliant-to-stiff finger
  brick needs.'
bio_scale_mm:
- 36.0
- 180.0
print_scale_mm:
- 36.0
- 150.0
fdm_evidence: []
other_print_evidence:
- muscle anchor clips, finger end caps and the two-part gripper base, 3D printed (material
  and process not stated), Arachchige 2020
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: finger module effective length
  min: 150
  max: 180
  unit: mm
  note: 150 mm muscle column inside a 180 mm finger
- name: finger module diameter
  min: 36
  max: 36
  unit: mm
  note: as built, three muscles plus the chain in one skin
- name: chain curl limit (subtended angle)
  min: 0
  max: 180
  unit: deg
  note: link count chosen so the backbone can close to a 180 deg arc
- name: muscle angular spacing
  min: 120
  max: 120
  unit: deg
  note: three identical muscles at the corners of an equilateral triangle; the numeric
    spacing is stripped from the fetched text, the geometry is stated
- name: muscle bladder inner diameter
  min: 11
  max: 11
  unit: mm
  note: silicone extension-mode bladder
- name: muscle bladder wall thickness
  min: 2
  max: 2
  unit: mm
  note: same bladder tube
- name: muscle extension strain at 700 kPa
  min: 0
  max: 50
  unit: '%'
  note: extension mode, sustained to 700 kPa (7 bar supply)
- name: bending stiffness at fixed curvature
  min: 0.63
  max: 2.58
  unit: Nm/rad
  note: Table I; set by common-mode actuation, shape held constant
references:
- doi: null
  arxiv: '2010.11473'
  title: A Novel Variable Stiffness Soft Robotic Gripper
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- stiffen
- conform
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: brick `route` already carries this animal (its source list holds
  blk_spider_monkey_prehensile_tail_chain), and the library holds ''Push-pull multi-backbone
  bending segment'', ''Antagonistic tendon co-contraction stiffening'', ''Triangulated
  torsion-resistant strain-limiting skeleton''; the new content is the third actuator
  reserved as a pure stiffness knob plus the measured shape-vs-stiffness map, so this
  is a merge candidate into `route`, not a new brick. SCALE: the source gives no dimensions
  for the monkey tail, so bio_scale_mm records the functional unit it built (36 mm
  chain diameter to 180 mm finger); print_scale_mm keeps the 36 mm section and trims
  the length to the 150 mm brick window. ACTUATION: the published drive is pneumatic
  muscles; ''tendon'' is my printable equivalent (three cables through the same links
  as a tension spine, two differential for shape, one common-mode to jam the joints)
  and is the version this class needs - record pneumatic truthfully, curator decides.
  PRINT: the backbone itself is an off-the-shelf Igus Triflex R-TRL40 dress pack,
  not printed; the authors state the units could be printed but found a full printed
  backbone cumbersome, which is the printability argument for a print-in-place PETG/PLA
  link chain. A TPU wrap skin plus a taped or microspine friction face is the interface
  to pad classes (b) and (e); the paper lined its fingers with sandpaper and matched
  the objects with the same paper, and used ~100 g objects one finger-length across.
  No instruction-shaped content in the fetched text (arXiv HTML page banners only).'
provenance:
  query: variable stiffness gripper
  seed: j003
  source: arxiv
  worker: j003
  batch: 3
---

# Ball-and-socket chain with a stiffness muscle

Organism: Ateles (spider monkey), prehensile caudal vertebral chain and its muscular lining.

Structure. A column of identical plastic links joined ball-and-socket so it articulates in any direction but cannot stretch along its axis - a commercial cable dress pack in the prototype, which the authors say could equally be printed link by link. Three mechanically identical muscle tubes are anchored at equal spacing around that column on a circular frame inside a soft wrapped skin, with printed clips, end caps and base.

Function. The animal's tail doubles as a load-bearing column when it stands upright on a branch and as a light balancing appendage in a leap, by changing how hard its muscular lining preloads the skeleton underneath. In the gripper the same column lets a finger wrap objects of very different shape and then hold that wrapped shape through reorientation and transport, with no force sensing.

Mechanism. The inextensible chain forbids axial length change, so any muscle that lengthens can only bend the column and the finger follows a circular arc. Two channels then cover the whole task space: the differential between them sets curvature, while raising the common-mode pressure of the muscles leaves the curvature unchanged and preloads the links, so sixteen stiffness values were mapped at four fixed shapes - about twofold at a given curvature (0.63 to 1.32 Nm/rad at 0.4 rad, 0.71 to 1.71 Nm/rad at 0.6 rad), 0.63 to 2.58 Nm/rad over the map. Stiffness and shape are therefore decoupled on the same three actuators, which is what a compliant-to-stiff finger brick needs.

Scale: organism 36 to 180 mm; proposed brick 36 to 150 mm.

Other print evidence (not FDM):
- muscle anchor clips, finger end caps and the two-part gripper base, 3D printed (material and process not stated), Arachchige 2020

References:
- A Novel Variable Stiffness Soft Robotic Gripper (2020), arXiv:2010.11473

Notes. OVERLAP: brick `route` already carries this animal (its source list holds blk_spider_monkey_prehensile_tail_chain), and the library holds 'Push-pull multi-backbone bending segment', 'Antagonistic tendon co-contraction stiffening', 'Triangulated torsion-resistant strain-limiting skeleton'; the new content is the third actuator reserved as a pure stiffness knob plus the measured shape-vs-stiffness map, so this is a merge candidate into `route`, not a new brick. SCALE: the source gives no dimensions for the monkey tail, so bio_scale_mm records the functional unit it built (36 mm chain diameter to 180 mm finger); print_scale_mm keeps the 36 mm section and trims the length to the 150 mm brick window. ACTUATION: the published drive is pneumatic muscles; 'tendon' is my printable equivalent (three cables through the same links as a tension spine, two differential for shape, one common-mode to jam the joints) and is the version this class needs - record pneumatic truthfully, curator decides. PRINT: the backbone itself is an off-the-shelf Igus Triflex R-TRL40 dress pack, not printed; the authors state the units could be printed but found a full printed backbone cumbersome, which is the printability argument for a print-in-place PETG/PLA link chain. A TPU wrap skin plus a taped or microspine friction face is the interface to pad classes (b) and (e); the paper lined its fingers with sandpaper and matched the objects with the same paper, and used ~100 g objects one finger-length across. No instruction-shaped content in the fetched text (arXiv HTML page banners only).
