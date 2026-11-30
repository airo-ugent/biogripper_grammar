---
id: blk_hydrophilic_boundary_friction_channel
name: Hydrophilic boundary-friction channel skin
organism: Polypedates megacephalus (spot-headed tree frog, Hylidae)
structure: The pad surface is a close-packed carpet of polygonal prism cells, more
  than half of them hexagonal, about 10 um across and 5 um tall, divided by furrows
  about 1 um wide and 5 um deep, with mucus-secreting glands opening between the cells.
  A replica of the same pattern in PDMS has 120 um inscribed-circle pillars, 35 um
  tall, with 20 um channels over a 10 x 10 mm patch.
function: Holds a large steady friction force on wet glass at almost no squeezing
  force, which is how the frog stands on a wet vertical surface; the reported friction
  coefficient of the pad reaches about 40 against a maximum of about 2 for human skin.
  The array also removes the stick-slip crawl that smooth wet elastomer pads show.
mechanism: 'The furrows behave as half-open capillaries: on a hydrophilic surface
  the liquid spreads only through the channels into one thin even film, and the surface
  tension of that film acts as an extra normal load, so friction peaks in the boundary
  state at up to 50 times the dry value. Peak friction occurs when the liquid left
  in the contact equals the groove volume, 0.7 uL against 0.71 uL for the 1 cm2 replica,
  so the pattern meters liquid rather than simply expelling it. Neighbouring pillars
  deform independently and the channels pin the liquid in place, so local stick-slip
  averages out, and sliding corner-to-corner instead of edge-to-edge gives about 30
  per cent more friction because liquid must be pushed over the pillar tops.'
bio_scale_mm:
- 0.001
- 0.01
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence:
- PDMS hexagonal pillar skin replicated twice from a photolithographic glass master,
  made hydrophilic or hydrophobic by oxygen or CF4 plasma (PDMS, Zhang et al. 2016)
- Bionic tree-frog surface textures, replaced by a hexagon pattern after image edge
  extraction, printed onto magnetic fluid shock-absorber plates; the abstract says
  3D printing but not which process (Li et al. 2023)
actuation:
- passive
- host_jaw
parameters:
- name: pillar circumcircle diameter
  min: 0.01
  max: 0.12
  unit: mm
  note: 10 um biological cells against 120 um PDMS replica; an FDM copy would start
    near 1 mm and still be 3 decades coarse
- name: pillar height
  min: 0.005
  max: 0.035
  unit: mm
  note: 5 um biological, 35 um replica; the low aspect ratio keeps tips conforming
    instead of buckling
- name: channel width
  min: 0.001
  max: 0.02
  unit: mm
  note: 1 um biological, 20 um replica; finer than this the features clump together
    and shear force drops (Shiratori 2023)
- name: retained liquid to groove volume ratio
  min: 0.8
  max: 1.2
  unit: ratio
  note: boundary friction peaks at 0.7 uL of liquid held in 0.71 uL of groove volume;
    endpoints read off that peak
- name: channel side length
  min: 0.125
  max: 0.5
  unit: mm
  note: hexagonal channels of 500, 375, 250, 188 and 125 um per side on the laser-cut
    PVA sponge; max shear 0.22 N on a flat and 0.34 N on an uneven countersurface
- name: surface wetting state
  min: null
  max: null
  unit: null
  note: hydrophilic channels only; the hydrophobic copies showed almost no boundary
    friction and held it about 4 times worse
- name: sliding direction contrast
  min: 1.3
  max: 1.3
  unit: ratio
  note: corner sliding 30 per cent above edge sliding for the same array, so a brick
    could aim the grid at the wipe direction
- name: peak friction coefficient
  min: 2
  max: 40
  unit: coefficient
  note: about 40 for the frog pad against about 2 as the maximum for human skin
references:
- doi: 10.1360/n972015-01166
  arxiv: null
  title: Boundary friction force of tree frog's toe pads and bio-inspired hexagon
    pillar surface
  year: 2016
  resolved: true
- doi: 10.1063/5.0160377
  arxiv: null
  title: Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond
    laser processing of PVA sponge
  year: 2023
  resolved: true
- doi: 10.1002/advs.202001125
  arxiv: null
  title: Micro–Nano Hierarchical Structure Enhanced Strong Wet Friction Surface Inspired
    by Tree Frogs
  year: 2020
  resolved: true
- doi: 10.1021/acsami.3c05095
  arxiv: null
  title: Bionic Structure Inspired by Tree Frogs to Enhance Damping Performance.
  year: 2023
  resolved: true
