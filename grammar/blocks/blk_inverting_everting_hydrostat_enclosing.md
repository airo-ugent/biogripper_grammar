---
id: blk_inverting_everting_hydrostat_enclosing
name: Inverting-everting hydrostat enclosing grip
organism: Octopoda (octopus arm muscular hydrostat; built in the source as a fluid-filled
  toroidal membrane)
structure: A sealed, slightly stretchable tube filled with incompressible liquid and
  looped back on itself into a torus, sleeved in a diagonal-cross mesh cylinder that
  stops it bulging, with a friction-held dumbbell stopper inside near the free tip
  and a thin thread tied to that stopper running out through the base.
function: Rather than pinching, the soft body turns itself inside-out so the object
  is enveloped by a closed fluid volume; the reported robotic version enclosed a 25
  mm cube and users preferred its adaptable grip over a printed cable hand and a split
  hook.
mechanism: Pulling the thread drags the internal stopper toward the base, so the membrane
  rolls inside-out along its own length and the free end extends and curves around
  the load. Because the volume is closed, the everted section stays pressurised and
  stiff with no external pump, and the mesh sets the bend radius; releasing the cable
  lets the fluid run the membrane back, so opening costs no second actuator.
bio_scale_mm:
- 51.0
- 127.0
print_scale_mm:
- 45.0
- 130.0
fdm_evidence: []
other_print_evidence:
- flexible mesh housing (two bolted half-cylinders) and friction stopper of the everting
  hydrostat, Formlabs Flexible 80A resin, Park 2025
actuation:
- tendon
- hydraulic
- passive
parameters:
- name: membrane_length
  min: 127.0
  max: 127.0
  unit: mm
  note: 'source value: 12.7 cm sealed membrane (commercial ''water wiggler'', 279.4
    g)'
- name: membrane_outer_diameter
  min: 51.0
  max: 51.0
  unit: mm
  note: 'source value: 5.1 cm'
- name: housing_inner_diameter
  min: 52.0
  max: 52.0
  unit: mm
  note: only 1 mm clearance on diameter, so the mesh sets the curvature of the everted
    limb
- name: housing_length
  min: 145.0
  max: 145.0
  unit: mm
  note: made 18 mm longer than the membrane to give it travel
- name: free_tip_protrusion
  min: 25.0
  max: 25.0
  unit: mm
  note: unloaded stand-off of the tip outside the housing, stopper parked near the
    tip
- name: stopper_diameter
  min: 14.0
  max: 14.0
  unit: mm
  note: dumbbell stopper held by friction; fixes where inversion starts
- name: stopper_height
  min: 18.0
  max: 18.0
  unit: mm
  note: source value
- name: actuation_cable_tension
  min: 1.6
  max: 3.0
  unit: N
  note: peak 1.6 N horizontal, under 3.0 N with the forearm vertical and the 279 g
    membrane hanging on the line
references:
- doi: 10.1109/robosoft63089.2025.11020905
  arxiv: '2503.01585'
  title: Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal
    Devices
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Print scale: shortened the source''s 127 mm prosthetic membrane to 45-130
  mm so an enclosing tip stays inside a cobot fingertip-to-wrist envelope while keeping
  the reported ~1 mm mesh clearance. The biological framing is mine: the source names
  no organism, it says ''soft inverting-everting toroidal hydrostat'', and hydrostat
  is the muscular-hydrostat concept already carded as blk_log_spiral. Overlap: blk_log_spiral
  (octopus arm, elephant trunk) reaches by tapered spiral bending, this extends by
  eversion; the card''s real contribution is force data - 1.6 N cable tension and
  15.8 N pull-out against 30.0 N and 6.9 N for a printed cable hand. No FDM version
  of the mechanism exists in these sources, the membrane was bought and only the resin
  housing and stopper were printed, so the open risk is printing a liquid-tight single-wall
  TPU 95A bladder and pressure-cycling it, hence the low confidence. Hydraulic here
  means the sealed internal liquid volume (no pump, no external line), recorded truthfully
  per the brief; the tendon path is the thread on the stopper. The ABS-M30 splint
  and the Tough PLA 25 mm test cube in the same paper are filament prints but not
  of this mechanism. Task relevance: enclosing rather than pinching suits carrying
  a centrifuge tube, petri dish or reagent bottle under contact disturbance, and the
  everted soft body conforms to a concave bowl.'
provenance:
  query: 3D printed prosthetic hand body-powered
  seed: s201
  source: s2
  worker: s201
  batch: 1
---

# Inverting-everting hydrostat enclosing grip

Organism: Octopoda (octopus arm muscular hydrostat; built in the source as a fluid-filled toroidal membrane).

Structure. A sealed, slightly stretchable tube filled with incompressible liquid and looped back on itself into a torus, sleeved in a diagonal-cross mesh cylinder that stops it bulging, with a friction-held dumbbell stopper inside near the free tip and a thin thread tied to that stopper running out through the base.

Function. Rather than pinching, the soft body turns itself inside-out so the object is enveloped by a closed fluid volume; the reported robotic version enclosed a 25 mm cube and users preferred its adaptable grip over a printed cable hand and a split hook.

Mechanism. Pulling the thread drags the internal stopper toward the base, so the membrane rolls inside-out along its own length and the free end extends and curves around the load. Because the volume is closed, the everted section stays pressurised and stiff with no external pump, and the mesh sets the bend radius; releasing the cable lets the fluid run the membrane back, so opening costs no second actuator.

Scale: organism 51 to 127 mm; proposed brick 45 to 130 mm.

Other print evidence (not FDM):
- flexible mesh housing (two bolted half-cylinders) and friction stopper of the everting hydrostat, Formlabs Flexible 80A resin, Park 2025

References:
- Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal Devices (2025), doi:10.1109/robosoft63089.2025.11020905

Notes. Print scale: shortened the source's 127 mm prosthetic membrane to 45-130 mm so an enclosing tip stays inside a cobot fingertip-to-wrist envelope while keeping the reported ~1 mm mesh clearance. The biological framing is mine: the source names no organism, it says 'soft inverting-everting toroidal hydrostat', and hydrostat is the muscular-hydrostat concept already carded as blk_log_spiral. Overlap: blk_log_spiral (octopus arm, elephant trunk) reaches by tapered spiral bending, this extends by eversion; the card's real contribution is force data - 1.6 N cable tension and 15.8 N pull-out against 30.0 N and 6.9 N for a printed cable hand. No FDM version of the mechanism exists in these sources, the membrane was bought and only the resin housing and stopper were printed, so the open risk is printing a liquid-tight single-wall TPU 95A bladder and pressure-cycling it, hence the low confidence. Hydraulic here means the sealed internal liquid volume (no pump, no external line), recorded truthfully per the brief; the tendon path is the thread on the stopper. The ABS-M30 splint and the Tough PLA 25 mm test cube in the same paper are filament prints but not of this mechanism. Task relevance: enclosing rather than pinching suits carrying a centrifuge tube, petri dish or reagent bottle under contact disturbance, and the everted soft body conforms to a concave bowl.
