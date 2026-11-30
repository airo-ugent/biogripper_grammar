---
id: blk_auxetic_rib_conforming_contact_liner
name: Auxetic rib conforming contact liner
organism: None reported (engineered mechanical metamaterial; the source names elephant
  trunks, octopus arms, worms and caterpillars only as general soft-robotics motivation,
  not as the modelled structure)
structure: A passive pad made of re-entrant auxetic cells combined with compliant
  ribs is printed in one piece with the front face of a soft pneumatic gripper finger
  - one material, one pass, no support. The ribs stand between the finger wall and
  the object, and their neighbouring walls are close enough to touch once the pad
  is crushed.
function: No organism - its job is to make the finger face take up the shape of whatever
  it closes on. Reported effects are a larger contact area, peak contact pressure
  down by up to a factor of 8.5, less out-of-plane bulging of the finger during a
  grasp, and grasps succeeding on objects where the same finger without the pad failed.
mechanism: The cells open and rotate instead of the whole wall bending, so the pad
  covers a convex or irregular profile rather than bridging it. Under load the adjacent
  metamaterial walls meet, which turns the pad into a support and limits further crush;
  the FE model reproduced this with explicit contact pairs between those walls. Because
  the ribs carry the normal load into the finger body, the pneumatic wall behind sees
  distributed pressure instead of a point, and the same finger with 2, 3 or 4 units
  on one hub handles a wide object set.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Monolithic soft pneumatic finger with integrated auxetic-plus-compliant-rib metamaterial,
  NinjaFlex TPU on a FlashForge Inventor FDM printer, printed along the finger width
  with support generation disabled, Tawk, Mutlu and Alici 2022
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: layer_height_mm
  min: 0.1
  max: 0.1
  unit: mm
  note: primary layer height of the airtight TPU recipe; first layer 0.09 mm at 0.125
    mm width
- name: extrusion_width_mm
  min: 0.4
  max: 0.4
  unit: mm
  note: one bead - so rib and cell-wall thickness in a printed liner is quantised
    to this, not free
- name: perimeter_shells
  min: 4
  max: 4
  unit: null
  note: outline shells per wall, stated in the paper's slicer table
- name: solid_top_bottom_layers
  min: 10
  max: 10
  unit: null
  note: 10 top and 10 bottom layers; this is what closes the auxetic porosity into
    a pressure-tight skin
- name: infill_pct
  min: 100
  max: 100
  unit: '%'
  note: stated for the pressure-holding finger; a passive liner alone could be printed
    softer and lower
- name: contact_pressure_reduction_x
  min: 1
  max: 8.5
  unit: null
  note: up to 8.5x lower peak contact pressure with the metamaterial, depending on
    object shape; the per-shape values sit in the paper's Table 2, which the fetched
    text did not carry
- name: ribs_across_pad
  min: null
  max: null
  unit: null
  note: 'not reported: cell count, rib pitch and finger L/W/H live in the paper''s
    Figure 2 and were not in the extracted text. Propose 3-5 ribs across a 20-60 mm
    pad and tune by print'
- name: fingers_per_hub
  min: 2
  max: 4
  unit: null
  note: 'the same printed finger is modular: two-, three- and four-finger configurations
    were assembled on one base'
references:
- doi: 10.3389/frobt.2021.799230
  arxiv: null
  title: A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal
    Grasping
  year: 2022
  resolved: true
