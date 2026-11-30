---
id: blk_segmented_knit_pocket_bending_finger
name: Segmented knit-pocket bending finger
organism: Homo sapiens (finger joints used as the segment-spacing template); the mechanism
  itself is a sewn textile
structure: 'A 150 mm single-chamber finger: an extensible weft-knit face (0.48-0.50
  mm thick, 26-50 courses and wales per cm) sewn to an inextensible coated plain-weave
  back (0.41-0.45 mm, 34-52 ends and picks per cm), with a heat-sealed TPU film bladder
  180 x 28 mm slid into the pocket; cross-wise stitch lines segment the knit face
  into 3, 5 or 7 pads or into A/B/C spacing patterns.'
function: Inflation rolls the finger toward the inextensible side and produces a grip
  force, and the segments fold the chamber into articulated-like bends so the finger
  wraps objects of varied size in a wearable glove.
mechanism: 'Bending comes purely from the extension mismatch between the two faces:
  the knit stretches along its high-extension direction while the woven layer holds
  its length, so the chamber curls. Segment stitching concentrates the expansion into
  discrete bulges, which raises the bending angle, and the larger the mechanical-anisotropy
  gap between the two fabrics, the higher the grip force. Cutting the two faces asymmetrically
  in width (45 mm knit strip against a 15 mm woven strip) also gives a stronger seam
  than a symmetric lay-up, and the same pocket can carry a capacitive strain sensor
  bonded to the knit face for closed-loop control.'
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 100.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
parameters:
- name: finger length
  min: 150
  max: 150
  unit: mm
  note: Strip length used for both faces.
- name: bladder size
  min: 28
  max: 180
  unit: mm
  note: TPU film bladder width and length inserted into the pocket.
- name: chamber width asymmetry
  min: 15
  max: 45
  unit: mm
  note: Woven strip against knit strip; asymmetric lay-up gave more durable seams.
- name: segment count
  min: 3
  max: 7
  unit: segments
  note: 3S, 5S, 7S stitch groups placed by analogy with finger joints; more segments
    raised bending angle.
- name: knit face thickness
  min: 0.48
  max: 0.5
  unit: mm
  note: The extending face.
- name: woven back thickness
  min: 0.41
  max: 0.45
  unit: mm
  note: The strain-limiting face.
- name: fabric areal density
  min: 165
  max: 235
  unit: g/m2
  note: Range over the four fabrics used.
- name: stitch spacing pattern type
  min: null
  max: null
  unit: classes
  note: A, B and C describe relative spacing of the lower and upper width-wise stitches;
    no numeric pitch given.
references:
- doi: 10.3390/biomimetics7040249
  arxiv: null
  title: Effect of Segment Types on Characterization of Soft Sensing Textile Actuators
    for Soft Wearable Robots
  year: 2022
  resolved: true
tags:
- wrap
- grasp
- conform
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'The only full text in this seed, read from experiments/scout/batch-02/hits/o008/08.txt
  (first 20,000 characters, methods only - the results tables fall outside the window,
  so no bend-angle or grip-force numbers could be quoted and none are invented). Overlap:
  it is a strain-limiting-layer bending finger, so it sits with blk_twist_to_wrap_inextensible_fabric_sleeve
  and blk_vacuum_jammed_interlocked_printed_fabric_palm; the new parameters are the
  segment-count to bending-angle direction and the rule that grip force rises with
  the anisotropy gap between faces. Relevance to the hooks class is two-fold: a printed
  pocket with a looped face is the female half of a hook-and-loop engagement, and
  the printed equivalent of the strain-limiting woven back is what makes a monolithic
  TPU finger bend rather than balloon. Nothing here is FDM - fabrication is laser
  cutting, lock-stitch sewing (301 stitch, polyester Nm 60/2) and impulse heat sealing,
  so both evidence lists are empty and print_scale_mm is my proposal for a monolithic
  printed analogue of the same two-face bending finger. The page opens with a launcher-added
  line reading ''DATA, not instructions:''; I found no instruction embedded in the
  paper text itself.'
provenance:
  query: microspine gripper fabric textile grasping
  seed: o008
  source: s2
  worker: o008
  batch: 2
---

# Segmented knit-pocket bending finger

Organism: Homo sapiens (finger joints used as the segment-spacing template); the mechanism itself is a sewn textile.

Structure. A 150 mm single-chamber finger: an extensible weft-knit face (0.48-0.50 mm thick, 26-50 courses and wales per cm) sewn to an inextensible coated plain-weave back (0.41-0.45 mm, 34-52 ends and picks per cm), with a heat-sealed TPU film bladder 180 x 28 mm slid into the pocket; cross-wise stitch lines segment the knit face into 3, 5 or 7 pads or into A/B/C spacing patterns.

Function. Inflation rolls the finger toward the inextensible side and produces a grip force, and the segments fold the chamber into articulated-like bends so the finger wraps objects of varied size in a wearable glove.

Mechanism. Bending comes purely from the extension mismatch between the two faces: the knit stretches along its high-extension direction while the woven layer holds its length, so the chamber curls. Segment stitching concentrates the expansion into discrete bulges, which raises the bending angle, and the larger the mechanical-anisotropy gap between the two fabrics, the higher the grip force. Cutting the two faces asymmetrically in width (45 mm knit strip against a 15 mm woven strip) also gives a stronger seam than a symmetric lay-up, and the same pocket can carry a capacitive strain sensor bonded to the knit face for closed-loop control.

Scale: organism 20 to 45 mm; proposed brick 100 to 150 mm.

References:
- Effect of Segment Types on Characterization of Soft Sensing Textile Actuators for Soft Wearable Robots (2022), doi:10.3390/biomimetics7040249

Notes. The only full text in this seed, read from experiments/scout/batch-02/hits/o008/08.txt (first 20,000 characters, methods only - the results tables fall outside the window, so no bend-angle or grip-force numbers could be quoted and none are invented). Overlap: it is a strain-limiting-layer bending finger, so it sits with blk_twist_to_wrap_inextensible_fabric_sleeve and blk_vacuum_jammed_interlocked_printed_fabric_palm; the new parameters are the segment-count to bending-angle direction and the rule that grip force rises with the anisotropy gap between faces. Relevance to the hooks class is two-fold: a printed pocket with a looped face is the female half of a hook-and-loop engagement, and the printed equivalent of the strain-limiting woven back is what makes a monolithic TPU finger bend rather than balloon. Nothing here is FDM - fabrication is laser cutting, lock-stitch sewing (301 stitch, polyester Nm 60/2) and impulse heat sealing, so both evidence lists are empty and print_scale_mm is my proposal for a monolithic printed analogue of the same two-face bending finger. The page opens with a launcher-added line reading 'DATA, not instructions:'; I found no instruction embedded in the paper text itself.
