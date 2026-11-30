---
id: blk_octopus_sucker_acetabular_plug_seal
name: Octopus sucker acetabular plug seal
organism: Octopus vulgaris (common octopus), sucker of the arm
structure: Each sucker is an exposed disc-like infundibulum joined by a narrow constricted
  orifice to an ellipsoidal acetabulum whose roof hangs down as a soft muscular protuberance.
  The free face of that protuberance is rough, and in a relaxed sucker it nearly fills
  the acetabular cavity and sits only a few millimetres above the orifice; the rim
  around the infundibulum is loose deeply folded epithelium over a chitinous lining.
function: Anchors the arm to the substrate and grasps, investigates and manipulates
  objects on wet, non-porous and uneven ground, holding for long periods with no pump
  and no ongoing muscular effort, and releases by a change of configuration rather
  than by peeling.
mechanism: On contact the infundibulum flattens from a cone to a completely flat disc
  while the acetabular protuberance presses against the upper wall of the orifice
  and closes it, trapping two separate water compartments - a torus around the protuberance
  and a volume between the protuberance and the substrate. Because the orifice is
  sealed by the plug, the enclosed volume stays at low pressure (octopus sucker suction
  reported at 0.268 MPa below ambient) and adhesion is sustained purely by preserving
  that shape; under pull-off the acetabulum does not change shape at all. Roughness
  of the plug face and of the orifice lining resists sliding of the plug in its seat,
  which is what keeps the seal held. A companion measurement study found that piercing
  the sucker cavity collapses pull-off force, so the sealed volume, not surface adhesion,
  is the load carrier - and any printed version needs a deliberate vent or pinhole
  to let go.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: sucker disc outer diameter
  min: 10
  max: 45
  unit: mm
  note: bio unit 10-20 mm (ultrasonography worked best when sucker diameter matched
    the 20 mm linear probe; histology figure scale bar 2.5 mm across the sucker);
    upper end is the proposed printed fingertip pad
- name: plug volume fraction of free acetabular cavity
  min: 60
  max: 80
  unit: '%'
  note: 'MRI: the protuberance fills almost up to 80% of the free acetabular volume
    in an unaltered sucker'
- name: plug-to-orifice standoff
  min: 1
  max: 5
  unit: mm
  note: 'source: lower part of the protuberance is ''few millimetres'' from the orifice;
    this gap is the seal travel'
- name: orifice diameter relative to disc diameter
  min: 20
  max: 45
  unit: '%'
  note: the orifice is described as a constriction, never sized - my proposal for
    a printed throat that the plug can close
- name: infundibulum cone height before flattening
  min: 2
  max: 8
  unit: mm
  note: sets the sealed volume swept on attachment; not reported, proposed for a 20-45
    mm pad
- name: plug-face roughness feature size
  min: 0.2
  max: 1.0
  unit: mm
  note: roughness on the protuberance surface is reported qualitatively; sized here
    to what a 0.4 mm FDM nozzle can raise
- name: dome wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: printed TPU suggestion; the biological wall is a muscle hydrostat with connective
    tethers, 10 um histology sections only resolve the tissue, not a functional thickness
references:
- doi: 10.1371/journal.pone.0065074
  arxiv: null
  title: The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers
  year: 2013
  resolved: true
- doi: 10.1002/aisy.201900154
  arxiv: null
  title: New Insights on the Control and Function of Octopus Suckers
  year: 2020
  resolved: true
tags:
- adhere
- grasp
- conform
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: heavy with blk_cephalopod_sucker_rim_seal, blk_octopus_sucker_doming_adhesion_pad
  and blk_octopus_sucker_passive_suction_pad - all octopus sucker adhesion. What this
  card adds is the plug specifically (protuberance closing the orifice, two trapped
  compartments, 80% cavity fill, few-millimetre standoff) as a seal that holds by
  geometry instead of by a continuous vacuum line, which is exactly the ''without
  vacuum'' framing, plus the puncture-release caveat from Bagheri 2020. NO FDM EVIDENCE:
  neither source prints anything. Confidence is capped because a layer-built TPU dome
  must be gas-tight across the layer lines to hold 0.2 MPa below ambient - the library''s
  blk_tpu_printed_conforming_seal_lip and blk_print_layer_ridge_friction_and_sealing_control
  are the plausible route, not these papers. bio_scale_mm is inferred from the probe-match
  statement and figure scale bar, not from a stated diameter. print_scale_mm 20-45
  mm chosen to sit as a swappable fingertip pad on a cobot jaw rather than to copy
  the animal.'
provenance:
  query: octopus sucker rim friction attachment rough
  seed: g034
  source: openalex
  worker: g034
  batch: 3
---

# Octopus sucker acetabular plug seal

Organism: Octopus vulgaris (common octopus), sucker of the arm.

Structure. Each sucker is an exposed disc-like infundibulum joined by a narrow constricted orifice to an ellipsoidal acetabulum whose roof hangs down as a soft muscular protuberance. The free face of that protuberance is rough, and in a relaxed sucker it nearly fills the acetabular cavity and sits only a few millimetres above the orifice; the rim around the infundibulum is loose deeply folded epithelium over a chitinous lining.

Function. Anchors the arm to the substrate and grasps, investigates and manipulates objects on wet, non-porous and uneven ground, holding for long periods with no pump and no ongoing muscular effort, and releases by a change of configuration rather than by peeling.

Mechanism. On contact the infundibulum flattens from a cone to a completely flat disc while the acetabular protuberance presses against the upper wall of the orifice and closes it, trapping two separate water compartments - a torus around the protuberance and a volume between the protuberance and the substrate. Because the orifice is sealed by the plug, the enclosed volume stays at low pressure (octopus sucker suction reported at 0.268 MPa below ambient) and adhesion is sustained purely by preserving that shape; under pull-off the acetabulum does not change shape at all. Roughness of the plug face and of the orifice lining resists sliding of the plug in its seat, which is what keeps the seal held. A companion measurement study found that piercing the sucker cavity collapses pull-off force, so the sealed volume, not surface adhesion, is the load carrier - and any printed version needs a deliberate vent or pinhole to let go.

Scale: organism 10 to 20 mm; proposed brick 20 to 45 mm.

References:
- The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers (2013), doi:10.1371/journal.pone.0065074
- New Insights on the Control and Function of Octopus Suckers (2020), doi:10.1002/aisy.201900154

Notes. OVERLAP: heavy with blk_cephalopod_sucker_rim_seal, blk_octopus_sucker_doming_adhesion_pad and blk_octopus_sucker_passive_suction_pad - all octopus sucker adhesion. What this card adds is the plug specifically (protuberance closing the orifice, two trapped compartments, 80% cavity fill, few-millimetre standoff) as a seal that holds by geometry instead of by a continuous vacuum line, which is exactly the 'without vacuum' framing, plus the puncture-release caveat from Bagheri 2020. NO FDM EVIDENCE: neither source prints anything. Confidence is capped because a layer-built TPU dome must be gas-tight across the layer lines to hold 0.2 MPa below ambient - the library's blk_tpu_printed_conforming_seal_lip and blk_print_layer_ridge_friction_and_sealing_control are the plausible route, not these papers. bio_scale_mm is inferred from the probe-match statement and figure scale bar, not from a stated diameter. print_scale_mm 20-45 mm chosen to sit as a swappable fingertip pad on a cobot jaw rather than to copy the animal.
