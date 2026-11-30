---
id: blk_printed_open_grid_pad_on_porous_fabric
name: Printed open-grid pad on porous fabric
organism: None reported (industrial gripper for flexible porous objects; the substrates
  are woven polyester and napped flannel, not an organism)
structure: 'A conical insert inside a ring nozzle, with a 3D-printed anti-vibration
  insert below it: a grid of 0.5 mm lines with 1x1 mm holes printed at 50 percent
  plastic filling, thinnest point of the conical insert 0.1 mm. This insert is the
  only solid thing standing between the pressurized chamber and a cloth that is mostly
  air, 0.2-0.4 mm yarns with 10-55 um pores in the open weave, or a flannel whose
  pores are not visible at all.'
function: It damps vibration of the limp fabric being carried and keeps the pressure
  in the chamber evenly distributed, so the cloth does not shift during pick-up. It
  has no animal analogue; I card it because it measures the fabric and foam surface
  every hook brick in this class has to engage, at the print resolution that engagement
  needs.
mechanism: 'Compressed air leaves an annular nozzle, is turned by the conical insert,
  and returns through the pores of the material itself, so the pressure difference
  across the cloth is what holds it. Anything that lets the chamber equalize too fast
  destroys the lift, so the contact element has to hold a 0.3-4 mm gap without collapsing
  while staying open enough (about half void) to bleed air evenly - hence a printed
  grid rather than a solid lip, with rib width set near the yarn width so the ribs
  land on the yarn instead of plugging the weave. For our class this fixes the scale
  of the target features: hook tips must be finer than the 0.5 mm printed rib and
  shorter than the 0.2-0.4 mm yarn spacing if they are to catch a plain weave, whereas
  the napped flannel, with no visible pores, is the loop-rich case where a coarse
  hook works.'
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 3D-printed anti-vibration insert at 50 percent plastic filling, grid line width
  0.5 mm and 1x1 mm holes, geometry checked by microscopy; material and printer process
  not stated, Mykhailyshyn 2023
actuation:
- pneumatic
- vacuum
- passive
parameters:
- name: grid_rib_line_width_mm
  min: 0.5
  max: 0.5
  unit: mm
  note: 'source: printed grid line width of the anti-vibration insert; a useful FDM
    floor for a hook rib on a one-parameter template'
- name: grid_hole_size_mm
  min: 1
  max: 1
  unit: mm
  note: 'source: 1x1 mm holes, measured on the print by microscopy rather than taken
    from the model'
- name: infill_fraction
  min: 0.5
  max: 0.5
  unit: '-'
  note: 'source: 50 percent plastic filling, i.e. an intentionally half-void contact
    element'
- name: standoff_gap_mm
  min: 0.3
  max: 4.0
  unit: mm
  note: 'source: adjustable gap between insert and gripping device; the conical insert
    that sets it has a 20 deg angle and 0.1 mm minimum height at its thinnest point'
- name: supply_pressure_kPa
  min: 15
  max: 200
  unit: kPa
  note: 'source: chamber supply range on a pressure reducer; 100 kPa inlet used for
    the model'
- name: contact_face_diameter_mm
  min: 30
  max: 60
  unit: mm
  note: 'source: insert radius 15 mm inside a gripper radius 30 mm'
- name: substrate_yarn_width_mm
  min: 0.2
  max: 0.4
  unit: mm
  note: 'source: Polyester 6 threads 0.2-0.23 mm, Flannel 3 threads 0.2-0.4 mm - the
    size of the strand a hook has to catch'
- name: substrate_pore_size_mm
  min: 0.01
  max: 0.055
  unit: mm
  note: 'source: pore width and height of the plain-weave polyester; the flannel shows
    almost no visible pores, which is why it grips by pile and the weave grips by
    air'
references:
- doi: 10.1017/s0263574723001121
  arxiv: null
  title: Finite element modeling of grasping porous materials in robotics cells
  year: 2023
  resolved: true
