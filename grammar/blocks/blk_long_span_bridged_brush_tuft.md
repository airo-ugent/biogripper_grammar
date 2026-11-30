---
id: blk_long_span_bridged_brush_tuft
name: Long-span bridged brush tuft
organism: Apoidea (bees) scopa - tuft of long parallel hairs carrying loose dry particles
structure: A field of straight, near-uniform-section filaments held between two end
  blocks over their full length. After one end block is broken away as a post-processing
  step, each filament stands as a long free bristle clamped only at its root end,
  giving a brush rather than a mat.
function: A scopa gathers and holds a load of loose dry particles, pressing them into
  the tuft and releasing them later; the bristles keep the load suspended clear of
  the body. For a gripper the same geometry is a brush head that both sweeps and holds
  a granular or paste medium between its bristles.
mechanism: Filament extruded between two supports with nothing beneath it cools and
  solidifies in mid-air, so the bristle is one continuous uniform section rather than
  a stack of deposited layers. Straightness comes from laying the bead at a rate and
  temperature where it sets before sagging, so bridging quality is a print-condition
  property, not a geometry property. The two supports are sacrificial, which means
  bristle length is set by the span to be broken out and not by layer height.
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence:
- Paintbrush with 55 mm bristles (aspect ratio ~137) printed as one body with a removable
  end support, Raise3D N2 Plus FDM, 0.4 mm nozzle, 0.15 mm layer height, PLA, Johnston
  & Sharma 2021
- 30 mm-diameter free-standing fibre blocks bridged at 0.5-0.8 mm horizontal pitch
  and 0.15-0.6 mm vertical pitch, PLA, Johnston & Sharma 2021
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle length (span between supports)
  min: 30
  max: 55
  unit: mm
  note: 55 mm demonstrated on the paintbrush; 30 mm in the test samples
- name: bristle diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: implied by 55 mm length at aspect ratio 137, i.e. the nozzle bead
- name: horizontal bristle pitch
  min: 0.5
  max: 0.8
  unit: mm
  note: densest stable field printed was 0.5 mm
- name: vertical bristle-row pitch
  min: 0.3
  max: 0.6
  unit: mm
  note: 0.15 mm fuses rows into a solid block
- name: extruder travel rate during bridging
  min: 800
  max: 3200
  unit: mm/min
  note: three samples deliberately varied head speed at fixed pitch
- name: layer-to-layer angle offset
  min: 30
  max: 90
  unit: deg
  note: used to stagger rows; the source measured no effect of this angle on its performance
    metric, so treat it as a packing knob
- name: tuft thickness (depth of bristle field)
  min: 25.4
  max: 25.4
  unit: mm
  note: sample depth in the source; scale down for a fingertip pad
- name: sacrificial end support
  min: 0.4
  max: 1.2
  unit: mm
  note: one support must survive printing and then break away cleanly; the source
    states removal as post-processing only, so the break geometry is an open design
    item for a template
references:
- doi: 10.1016/j.addma.2021.101984
  arxiv: '2101.05114'
  title: Additive Manufacturing of Fibrous Sound Absorbers
  year: 2021
  resolved: true
tags:
- brush
- capture
- clean
- wipe
confidence: 0.65
status: merged
restricted: false
notes: 'Second card from the same source because bridging and extrude-and-pull produce
  structurally different bristles (uniform section held in tension vs tapered root-clamped
  hair) and a template should be able to choose between them. Direct FDM evidence
  of a working 55 mm brush is the most gripper-relevant result in this seed''s hit
  list. Overlaps pad_bristle and is also the obvious candidate for a media-handling
  brick (tuft holding loose abrasive or paste). Doubts: PLA only, so a compliant TPU
  bridged bristle field is unproven in this source; and the source never describes
  how the end support was made breakable, which is the riskiest unknown for a printed
  brush.'
provenance:
  query: 3D printed hair
  seed: s090
  source: arxiv
  worker: s090
  batch: 1
---

# Long-span bridged brush tuft

Organism: Apoidea (bees) scopa - tuft of long parallel hairs carrying loose dry particles.

Structure. A field of straight, near-uniform-section filaments held between two end blocks over their full length. After one end block is broken away as a post-processing step, each filament stands as a long free bristle clamped only at its root end, giving a brush rather than a mat.

Function. A scopa gathers and holds a load of loose dry particles, pressing them into the tuft and releasing them later; the bristles keep the load suspended clear of the body. For a gripper the same geometry is a brush head that both sweeps and holds a granular or paste medium between its bristles.

Mechanism. Filament extruded between two supports with nothing beneath it cools and solidifies in mid-air, so the bristle is one continuous uniform section rather than a stack of deposited layers. Straightness comes from laying the bead at a rate and temperature where it sets before sagging, so bridging quality is a print-condition property, not a geometry property. The two supports are sacrificial, which means bristle length is set by the span to be broken out and not by layer height.

Scale: organism 3 to 15 mm; proposed brick 30 to 70 mm.

FDM evidence:
- Paintbrush with 55 mm bristles (aspect ratio ~137) printed as one body with a removable end support, Raise3D N2 Plus FDM, 0.4 mm nozzle, 0.15 mm layer height, PLA, Johnston & Sharma 2021
- 30 mm-diameter free-standing fibre blocks bridged at 0.5-0.8 mm horizontal pitch and 0.15-0.6 mm vertical pitch, PLA, Johnston & Sharma 2021

References:
- Additive Manufacturing of Fibrous Sound Absorbers (2021), doi:10.1016/j.addma.2021.101984

Notes. Second card from the same source because bridging and extrude-and-pull produce structurally different bristles (uniform section held in tension vs tapered root-clamped hair) and a template should be able to choose between them. Direct FDM evidence of a working 55 mm brush is the most gripper-relevant result in this seed's hit list. Overlaps pad_bristle and is also the obvious candidate for a media-handling brick (tuft holding loose abrasive or paste). Doubts: PLA only, so a compliant TPU bridged bristle field is unproven in this source; and the source never describes how the end support was made breakable, which is the riskiest unknown for a printed brush.
