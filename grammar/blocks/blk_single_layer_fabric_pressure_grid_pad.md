---
id: blk_single_layer_fabric_pressure_grid_pad
name: Single-layer fabric pressure grid pad liner
organism: None reported (machine-embroidered piezoresistive textile sensors for clothing;
  no organism - the pad-face analogue is the pressure field of a human fingertip,
  which these sources do not cite)
structure: One thin piezoresistive textile - carbon-polyester woven mesh (Sefar Carbotex
  03-205CF, 225 um thick, 0.85 g/m2, conductive only across the weft) or a conductive-polymer-coated
  nylon-spandex knit (EeonTex LTT-SLPA 60 kOhm, 0.38 mm, 163 g/m2) - with conductive
  thread electrodes embroidered on both faces, in a zig-zag pattern at 45 degrees
  to warp and weft, crossing in a 6-by-4 matrix.
function: The authors built it to record where and how hard something presses, for
  protective clothing and posture monitoring. Read as a gripper brick it reports whether
  a wiping pad actually pinches the cloth over its whole face or only at two points,
  and warns when the clamped area shrinks just before the cloth slips out mid-stroke.
mechanism: Load presses more thread-to-fabric asperities into contact, so local resistance
  falls with pressure; the reported exception is the elastic knit, whose resistance
  rises with load because the yarns stretch apart rather than closing up. Crossing
  points address the cell in two wires, so a large face needs far fewer conductive
  paths than one wire per taxel. Keeping it to a single piezoresistive layer instead
  of the usual three-layer sandwich removes the physical drift between layers that
  the authors report, and holds the whole face under half a millimetre so it still
  conforms to a curved surface and does not stiffen the pad it is buried in.
bio_scale_mm:
- 25.0
- 300.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: piezoresistive layer thickness
  min: 0.225
  max: 0.38
  unit: mm
  note: reported for Carbotex 03-205CF and EeonTex LTT-SLPA; this is the thickness
    budget a sensed wiping face must leave
- name: electrode line width
  min: 25
  max: 25
  unit: mm
  note: reported, Briedis 2026
- name: electrode line length
  min: 173
  max: 257
  unit: mm
  note: vertical 25 x 173 mm, horizontal 25 x 257 mm in a 300 x 200 mm frame, Briedis
    2026
- name: stitch angle to warp and weft
  min: 45
  max: 45
  unit: degrees
  note: chosen so the conductive thread cannot penetrate between yarns and short,
    Briedis 2026
- name: sensing crossings
  min: 66
  max: 66
  unit: count
  note: 6 vertical x 4 horizontal electrode lines, Briedis 2026
- name: thread resistance
  min: 30
  max: 100
  unit: ohm/m
  note: Thermotech N-30 multifilament steel yarn 30 ohm/m; Madeira HC12 below 100
    ohm/m, Briedis 2026
- name: working pressure range
  min: 0
  max: 100
  unit: kPa
  note: upper range reported for stitched single-layer textile sensors, Choudhry 2023;
    covers the contact pressures of a cloth-pressing pad
- name: hysteresis
  min: 0.44
  max: 0.94
  unit: normalised
  note: 0.44-0.94 for the woven Carbotex and 0.83-0.94 for the elastic knit across
    load cycling, Briedis 2026; treat as a slip-trend signal, not a force reading
references:
- doi: 10.3389/fsens.2026.1800053
  arxiv: null
  title: Thin single-layer textile-based matrix-type pressure sensor for protective
    clothing
  year: 2026
  resolved: true
- doi: 10.1002/adem.202201736
  arxiv: null
  title: Fabrication and Characterization of Single‐Layer Textile‐Based Flexible Pressure
    Sensors for Smart Wearable Electronics Applications
  year: 2023
  resolved: true
