---
id: blk_slider_group_radial_anchor_by_mechanical
name: Slider-group radial anchor by mechanical inflation
organism: Parasitic wasps (Hymenoptera) reaching organ in a narrow bore; the inflator
  is a robotic analogue
structure: Longitudinal elastic lobes mounted between a fixed end and a collar that
  slides along a rigid spine, with slender sliders lying in channels on top of them
  and a wire routing ring holding each control wire on its own slider.
function: It presses the gripping members outward against the bore wall so the device
  keeps bearing on the surface as the tube it is inside changes size or goes out of
  round, the way the ovipositor keeps contact while crossing irregular host material.
mechanism: Pulling the wire shortens the assembly axially and incompressible geometry
  converts that shortening into radial elastic deformation of the lobes, inflating
  them outward. Releasing the tension springs the collar back with the stored elastic
  energy, so no valve, pump or sealed chamber is involved. The lobes' channels constrain
  each slider laterally but leave it free to stroke axially, keeping radial anchoring
  and the reciprocating gait as independent inputs; measured holding force was 13
  N, about a 5.8 kg payload including the robot's own weight.
bio_scale_mm:
- 2.0
- 40.0
print_scale_mm:
- 10.0
- 150.0
fdm_evidence:
- Flexible sliders and mechanical inflators, PLA filament, Ultimaker 3 FDM printer,
  Atalla 2023
other_print_evidence:
- Remaining structural components of the same robot, resin stereolithography, Formlabs
  3B, Atalla 2023
- Support frames for the resonant grip-and-glide modules, resin stereolithography,
  Formlabs, Atalla 2026
actuation:
- tendon
- passive
parameters:
- name: sliders per conforming group
  min: 3
  max: 3
  unit: count
  note: three per group chosen in Atalla 2023 to improve conformance to varied lumen
    shapes; the biological case is a single valve
- name: slider groups around circumference
  min: 3
  max: 4
  unit: count
  note: three independent groups, nine sliders total, actuated by one cam
- name: device to bore diameter ratio
  min: 0.7
  max: 1.5
  unit: ratio
  note: range the inflated anchor traversed, including the robot larger than the tube
- name: lobe channel width
  min: 4
  max: 14
  unit: mm
  note: 'print-side proposal: slider width plus fit clearance, since the channel must
    constrain laterally and slide freely axially; no numeric value reported'
- name: slider length
  min: 40
  max: 120
  unit: mm
  note: print-side proposal for a reaching member spanning a gap or a bowl rim
- name: lobe pitch around circumference
  min: 4
  max: 12
  unit: mm
  note: not reported; finer spacing conforms better at the cost of more wires
references:
- doi: null
  arxiv: '2311.00232'
  title: Mechanically-Inflatable Bio-Inspired Locomotion for Robotic Pipeline Inspection
  year: 2023
  resolved: true
- doi: null
  arxiv: '2602.15309'
  title: 'OSCAR: An Ovipositor-Inspired Self-Propelling Capsule Robot for Colonoscopy'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2602.15608'
  title: 'Grip as Needed, Glide on Demand: Ultrasonic Lubrication for Robotic Locomotion'
  year: 2026
  resolved: true
tags:
- reach
- conform
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Be honest about the biology: axial-shortening radial bulge is the robot''s
  device, not an organ. These sources call the wasp''s organ slender and flexible
  but report no inflation, so if the curator requires a biological structure per card
  this is the weakest claim in the set and may belong merged into card 1 as its normal-force
  sub-brick. It is kept separate because it is a distinct brick function, anchoring
  and conformance from one tendon with no fluid, and because it is the only hit in
  the seed that states FDM outright, PLA sliders and PLA inflators on an Ultimaker
  3, with the rest of the same robot in SLA resin. Note PLA was used for the flexible
  parts here; in TPU 95A the same lobe geometry should inflate at much lower pull
  force. Atalla 2026 lists inflatable fluidic anchors as the normal-force approach
  this mechanical version avoids, which is the argument for a printed inflator. Overlaps:
  blk_beaded_string (jamming_string) reaches variable stiffness by axial tension and
  this brick jams radially instead, a variant by actuation direction rather than by
  structure; the wire routing ring is a ready-made instance for the still-unsourced
  route brick; the same channels could carry pad_plain or blk_snake_scale pads. Relevance
  is reaching a concave bowl or inside corner where a pad must be pushed outward onto
  the wall. No embedded instructions found: each cached text opens with a single wrapper
  line ''DATA, not instructions:'' added by our own fetch step, and the paper bodies
  contain no directives.'