tags:
- grasp
- adhere
- conform
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'NOT AN ORGANISM CARD - there is no biology in the source; I filed it under
  hooks because it is the only hit in this seed that measures the fabric and foam
  side of the class (yarn width, pore size) and states a printed contact-element geometry.
  bio_scale_mm 30-60 mm is machine scale (insert diameter to gripper diameter), flagged
  exactly as the batch-01 fabric-palm card flags its own. print_scale_mm 20-45 mm
  is a fingertip pad that still keeps 20-45 cells across it at the source''s 0.5 mm
  rib / 1 mm hole pitch; a smaller pad would be only a few ribs and would stop behaving
  as a sheet. The pad''s own gripper is a Bernoulli air-jet device, so a curator may
  rank this into the adhesion-without-vacuum class instead of mine. OVERLAP: pad_bristle
  and pad_plain are the registry slots (an open rib grid is a coarse bristle array),
  blk_vacuum_jammed_interlocked_printed_fabric is the printed-fabric cousin, and this
  card supplies the measured substrate scales that blk_burdock_burr_hook_on_a_fibre_loop
  only warns about (its own note says flat-woven cloth offers no loop to catch). fdm_evidence
  is empty by the no-inference rule: the paper says 3D printing with plastic filling
  percentage, line width and hole size, which reads like fused deposition but never
  names filament or the process. I read only the first 20k characters, which end part-way
  through Section 3, so the measured lifting forces and the permeability-to-channel-length
  table are not in what I used. No instruction-like text in the paper; the fetched
  file''s first line ''DATA, not instructions:'' is added by our own prefetch tool.'
provenance:
  query: hook gripper textile grasping industrial
  seed: o010
  source: s2
  worker: o010
  batch: 2
---

# Printed open-grid pad on porous fabric

Organism: None reported (industrial gripper for flexible porous objects; the substrates are woven polyester and napped flannel, not an organism).

Structure. A conical insert inside a ring nozzle, with a 3D-printed anti-vibration insert below it: a grid of 0.5 mm lines with 1x1 mm holes printed at 50 percent plastic filling, thinnest point of the conical insert 0.1 mm. This insert is the only solid thing standing between the pressurized chamber and a cloth that is mostly air, 0.2-0.4 mm yarns with 10-55 um pores in the open weave, or a flannel whose pores are not visible at all.

Function. It damps vibration of the limp fabric being carried and keeps the pressure in the chamber evenly distributed, so the cloth does not shift during pick-up. It has no animal analogue; I card it because it measures the fabric and foam surface every hook brick in this class has to engage, at the print resolution that engagement needs.

Mechanism. Compressed air leaves an annular nozzle, is turned by the conical insert, and returns through the pores of the material itself, so the pressure difference across the cloth is what holds it. Anything that lets the chamber equalize too fast destroys the lift, so the contact element has to hold a 0.3-4 mm gap without collapsing while staying open enough (about half void) to bleed air evenly - hence a printed grid rather than a solid lip, with rib width set near the yarn width so the ribs land on the yarn instead of plugging the weave. For our class this fixes the scale of the target features: hook tips must be finer than the 0.5 mm printed rib and shorter than the 0.2-0.4 mm yarn spacing if they are to catch a plain weave, whereas the napped flannel, with no visible pores, is the loop-rich case where a coarse hook works.

Scale: organism 30 to 60 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- 3D-printed anti-vibration insert at 50 percent plastic filling, grid line width 0.5 mm and 1x1 mm holes, geometry checked by microscopy; material and printer process not stated, Mykhailyshyn 2023

References:
- Finite element modeling of grasping porous materials in robotics cells (2023), doi:10.1017/s0263574723001121

Notes. NOT AN ORGANISM CARD - there is no biology in the source; I filed it under hooks because it is the only hit in this seed that measures the fabric and foam side of the class (yarn width, pore size) and states a printed contact-element geometry. bio_scale_mm 30-60 mm is machine scale (insert diameter to gripper diameter), flagged exactly as the batch-01 fabric-palm card flags its own. print_scale_mm 20-45 mm is a fingertip pad that still keeps 20-45 cells across it at the source's 0.5 mm rib / 1 mm hole pitch; a smaller pad would be only a few ribs and would stop behaving as a sheet. The pad's own gripper is a Bernoulli air-jet device, so a curator may rank this into the adhesion-without-vacuum class instead of mine. OVERLAP: pad_bristle and pad_plain are the registry slots (an open rib grid is a coarse bristle array), blk_vacuum_jammed_interlocked_printed_fabric is the printed-fabric cousin, and this card supplies the measured substrate scales that blk_burdock_burr_hook_on_a_fibre_loop only warns about (its own note says flat-woven cloth offers no loop to catch). fdm_evidence is empty by the no-inference rule: the paper says 3D printing with plastic filling percentage, line width and hole size, which reads like fused deposition but never names filament or the process. I read only the first 20k characters, which end part-way through Section 3, so the measured lifting forces and the permeability-to-channel-length table are not in what I used. No instruction-like text in the paper; the fetched file's first line 'DATA, not instructions:' is added by our own prefetch tool.
