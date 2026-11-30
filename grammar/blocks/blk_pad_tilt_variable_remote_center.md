---
id: blk_pad_tilt_variable_remote_center
name: Pad-tilt variable remote center
organism: None - engineered variable-stiffness shear-pad wrist (VRCC)
structure: A wrist yoke holding two or more angled rubber-metal shear pads whose tilt
  angle and their distance from the tool axis can be changed in place, by a sliding
  or rotating adjuster that reseats the pad ends.
function: 'It lets one device be retuned for different tasks instead of being built
  for one: the position of the remote center and the mix of translational versus rotational
  stiffness are moved by the adjuster. Joo 1998 verified that such a projection/stiffness
  variable device reproduced the behaviour of a wide range of commercial fixed-type
  RCCs.'
mechanism: 'Projection follows the pad tilt angle and the pad mounting radius, while
  lateral stiffness follows only the pad geometry, so tilting and sliding the pads
  separate two properties that a fixed pad ties together. Adding axial preload or
  tension to a pad also shifts its neutral surface (modular ratio Ec/Et greater than
  1), so stiffness and center position drift together with load unless an adjuster
  holds them - the reason a variable type is needed at all. For a gripper this is
  a stiffness switch: set the cartridge soft for wiping a curved surface, then dial
  it stiff for a scraping or pushing stroke.'
bio_scale_mm:
- 10.0
- 80.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Optimised RCC for peg-in-hole with elastic shearing pads, 3D-printed prototype (process
  not stated), Liu & Huang 2026 - fixed geometry, not in-situ variable
actuation:
- passive
- servo
- other
parameters:
- name: pad tilt (focal) angle phi
  min: null
  max: null
  unit: deg
  note: 'the adjuster''s first output: Joo 1996 Fig.12(g,h) shows projection and stiffness
    both varying with pad angle, and the paper''s own outlook names adjustable phi
    as the route to a variable RCC'
- name: pad mounting radius gamma
  min: null
  max: null
  unit: mm
  note: 'adjuster''s second output: projection proportional to gamma, lateral stiffness
    independent of it, so sliding pads outward lengthens reach for free'
- name: number of pads engaged
  min: 2
  max: 3
  unit: '-'
  note: the 1996 analysis works through a 2-element RCC and states the same approach
    extends to 3-element devices; 2 to 3 is my proposal for a printed cartridge, not
    a measured count
- name: offset error absorbed
  min: 0
  max: 6
  unit: mm
  note: printed fixed-geometry prototype figure, Liu & Huang 2026
- name: angular error absorbed
  min: 0
  max: 4
  unit: deg
  note: printed fixed-geometry prototype figure, Liu & Huang 2026
- name: axial preload fraction
  min: null
  max: null
  unit: '-'
  note: not quantified in readable sources; the Ec/Et about 2 asymmetry means an axial
    preload changes lateral stiffness and moves the center, so a printed adjuster
    should set preload deliberately
references:
- doi: 10.1299/jsmec.41.867
  arxiv: null
  title: Development of Variable RCC Using Elastomer Shear Pads
  year: 1998
  resolved: true
- doi: 10.1109/robot.1996.503792
  arxiv: null
  title: On the mechanics of elastomer shear pads for remote center compliance (RCC)
  year: 1996
  resolved: true
- doi: 10.1109/tmech.2026.3694352
  arxiv: null
  title: Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly
    Using a Novel Multistrategy Whale Optimization Algorithm
  year: 2026
  resolved: true