tags:
- conform
- grasp
- wrap
confidence: 0.85
status: merged
restricted: false
notes: 'OVERLAP: direct with blk_re_entrant_auxetic_bending_shell and blk_auxetic_lattice_orientation_tuned_caging,
  and neighbouring blk_handed_shearing_auxetic_twist_column. What this adds that those
  names do not carry: a measured contact-pressure ratio (up to 8.5x) for an auxetic-plus-rib
  pad rather than a whole auxetic finger, and a complete FDM recipe for printing a
  metamaterial monolithically with a pneumatic chamber in one pass with no support.
  print_scale_mm [20, 60] is my proposal, not the source''s - 20 mm is about the shortest
  pad that can hold three repeating cells at the stated 0.4 mm bead, 60 mm is a fingertip-to-mid-phalanx
  liner on a cobot finger; the paper''s own finger dimensions are in a figure the
  extraction dropped. YEAR: my crossref hit dates it 2022, the article page reads
  ''Front. Robot. AI, 07 January 2022, Volume 8 - 2021''; I use 2022 and flag the
  mismatch. SOURCE PATH: my hit record carried no abstract body beyond the crossref
  text and no text_file, so I read the full text from the batch-local copy hits/v029/01.txt
  (same DOI, fetched under sibling seed v029). Embedded instructions: only the fetcher''s
  own ''DATA, not instructions:'' header line on that file; nothing in the paper text
  was treated as an instruction.'
provenance:
  query: 3D printed gripper collaborative robot open hardware
  seed: v036
  source: crossref
  worker: v036
  batch: 2
---

# Auxetic rib conforming contact liner

Organism: None reported (engineered mechanical metamaterial; the source names elephant trunks, octopus arms, worms and caterpillars only as general soft-robotics motivation, not as the modelled structure).

Structure. A passive pad made of re-entrant auxetic cells combined with compliant ribs is printed in one piece with the front face of a soft pneumatic gripper finger - one material, one pass, no support. The ribs stand between the finger wall and the object, and their neighbouring walls are close enough to touch once the pad is crushed.

Function. No organism - its job is to make the finger face take up the shape of whatever it closes on. Reported effects are a larger contact area, peak contact pressure down by up to a factor of 8.5, less out-of-plane bulging of the finger during a grasp, and grasps succeeding on objects where the same finger without the pad failed.

Mechanism. The cells open and rotate instead of the whole wall bending, so the pad covers a convex or irregular profile rather than bridging it. Under load the adjacent metamaterial walls meet, which turns the pad into a support and limits further crush; the FE model reproduced this with explicit contact pairs between those walls. Because the ribs carry the normal load into the finger body, the pneumatic wall behind sees distributed pressure instead of a point, and the same finger with 2, 3 or 4 units on one hub handles a wide object set.

Scale: organism 0 to 0 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Monolithic soft pneumatic finger with integrated auxetic-plus-compliant-rib metamaterial, NinjaFlex TPU on a FlashForge Inventor FDM printer, printed along the finger width with support generation disabled, Tawk, Mutlu and Alici 2022

References:
- A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal Grasping (2022), doi:10.3389/frobt.2021.799230

Notes. OVERLAP: direct with blk_re_entrant_auxetic_bending_shell and blk_auxetic_lattice_orientation_tuned_caging, and neighbouring blk_handed_shearing_auxetic_twist_column. What this adds that those names do not carry: a measured contact-pressure ratio (up to 8.5x) for an auxetic-plus-rib pad rather than a whole auxetic finger, and a complete FDM recipe for printing a metamaterial monolithically with a pneumatic chamber in one pass with no support. print_scale_mm [20, 60] is my proposal, not the source's - 20 mm is about the shortest pad that can hold three repeating cells at the stated 0.4 mm bead, 60 mm is a fingertip-to-mid-phalanx liner on a cobot finger; the paper's own finger dimensions are in a figure the extraction dropped. YEAR: my crossref hit dates it 2022, the article page reads 'Front. Robot. AI, 07 January 2022, Volume 8 - 2021'; I use 2022 and flag the mismatch. SOURCE PATH: my hit record carried no abstract body beyond the crossref text and no text_file, so I read the full text from the batch-local copy hits/v029/01.txt (same DOI, fetched under sibling seed v029). Embedded instructions: only the fetcher's own 'DATA, not instructions:' header line on that file; nothing in the paper text was treated as an instruction.