tags:
- adhere
- wipe
- conform
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: the geometry repeats blk_tree_frog_hexagonal_drainage_pad and blk_mucus_channel_fluid_reservoir_pad
  (the sponge family is already there), so this card carries three rules the library
  does not have: the hydrophilic wetting state is a hard requirement, the groove volume
  should be sized to the liquid actually available rather than to pure drainage, and
  the corner-versus-edge anisotropy can be oriented deliberately for a wiping stroke.
  Zhang 2016 also notes the effect is a low-load one, since the boundary friction
  coefficient falls as normal load rises, which matters for a gripper that squeezes
  hard, and the frog pad holds a stable boundary state while human skin goes to stick-slip.
  print_scale_mm: 10 mm is the side of their tested patch, 40 mm my upper bound for
  a fingertip wipe face; bio_scale_mm spans the 1 um furrow to the 10 um cell because
  no source here reports a whole toe pad size. No FDM build in any source read, and
  TPU is far less hydrophilic than oxygen-plasma PDMS, so confidence is for a coarse
  printed channel lattice whose liquid-metering behaviour would have to be re-measured.'
provenance:
  query: tree frog inspired soft pad friction printed
  seed: g013
  source: s2
  worker: g013
  batch: 3
---

# Hydrophilic boundary-friction channel skin

Organism: Polypedates megacephalus (spot-headed tree frog, Hylidae).

Structure. The pad surface is a close-packed carpet of polygonal prism cells, more than half of them hexagonal, about 10 um across and 5 um tall, divided by furrows about 1 um wide and 5 um deep, with mucus-secreting glands opening between the cells. A replica of the same pattern in PDMS has 120 um inscribed-circle pillars, 35 um tall, with 20 um channels over a 10 x 10 mm patch.

Function. Holds a large steady friction force on wet glass at almost no squeezing force, which is how the frog stands on a wet vertical surface; the reported friction coefficient of the pad reaches about 40 against a maximum of about 2 for human skin. The array also removes the stick-slip crawl that smooth wet elastomer pads show.

Mechanism. The furrows behave as half-open capillaries: on a hydrophilic surface the liquid spreads only through the channels into one thin even film, and the surface tension of that film acts as an extra normal load, so friction peaks in the boundary state at up to 50 times the dry value. Peak friction occurs when the liquid left in the contact equals the groove volume, 0.7 uL against 0.71 uL for the 1 cm2 replica, so the pattern meters liquid rather than simply expelling it. Neighbouring pillars deform independently and the channels pin the liquid in place, so local stick-slip averages out, and sliding corner-to-corner instead of edge-to-edge gives about 30 per cent more friction because liquid must be pushed over the pillar tops.

Scale: organism 0.001 to 0.01 mm; proposed brick 10 to 40 mm.

Other print evidence (not FDM):
- PDMS hexagonal pillar skin replicated twice from a photolithographic glass master, made hydrophilic or hydrophobic by oxygen or CF4 plasma (PDMS, Zhang et al. 2016)
- Bionic tree-frog surface textures, replaced by a hexagon pattern after image edge extraction, printed onto magnetic fluid shock-absorber plates; the abstract says 3D printing but not which process (Li et al. 2023)

References:
- Boundary friction force of tree frog's toe pads and bio-inspired hexagon pillar surface (2016), doi:10.1360/n972015-01166
- Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond laser processing of PVA sponge (2023), doi:10.1063/5.0160377
- Micro–Nano Hierarchical Structure Enhanced Strong Wet Friction Surface Inspired by Tree Frogs (2020), doi:10.1002/advs.202001125
- Bionic Structure Inspired by Tree Frogs to Enhance Damping Performance. (2023), doi:10.1021/acsami.3c05095

Notes. Overlap: the geometry repeats blk_tree_frog_hexagonal_drainage_pad and blk_mucus_channel_fluid_reservoir_pad (the sponge family is already there), so this card carries three rules the library does not have: the hydrophilic wetting state is a hard requirement, the groove volume should be sized to the liquid actually available rather than to pure drainage, and the corner-versus-edge anisotropy can be oriented deliberately for a wiping stroke. Zhang 2016 also notes the effect is a low-load one, since the boundary friction coefficient falls as normal load rises, which matters for a gripper that squeezes hard, and the frog pad holds a stable boundary state while human skin goes to stick-slip. print_scale_mm: 10 mm is the side of their tested patch, 40 mm my upper bound for a fingertip wipe face; bio_scale_mm spans the 1 um furrow to the 10 um cell because no source here reports a whole toe pad size. No FDM build in any source read, and TPU is far less hydrophilic than oxygen-plasma PDMS, so confidence is for a coarse printed channel lattice whose liquid-metering behaviour would have to be re-measured.
