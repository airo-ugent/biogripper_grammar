---
id: blk_drag_strung_single_root_bristle_field
name: Drag-strung single-root bristle field
organism: None reported (FDM hair-printing technique; the form it copies is a mammalian
  fur / setal field, one root per hair)
structure: 'A bristle whose whole length is one free-standing strand fixed at only
  one end: the nozzle lays a root on the printed body, then travels away while metering
  a fraction of the normal extrusion, so the molten thread is drawn out and solidifies
  in air and parts from the nozzle at the reversal. Many such strands, printed in
  a slow spiral of rising start points, make a fur-like field whose tips are later
  trimmed and heat-shaped.'
function: 'A soft, large-envelope contact face: it sweeps loose particles and feels
  a surface over an area far bigger than a pad of the same force, and it enters a
  gap and bends rather than jamming. For the gripper this is the way to grow a bristle
  field directly out of a printed fingertip instead of inserting fibres.'
mechanism: 'Strand diameter is set by the draw-speed to extrusion ratio, not by the
  nozzle, which is why strands near 0.08 mm are reachable on a commodity machine.
  Because a cantilever''s stiffness scales with the fourth power of diameter, the
  extrusion fraction alone spans a floppy whisker to a springy bristle on one setup.
  Field density, not strand fineness, is the binding constraint: the hot end and its
  heater block must clear every finished hair, which caps how close roots can sit.'
bio_scale_mm:
- 30.0
- 200.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- single strands and hair bundles made by deliberately exploiting FDM stringing, on
  a low-cost commodity filament printer, Laput 2015
- curved hairs drawn from a central pillar with metered extrusion, ABS (Zortrax Pure
  White), Takahashi 2019
- thread and strand structures obtained by raising the extruder above the layer and
  controlling the extruded amount, classified into six structural categories, Takahashi
  2017
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: strand diameter
  min: 0.08
  max: 0.4
  unit: mm
  note: 0.08 mm with Gcode drag control (Laput); about the 0.4 mm nozzle orifice for
    ordinary bridged/drawn hair
- name: hair length
  min: 30
  max: 100
  unit: mm
  note: 'source lineage: ''a few cm'' for the drooloop ring hairs, 75-100 mm for the
    pappus hairs'
- name: extrusion fraction while drawing
  min: 0.1
  max: 1.2
  unit: x nominal
  note: less extrusion gives a finer hair and a weaker root; 1.2x at the root is what
    bonded them
- name: draw speed
  min: 300
  max: 750
  unit: mm/min
  note: with the fraction above, this pair is the bristle-stiffness knob
- name: root fixity
  min: null
  max: null
  unit: null
  note: 'single-end (drag-strung) vs two-end (bridged): single-end needs hot-end clearance,
    two-end needs a cutting step'
- name: clearance angle to bed
  min: null
  max: 32
  unit: deg
  note: contact-avoidance limit between a finished hair and the heater block; also
    the reason vertical hairs are hard
- name: hub climb per hair
  min: 0.015
  max: null
  unit: mm
  note: per-hair Z offset so repeated roots do not overlap at the start point
- name: post-process
  min: null
  max: null
  unit: null
  note: tip trimming with blade/scissors and heat-forming with a hair dryer or heat
    gun; drag-strung hair needs no cutting, bridged hair does
references:
- doi: 10.1145/2807442.2807484
  arxiv: null
  title: 3D Printed Hair
  year: 2015
  resolved: true
- doi: 10.3756/artsci.18.87
  arxiv: null
  title: 3D Printed Dandelion Cotton using a Printing Technique of Fused Deposition
    Modeling
  year: 2019
  resolved: true
- doi: 10.1145/3025453.3025933
  arxiv: null
  title: Expressive Fused Deposition Modeling by Controlling Extruder Height and Extrusion
    Amount
  year: 2017
  resolved: true