tags:
- wipe
- conform
- grasp
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Not a holding mechanism by itself: it reads the cloth interface rather than
  gripping it, and I include it because the single-layer construction plus the 0.225-0.38
  mm thickness budget is the constraint a sensed wiping face must obey. FDM confidence
  is deliberately low - the sensing element is embroidered, not printed, so the printable
  part of the brick is only the TPU frame, recess and wire routing that hosts the
  fabric, optionally an open grid so cloth pressure reaches it. Both print-evidence
  lists empty (machine embroidery, no printing claim). Overlap: ''Sensor sandwich
  pocket in printed fingertip'', ''Conductive-gel tactile pocket in TPU finger'',
  ''Sensorised soft fingertip dome'', ''Fully printed tactile fingertip sensor'',
  ''Human palm shear-sensing wipe pad'', ''Corner-steered taxel-array wipe pad'',
  ''Printed open-grid pad on porous fabric'' and the pad_pocket family; the new content
  is the measured textile thickness, hysteresis and sensitivity values, and the finding
  that a knit responds with rising and a woven with falling resistance, which decides
  which side of the pad it can be bonded to. Choudhry 2023 is cited only from its
  abstract (contact-area piezoresistance up to 100 kPa); Briedis 2026 was read in
  full.'
provenance:
  query: gripper design textile single layer pinch
  seed: m007
  source: s2
  worker: m007
  batch: 3
---

# Single-layer fabric pressure grid pad liner

Organism: None reported (machine-embroidered piezoresistive textile sensors for clothing; no organism - the pad-face analogue is the pressure field of a human fingertip, which these sources do not cite).

Structure. One thin piezoresistive textile - carbon-polyester woven mesh (Sefar Carbotex 03-205CF, 225 um thick, 0.85 g/m2, conductive only across the weft) or a conductive-polymer-coated nylon-spandex knit (EeonTex LTT-SLPA 60 kOhm, 0.38 mm, 163 g/m2) - with conductive thread electrodes embroidered on both faces, in a zig-zag pattern at 45 degrees to warp and weft, crossing in a 6-by-4 matrix.

Function. The authors built it to record where and how hard something presses, for protective clothing and posture monitoring. Read as a gripper brick it reports whether a wiping pad actually pinches the cloth over its whole face or only at two points, and warns when the clamped area shrinks just before the cloth slips out mid-stroke.

Mechanism. Load presses more thread-to-fabric asperities into contact, so local resistance falls with pressure; the reported exception is the elastic knit, whose resistance rises with load because the yarns stretch apart rather than closing up. Crossing points address the cell in two wires, so a large face needs far fewer conductive paths than one wire per taxel. Keeping it to a single piezoresistive layer instead of the usual three-layer sandwich removes the physical drift between layers that the authors report, and holds the whole face under half a millimetre so it still conforms to a curved surface and does not stiffen the pad it is buried in.

Scale: organism 25 to 300 mm; proposed brick 40 to 100 mm.

References:
- Thin single-layer textile-based matrix-type pressure sensor for protective clothing (2026), doi:10.3389/fsens.2026.1800053
- Fabrication and Characterization of Single‐Layer Textile‐Based Flexible Pressure Sensors for Smart Wearable Electronics Applications (2023), doi:10.1002/adem.202201736

Notes. Not a holding mechanism by itself: it reads the cloth interface rather than gripping it, and I include it because the single-layer construction plus the 0.225-0.38 mm thickness budget is the constraint a sensed wiping face must obey. FDM confidence is deliberately low - the sensing element is embroidered, not printed, so the printable part of the brick is only the TPU frame, recess and wire routing that hosts the fabric, optionally an open grid so cloth pressure reaches it. Both print-evidence lists empty (machine embroidery, no printing claim). Overlap: 'Sensor sandwich pocket in printed fingertip', 'Conductive-gel tactile pocket in TPU finger', 'Sensorised soft fingertip dome', 'Fully printed tactile fingertip sensor', 'Human palm shear-sensing wipe pad', 'Corner-steered taxel-array wipe pad', 'Printed open-grid pad on porous fabric' and the pad_pocket family; the new content is the measured textile thickness, hysteresis and sensitivity values, and the finding that a knit responds with rising and a woven with falling resistance, which decides which side of the pad it can be bonded to. Choudhry 2023 is cited only from its abstract (contact-area piezoresistance up to 100 kPa); Briedis 2026 was read in full.
