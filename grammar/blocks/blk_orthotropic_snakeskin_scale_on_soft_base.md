---
id: blk_orthotropic_snakeskin_scale_on_soft_base
name: Orthotropic snakeskin scale-on-soft-base skin
organism: Serpentes (snakes); printed on a soft robotic snake
structure: 'A compliant skin sheet with harder scales fixed into it on the ventral
  side, laid in rows and free at their rear edges. Qi 2022 builds exactly that as
  a print: a soft skin base with embedded rigid scales attached to the robot''s ventral
  surface, described as orthotropic friction anisotropy. Sharma 2023 describes the
  biological original as overlapping scales with frequent tooth-like protrusions.'
function: It gives the animal traction that is cheap forward and expensive backward,
  so undulation propels instead of scrunching. In Qi 2022's version the scale shapes
  and arrangements choose the gearing, so the robot can travel either with or against
  the travelling-wave direction, and it still works on concrete, a grass lawn and
  inside pipes of different dimensions and materials.
mechanism: Cantilevered scales catch substrate asperities when loaded rearward and
  lift clear when loaded forward, so net drag differs by direction; the soft backing
  lets the whole array conform to a curved or granular surface, keeping the teeth
  engaged instead of riding up. Because the anisotropy comes from geometry, Qi 2022
  can reverse the effective direction of travel by changing scale shape and arrangement
  alone, and can steer by applying additional pressure bias in one air path to break
  the symmetry of body deformation.
bio_scale_mm:
- 2.0
- 60.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Multi-material 3D-printed snakeskin of a soft base with embedded rigid scales, process
  not named in the abstract (a single-pass soft-plus-rigid print is more usually a
  resin jetting process), Qi 2022
actuation:
- passive
- pneumatic
- host_jaw
parameters:
- name: scale row pitch
  min: 2
  max: 12
  unit: mm
  note: not given in the abstract; proposed for a fingertip skin
- name: free scale overhang
  min: 1
  max: 6
  unit: mm
  note: the rear edge that catches; longer overhang gears harder but peels off sooner
- name: scale height above base
  min: 0.6
  max: 3
  unit: mm
  note: proposed; ~0.6 mm is about the smallest reliable feature in TPU on a 0.4 mm
    nozzle
- name: soft backing thickness
  min: 1.5
  max: 8
  unit: mm
  note: Qi 2022's soft skin base; thickness sets conformability on the curved and
    concave surfaces we must wipe
- name: scale shape family
  min: null
  max: null
  unit: discrete
  note: 'Qi 2022: ''the bioinspired designs of scale shapes and arrangements lead
    effectively to various types of anisotropic friction'' - shape family, not size,
    is the primary design variable and should be a template switch'
- name: row skew
  min: 0
  max: 45
  unit: deg
  note: proposed; the paper's arrangements are what switch travel direction relative
    to the wave
- name: patch size on fingertip
  min: 25
  max: 90
  unit: mm
  note: brick span, our choice, from pad to finger length
- name: normal-load bias across the patch
  min: 0
  max: 100
  unit: percent
  note: the gripper analogue of Qi 2022's pressure bias in one air path, used to break
    symmetry and pick a direction
references:
- doi: 10.1089/soro.2022.0051
  arxiv: null
  title: Bioinspired 3D-Printed Snakeskins Enable Effective Serpentine Locomotion
    of a Soft Robotic Snake
  year: 2022
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
- doi: 10.3390/biomimetics8010062
  arxiv: null
  title: Tribological Behavior of Bioinspired Surfaces
  year: 2023
  resolved: true
tags:
- adhere
- lock
- wipe
- clean
- reach
confidence: 0.75
status: verified
restricted: false
notes: 'Deliberate overlap with blk_snake_scale / pad_scales (promoted): the mechanism
  is the same, so this card is only worth filing for its printed implementation and
  control knobs. It adds (a) Qi 2022''s finding that scale shape and arrangement switch
  the anisotropy type and can reverse travel direction, i.e. gearing as a design variable
  on one brick, and (b) direction selection by asymmetric normal load, which a gripper
  already has from its jaw. Hossain 2026 corroborates the function in general terms
  (oriented scales reduce backward slip without affecting forward movement) and Sharma
  2023 the geometry (overlapping Python regius ventral scales with tooth-like protrusions,
  reducing wear and friction) but neither gives mm values, so bio_scale_mm [2, 60]
  is my estimate for one ventral scale up to a scale-row patch. For a filament route
  this needs two prints or a two-nozzle machine - a TPU base with bonded or inserted
  PETG/PA scales - since no source here shows a single-pass FDM soft-plus-rigid skin.
  fdm_evidence is empty for the same reason: the abstract says only ''multi-material
  three-dimensional-printed''.'
provenance:
  query: bioinspired anisotropic friction surface 3D printed
  seed: g021
  source: openalex
  worker: g021
  batch: 3
---

# Orthotropic snakeskin scale-on-soft-base skin

Organism: Serpentes (snakes); printed on a soft robotic snake.

Structure. A compliant skin sheet with harder scales fixed into it on the ventral side, laid in rows and free at their rear edges. Qi 2022 builds exactly that as a print: a soft skin base with embedded rigid scales attached to the robot's ventral surface, described as orthotropic friction anisotropy. Sharma 2023 describes the biological original as overlapping scales with frequent tooth-like protrusions.

Function. It gives the animal traction that is cheap forward and expensive backward, so undulation propels instead of scrunching. In Qi 2022's version the scale shapes and arrangements choose the gearing, so the robot can travel either with or against the travelling-wave direction, and it still works on concrete, a grass lawn and inside pipes of different dimensions and materials.

Mechanism. Cantilevered scales catch substrate asperities when loaded rearward and lift clear when loaded forward, so net drag differs by direction; the soft backing lets the whole array conform to a curved or granular surface, keeping the teeth engaged instead of riding up. Because the anisotropy comes from geometry, Qi 2022 can reverse the effective direction of travel by changing scale shape and arrangement alone, and can steer by applying additional pressure bias in one air path to break the symmetry of body deformation.

Scale: organism 2 to 60 mm; proposed brick 25 to 90 mm.

Other print evidence (not FDM):
- Multi-material 3D-printed snakeskin of a soft base with embedded rigid scales, process not named in the abstract (a single-pass soft-plus-rigid print is more usually a resin jetting process), Qi 2022

References:
- Bioinspired 3D-Printed Snakeskins Enable Effective Serpentine Locomotion of a Soft Robotic Snake (2022), doi:10.1089/soro.2022.0051
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03
- Tribological Behavior of Bioinspired Surfaces (2023), doi:10.3390/biomimetics8010062

Notes. Deliberate overlap with blk_snake_scale / pad_scales (promoted): the mechanism is the same, so this card is only worth filing for its printed implementation and control knobs. It adds (a) Qi 2022's finding that scale shape and arrangement switch the anisotropy type and can reverse travel direction, i.e. gearing as a design variable on one brick, and (b) direction selection by asymmetric normal load, which a gripper already has from its jaw. Hossain 2026 corroborates the function in general terms (oriented scales reduce backward slip without affecting forward movement) and Sharma 2023 the geometry (overlapping Python regius ventral scales with tooth-like protrusions, reducing wear and friction) but neither gives mm values, so bio_scale_mm [2, 60] is my estimate for one ventral scale up to a scale-row patch. For a filament route this needs two prints or a two-nozzle machine - a TPU base with bonded or inserted PETG/PA scales - since no source here shows a single-pass FDM soft-plus-rigid skin. fdm_evidence is empty for the same reason: the abstract says only 'multi-material three-dimensional-printed'.