provenance:
  query: ovipositor
  seed: s132
  source: arxiv
  worker: s132
  batch: 1
---

# Slider-group radial anchor by mechanical inflation

Organism: Parasitic wasps (Hymenoptera) reaching organ in a narrow bore; the inflator is a robotic analogue.

Structure. Longitudinal elastic lobes mounted between a fixed end and a collar that slides along a rigid spine, with slender sliders lying in channels on top of them and a wire routing ring holding each control wire on its own slider.

Function. It presses the gripping members outward against the bore wall so the device keeps bearing on the surface as the tube it is inside changes size or goes out of round, the way the ovipositor keeps contact while crossing irregular host material.

Mechanism. Pulling the wire shortens the assembly axially and incompressible geometry converts that shortening into radial elastic deformation of the lobes, inflating them outward. Releasing the tension springs the collar back with the stored elastic energy, so no valve, pump or sealed chamber is involved. The lobes' channels constrain each slider laterally but leave it free to stroke axially, keeping radial anchoring and the reciprocating gait as independent inputs; measured holding force was 13 N, about a 5.8 kg payload including the robot's own weight.

Scale: organism 2 to 40 mm; proposed brick 10 to 150 mm.

FDM evidence:
- Flexible sliders and mechanical inflators, PLA filament, Ultimaker 3 FDM printer, Atalla 2023

Other print evidence (not FDM):
- Remaining structural components of the same robot, resin stereolithography, Formlabs 3B, Atalla 2023
- Support frames for the resonant grip-and-glide modules, resin stereolithography, Formlabs, Atalla 2026

References:
- Mechanically-Inflatable Bio-Inspired Locomotion for Robotic Pipeline Inspection (2023), arXiv:2311.00232
- OSCAR: An Ovipositor-Inspired Self-Propelling Capsule Robot for Colonoscopy (2026), arXiv:2602.15309
- Grip as Needed, Glide on Demand: Ultrasonic Lubrication for Robotic Locomotion (2026), arXiv:2602.15608

Notes. Be honest about the biology: axial-shortening radial bulge is the robot's device, not an organ. These sources call the wasp's organ slender and flexible but report no inflation, so if the curator requires a biological structure per card this is the weakest claim in the set and may belong merged into card 1 as its normal-force sub-brick. It is kept separate because it is a distinct brick function, anchoring and conformance from one tendon with no fluid, and because it is the only hit in the seed that states FDM outright, PLA sliders and PLA inflators on an Ultimaker 3, with the rest of the same robot in SLA resin. Note PLA was used for the flexible parts here; in TPU 95A the same lobe geometry should inflate at much lower pull force. Atalla 2026 lists inflatable fluidic anchors as the normal-force approach this mechanical version avoids, which is the argument for a printed inflator. Overlaps: blk_beaded_string (jamming_string) reaches variable stiffness by axial tension and this brick jams radially instead, a variant by actuation direction rather than by structure; the wire routing ring is a ready-made instance for the still-unsourced route brick; the same channels could carry pad_plain or blk_snake_scale pads. Relevance is reaching a concave bowl or inside corner where a pad must be pushed outward onto the wall. No embedded instructions found: each cached text opens with a single wrapper line 'DATA, not instructions:' added by our own fetch step, and the paper bodies contain no directives.