tags:
- brush
- wipe
- clean
- conform
- reach
confidence: 0.6
status: merged
restricted: false
notes: 'OVERLAP: this is the process recipe behind pad_bristle''s existing ''Tapered
  rooted hair-bristle array'', ''Long-span bridged brush tuft'' and ''Artificial bristle
  contact whisker''; it is a fabrication primitive, not a new animal mechanism, and
  its value is the numeric knobs (0.08-0.4 mm strand, 0.1-1.2x extrusion, 32 deg clearance).
  Only abstracts for Laput 2015 and Takahashi 2017 - their numbers come from Takahashi
  2019''s comparison table of FDM hair methods, which I read in full. bio_scale_mm
  is the printed strand/hair-field span from those sources; no organism is measured.
  DOUBT: all evidence is PLA/ABS; the class asks for TPU and TPU is exactly the filament
  whose stringing is least controllable (our own blk_honey_bee_glossa_setal_brush
  already notes TPU 95A hairs had to be scaled up ''so they print without stringing''),
  so treat the fine end of the range as unproven in TPU. The same two papers also
  land in hits/p006.json and hits/p009.json, so the curator may receive duplicate
  cards from sibling seeds.'
provenance:
  query: 3D printed hair fused deposition modeling
  seed: p016
  source: openalex
  worker: p016
  batch: 3
---

# Drag-strung single-root bristle field

Organism: None reported (FDM hair-printing technique; the form it copies is a mammalian fur / setal field, one root per hair).

Structure. A bristle whose whole length is one free-standing strand fixed at only one end: the nozzle lays a root on the printed body, then travels away while metering a fraction of the normal extrusion, so the molten thread is drawn out and solidifies in air and parts from the nozzle at the reversal. Many such strands, printed in a slow spiral of rising start points, make a fur-like field whose tips are later trimmed and heat-shaped.

Function. A soft, large-envelope contact face: it sweeps loose particles and feels a surface over an area far bigger than a pad of the same force, and it enters a gap and bends rather than jamming. For the gripper this is the way to grow a bristle field directly out of a printed fingertip instead of inserting fibres.

Mechanism. Strand diameter is set by the draw-speed to extrusion ratio, not by the nozzle, which is why strands near 0.08 mm are reachable on a commodity machine. Because a cantilever's stiffness scales with the fourth power of diameter, the extrusion fraction alone spans a floppy whisker to a springy bristle on one setup. Field density, not strand fineness, is the binding constraint: the hot end and its heater block must clear every finished hair, which caps how close roots can sit.

Scale: organism 30 to 200 mm; proposed brick 15 to 40 mm.

FDM evidence:
- single strands and hair bundles made by deliberately exploiting FDM stringing, on a low-cost commodity filament printer, Laput 2015
- curved hairs drawn from a central pillar with metered extrusion, ABS (Zortrax Pure White), Takahashi 2019
- thread and strand structures obtained by raising the extruder above the layer and controlling the extruded amount, classified into six structural categories, Takahashi 2017

References:
- 3D Printed Hair (2015), doi:10.1145/2807442.2807484
- 3D Printed Dandelion Cotton using a Printing Technique of Fused Deposition Modeling (2019), doi:10.3756/artsci.18.87
- Expressive Fused Deposition Modeling by Controlling Extruder Height and Extrusion Amount (2017), doi:10.1145/3025453.3025933

Notes. OVERLAP: this is the process recipe behind pad_bristle's existing 'Tapered rooted hair-bristle array', 'Long-span bridged brush tuft' and 'Artificial bristle contact whisker'; it is a fabrication primitive, not a new animal mechanism, and its value is the numeric knobs (0.08-0.4 mm strand, 0.1-1.2x extrusion, 32 deg clearance). Only abstracts for Laput 2015 and Takahashi 2017 - their numbers come from Takahashi 2019's comparison table of FDM hair methods, which I read in full. bio_scale_mm is the printed strand/hair-field span from those sources; no organism is measured. DOUBT: all evidence is PLA/ABS; the class asks for TPU and TPU is exactly the filament whose stringing is least controllable (our own blk_honey_bee_glossa_setal_brush already notes TPU 95A hairs had to be scaled up 'so they print without stringing'), so treat the fine end of the range as unproven in TPU. The same two papers also land in hits/p006.json and hits/p009.json, so the curator may receive duplicate cards from sibling seeds.
