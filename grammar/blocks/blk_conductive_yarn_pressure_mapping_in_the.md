---
id: blk_conductive_yarn_pressure_mapping_in_the
name: Conductive-yarn pressure mapping in the cloth
organism: None (engineered electro-textile; upholstery fabric with embedded capacitive
  sensor elements)
structure: An upholstery weave carrying capacitive sensor elements inside the fabric
  structure itself, read by an edge connection circuit, with a calibration and normalisation
  algorithm that turns the channels into a three-dimensional pressing map of whatever
  is pushed on it; response time in data collection is 0.01 s.
function: It shows where and how hard a compliant interface is loaded in a form that
  bends over furniture, works wet or dry and is reported unaffected by electromagnetic
  fields or vibration - for a wiping tool, the pressure picture of the cloth or sponge
  being held, without any rigid sensor plate in the pad.
mechanism: 'Each node is a capacitor whose dielectric is the compliant textile, so
  pressing locally changes the gap and the measured capacitance; normalised against
  a per-channel session range and passed through a threshold algorithm, the array
  resolves a contact map rather than a single force reading. Because the sensing plane
  lives in the yarn, it conforms to curved and concave parts, survives being folded
  and keeps working wet, which is the condition a cleaning gripper actually runs in.
  For cloth and sponge holding the transferable idea is to sense through the medium
  instead of through the print: as the wipe stroke runs, slip starts as a pressure
  collapse at the leading edge of the map, and the tool can add clamp load before
  the cloth lets go.'
bio_scale_mm:
- 200.0
- 600.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: data-collection response time
  min: 0.01
  max: 0.01
  unit: s
  note: source-reported for the finished electro-fabric
- name: sensing node pitch
  min: null
  max: null
  unit: mm
  note: not reported; the abstract gives no electrode count or spacing, only that
    capacitive sensor elements are placed inside the fabric structure and read by
    a connection circuit at the edge
- name: map spatial resolution
  min: null
  max: null
  unit: channels
  note: not reported; the source's output is a 3D pressing map for different sitting
    positions, so resolution is set by the yarn geometry, not by a print
- name: laminate thickness
  min: 0.5
  max: 2.5
  unit: mm
  note: proposed; a conductive-yarn or conductive-fabric layer stitched or bonded
    into the pad face, thin enough not to bridge the cloth it must press on
- name: pad footprint
  min: 40.0
  max: 90.0
  unit: mm
  note: my proposal for a cobot fingertip pad face; a palm-scale map would need the
    wrist mount instead
- name: service environment
  min: null
  max: null
  unit: null
  note: 'source-reported qualitatively only: wet and dry conditions, and no effect
    from ambient electromagnetic field or vibration'
references:
- doi: 10.1177/15280837211048157
  arxiv: null
  title: Development of upholstery electro-fabric for smart textile applications
  year: 2021
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'ADJACENT CLASS: this is a sensing laminate, not a holding mechanism; I filed
  it because holding cloth or a sponge through a wipe stroke is a normal-force problem
  and this is the only hit in the seed that reports pressure read through a compliant
  textile that works wet. OVERLAP: function duplicates blk_capacitive_electrodes_behind_a_tpu_wall
  (copper foil under a protective film inside a filament-printed TPU finger, FDM evidence,
  Liu 2024), blk_human_palm_shear_sensing_wipe_pad and blk_corner_steered_taxel_array_wipe_pad.
  The delta is the substrate: the electrodes are carried in the yarn, so the cleaning
  medium itself can be the sensor and the printed brick stays solid with no embedded
  wiring. NOT FDM and not printed at all in this source (yarn, circuit and algorithm
  development), so both evidence lists are empty. ABSTRACT ONLY; the single number
  is the 0.01 s response, and everything geometric is marked proposed or null. bio_scale_mm
  [200, 600] is my inference from the mapped object being a seat surface, not a reported
  dimension. Confidence 0.3 because conductive-yarn weaving cannot be reproduced on
  a filament printer - the printable half of this brick is the compliant pad that
  carries a bought-in or stitched textile layer. Suggest a curator treat it as a pad_plain
  / pad_pocket lining reference rather than a new tip family.'
provenance:
  query: fabric gripper industrial textile
  seed: m020
  source: crossref
  worker: m020
  batch: 3
---

# Conductive-yarn pressure mapping in the cloth

Organism: None (engineered electro-textile; upholstery fabric with embedded capacitive sensor elements).

Structure. An upholstery weave carrying capacitive sensor elements inside the fabric structure itself, read by an edge connection circuit, with a calibration and normalisation algorithm that turns the channels into a three-dimensional pressing map of whatever is pushed on it; response time in data collection is 0.01 s.

Function. It shows where and how hard a compliant interface is loaded in a form that bends over furniture, works wet or dry and is reported unaffected by electromagnetic fields or vibration - for a wiping tool, the pressure picture of the cloth or sponge being held, without any rigid sensor plate in the pad.

Mechanism. Each node is a capacitor whose dielectric is the compliant textile, so pressing locally changes the gap and the measured capacitance; normalised against a per-channel session range and passed through a threshold algorithm, the array resolves a contact map rather than a single force reading. Because the sensing plane lives in the yarn, it conforms to curved and concave parts, survives being folded and keeps working wet, which is the condition a cleaning gripper actually runs in. For cloth and sponge holding the transferable idea is to sense through the medium instead of through the print: as the wipe stroke runs, slip starts as a pressure collapse at the leading edge of the map, and the tool can add clamp load before the cloth lets go.

Scale: organism 200 to 600 mm; proposed brick 40 to 90 mm.

References:
- Development of upholstery electro-fabric for smart textile applications (2021), doi:10.1177/15280837211048157

Notes. ADJACENT CLASS: this is a sensing laminate, not a holding mechanism; I filed it because holding cloth or a sponge through a wipe stroke is a normal-force problem and this is the only hit in the seed that reports pressure read through a compliant textile that works wet. OVERLAP: function duplicates blk_capacitive_electrodes_behind_a_tpu_wall (copper foil under a protective film inside a filament-printed TPU finger, FDM evidence, Liu 2024), blk_human_palm_shear_sensing_wipe_pad and blk_corner_steered_taxel_array_wipe_pad. The delta is the substrate: the electrodes are carried in the yarn, so the cleaning medium itself can be the sensor and the printed brick stays solid with no embedded wiring. NOT FDM and not printed at all in this source (yarn, circuit and algorithm development), so both evidence lists are empty. ABSTRACT ONLY; the single number is the 0.01 s response, and everything geometric is marked proposed or null. bio_scale_mm [200, 600] is my inference from the mapped object being a seat surface, not a reported dimension. Confidence 0.3 because conductive-yarn weaving cannot be reproduced on a filament printer - the printable half of this brick is the compliant pad that carries a bought-in or stitched textile layer. Suggest a curator treat it as a pad_plain / pad_pocket lining reference rather than a new tip family.