tags:
- conform
- stiffen
confidence: 0.62
status: verified
restricted: false
notes: 'Belongs to both this batch''s ''TPU and PETG compliant elements'' and ''stiffness
  switching'' classes: it is a mechanically tuned compliance rather than a jamming
  or tendon co-contraction switch. Overlap: same parked brick family blk_shear_loaded_elastomer_pad_rcc_mount,
  and functionally adjacent to the antagonistic co-contraction stiffening cards (e.g.
  blk_antagonistic_co_contraction_finger) - it changes wrist stiffness without motors
  on the joints. Evidence is thinner here than for the other cards: the 1998 paper
  I only hold by abstract (which states a projection/stiffness variable type that
  duplicates commercial fixed RCCs, but no adjuster detail), and the four Lee VRCC/ESP-shear-control
  hits (2000, 2001 x2, 2005, 2007, 2009 - the ones that would carry the adjuster design)
  came back with empty abstracts and no full text, so the adjuster geometry above
  is inferred from the 1996 paper''s stated outlook and must be treated as a proposal.
  ''servo'' and ''other'' in actuation are my inference for driving the adjuster;
  no source names a motor. bio_scale_mm/print_scale_mm are device estimates (no organism);
  print sized for a wrist cartridge with a sliding PETG wedge carrier and interchangeable
  tilted TPU pads, 50-120 mm, which is the bulk penalty the 1996 paper warns about
  when you want long projection at low stiffness.'
provenance:
  query: remote center compliance elastomer shear pads 3D printed
  seed: t021
  source: s2
  worker: t021
  batch: 2
---

# Pad-tilt variable remote center

Organism: None - engineered variable-stiffness shear-pad wrist (VRCC).

Structure. A wrist yoke holding two or more angled rubber-metal shear pads whose tilt angle and their distance from the tool axis can be changed in place, by a sliding or rotating adjuster that reseats the pad ends.

Function. It lets one device be retuned for different tasks instead of being built for one: the position of the remote center and the mix of translational versus rotational stiffness are moved by the adjuster. Joo 1998 verified that such a projection/stiffness variable device reproduced the behaviour of a wide range of commercial fixed-type RCCs.

Mechanism. Projection follows the pad tilt angle and the pad mounting radius, while lateral stiffness follows only the pad geometry, so tilting and sliding the pads separate two properties that a fixed pad ties together. Adding axial preload or tension to a pad also shifts its neutral surface (modular ratio Ec/Et greater than 1), so stiffness and center position drift together with load unless an adjuster holds them - the reason a variable type is needed at all. For a gripper this is a stiffness switch: set the cartridge soft for wiping a curved surface, then dial it stiff for a scraping or pushing stroke.

Scale: organism 10 to 80 mm; proposed brick 50 to 120 mm.

Other print evidence (not FDM):
- Optimised RCC for peg-in-hole with elastic shearing pads, 3D-printed prototype (process not stated), Liu & Huang 2026 - fixed geometry, not in-situ variable

References:
- Development of Variable RCC Using Elastomer Shear Pads (1998), doi:10.1299/jsmec.41.867
- On the mechanics of elastomer shear pads for remote center compliance (RCC) (1996), doi:10.1109/robot.1996.503792
- Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly Using a Novel Multistrategy Whale Optimization Algorithm (2026), doi:10.1109/tmech.2026.3694352

Notes. Belongs to both this batch's 'TPU and PETG compliant elements' and 'stiffness switching' classes: it is a mechanically tuned compliance rather than a jamming or tendon co-contraction switch. Overlap: same parked brick family blk_shear_loaded_elastomer_pad_rcc_mount, and functionally adjacent to the antagonistic co-contraction stiffening cards (e.g. blk_antagonistic_co_contraction_finger) - it changes wrist stiffness without motors on the joints. Evidence is thinner here than for the other cards: the 1998 paper I only hold by abstract (which states a projection/stiffness variable type that duplicates commercial fixed RCCs, but no adjuster detail), and the four Lee VRCC/ESP-shear-control hits (2000, 2001 x2, 2005, 2007, 2009 - the ones that would carry the adjuster design) came back with empty abstracts and no full text, so the adjuster geometry above is inferred from the 1996 paper's stated outlook and must be treated as a proposal. 'servo' and 'other' in actuation are my inference for driving the adjuster; no source names a motor. bio_scale_mm/print_scale_mm are device estimates (no organism); print sized for a wrist cartridge with a sliding PETG wedge carrier and interchangeable tilted TPU pads, 50-120 mm, which is the bulk penalty the 1996 paper warns about when you want long projection at low stiffness.
