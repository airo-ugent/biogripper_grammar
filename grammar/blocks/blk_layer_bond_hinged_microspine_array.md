---
id: blk_layer_bond_hinged_microspine_array
name: Layer-bond hinged microspine array
organism: Lepidoptera larvae (caterpillar proleg spine fields) and Blattodea (cockroach
  tarsal spines); hinged-microspine analogue
structure: Short spines printed in one pass out of the same pad they stand on, rooted
  along the fused layer plane so that the interlayer interface becomes the hinge line
  and the intended failure plane.
function: Bites into cloth, foam, pile and crusted soil when the finger pulls, and
  folds flat or sheds when the load reverses, so a wiping stroke holds the medium
  while lifting off does not snag or drag it.
mechanism: Out-of-plane load is transferred across the layer bond, whose strength
  the process parameters set directly (nozzle temperature, feed rate, layer height
  and raster angle), so hinge stiffness and breakaway load are tuned by print settings
  instead of by a second elastomer or a moulded joint. Along the raster the same spine
  is much stronger than across it, which is what makes the response directional; SEM
  work in the same study shows voids and insufficient fusion at that interface, i.e.
  the hinge is a controlled defect.
bio_scale_mm:
- 1.0
- 12.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- PLA specimens printed by fused filament fabrication in which interlayer bonding
  between adjacent surfaces is shown to be governed substantially by feed rate and
  nozzle temperature, and failure is traced to voids, poor adhesion and insufficient
  fusion at layer contacts, Gajjar 2024 (bonding characterisation; no spine array
  printed in this hit set)
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: spine height
  min: 1
  max: 5
  unit: mm
  note: proposed; set by how deep a pile or gap the tip must enter, not from source
- name: spine pitch
  min: 1
  max: 4
  unit: mm
  note: proposed; must exceed line width so adjacent spines do not fuse
- name: layer-plane orientation to spine axis
  min: 0
  max: 90
  unit: deg
  note: 0 deg puts the layer bond in the hinge line; the mechanism's main dial
- name: raster angle
  min: 0
  max: 90
  unit: deg
  note: Gajjar 2024 report a 40 percent strength change from 90 deg to 0 deg, i.e.
    directional spine strength
- name: layer height
  min: 0.2
  max: 0.4
  unit: mm
  note: Gajjar 2024 range; thicker layers give a coarser, more compliant hinge
- name: nozzle temperature
  min: 200
  max: 220
  unit: degC
  note: higher fusion strengthens the hinge and raises breakaway load, Gajjar 2024
- name: feed rate
  min: 40
  max: 60
  unit: mm/s
  note: lower feed improved interlayer bonding, Gajjar 2024
references:
- doi: 10.1007/s40964-024-00704-y
  arxiv: null
  title: Effects of key process parameters on tensile properties and interlayer bonding
    behavior of 3D printed PLA using fused filament fabrication
  year: 2024
  resolved: true
tags:
- adhere
- grasp
- lock
- reach
confidence: 0.45
status: rejected
restricted: false
notes: 'Overlap: direct sibling of blk_hinged_microspine_array_in_soft_pad and its
  pad_microspine family (blk_independently_sprung_hook_cassette, blk_squirrel_claw_asperity_hook_lock),
  and of the cloth-and-sponge holding bricks; the new content is only the manufacturing
  insight that in FFF the layer bond is a free, tunable hinge, so a hinged spine may
  need no spring and no second material. Honesty flag, and the reason confidence is
  low: no source in this hit set printed spines, hooks or a breakaway array at all,
  so the fdm_evidence entry is the interlayer-bonding study that supplies the hinge
  physics, not a print of the mechanism. The biological hinge itself is asserted by
  analogy to caterpillar and cockroach spine fields and is not source-reported here;
  bio_scale_mm [1,12] (spine-bearing pod to tarsal segment) is my estimate. Also note
  the counter-risk from the same paper: the weak z direction that makes a good hinge
  also caps hair and spine aspect ratio, which is why the fuzzy-skin card is also
  kept at low confidence.'
provenance:
  query: fused filament printed micropillar friction surface
  seed: g010
  source: s2
  worker: g010
  batch: 3
---

# Layer-bond hinged microspine array

Organism: Lepidoptera larvae (caterpillar proleg spine fields) and Blattodea (cockroach tarsal spines); hinged-microspine analogue.

Structure. Short spines printed in one pass out of the same pad they stand on, rooted along the fused layer plane so that the interlayer interface becomes the hinge line and the intended failure plane.

Function. Bites into cloth, foam, pile and crusted soil when the finger pulls, and folds flat or sheds when the load reverses, so a wiping stroke holds the medium while lifting off does not snag or drag it.

Mechanism. Out-of-plane load is transferred across the layer bond, whose strength the process parameters set directly (nozzle temperature, feed rate, layer height and raster angle), so hinge stiffness and breakaway load are tuned by print settings instead of by a second elastomer or a moulded joint. Along the raster the same spine is much stronger than across it, which is what makes the response directional; SEM work in the same study shows voids and insufficient fusion at that interface, i.e. the hinge is a controlled defect.

Scale: organism 1 to 12 mm; proposed brick 20 to 60 mm.

FDM evidence:
- PLA specimens printed by fused filament fabrication in which interlayer bonding between adjacent surfaces is shown to be governed substantially by feed rate and nozzle temperature, and failure is traced to voids, poor adhesion and insufficient fusion at layer contacts, Gajjar 2024 (bonding characterisation; no spine array printed in this hit set)

References:
- Effects of key process parameters on tensile properties and interlayer bonding behavior of 3D printed PLA using fused filament fabrication (2024), doi:10.1007/s40964-024-00704-y

Notes. Overlap: direct sibling of blk_hinged_microspine_array_in_soft_pad and its pad_microspine family (blk_independently_sprung_hook_cassette, blk_squirrel_claw_asperity_hook_lock), and of the cloth-and-sponge holding bricks; the new content is only the manufacturing insight that in FFF the layer bond is a free, tunable hinge, so a hinged spine may need no spring and no second material. Honesty flag, and the reason confidence is low: no source in this hit set printed spines, hooks or a breakaway array at all, so the fdm_evidence entry is the interlayer-bonding study that supplies the hinge physics, not a print of the mechanism. The biological hinge itself is asserted by analogy to caterpillar and cockroach spine fields and is not source-reported here; bio_scale_mm [1,12] (spine-bearing pod to tarsal segment) is my estimate. Also note the counter-risk from the same paper: the weak z direction that makes a good hinge also caps hair and spine aspect ratio, which is why the fuzzy-skin card is also kept at low confidence.
