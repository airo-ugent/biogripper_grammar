---
id: blk_permeable_mini_sucker_array_patch
name: Permeable mini-sucker array patch
organism: Octopus (Octopoda), sucker cup array; the device part is a permeable adhesive
  skin patch carrying the miniaturised suckers
structure: A thin porous backing sheet raised into an array of miniaturised cup-shaped
  suckers, compared in several geometries, printed in one piece; the backing passes
  fluid and the cups are shallow compliant rims rather than deep wells.
function: Holds a biosignal electrode on skin under varying conditions - including
  wet skin and wound areas - with no glue, without irritation or contamination, and
  comes off effortlessly; reported signals are comparable to commercial electrodes.
mechanism: 'Suction, not adhesive chemistry: the source''s own framing splits underwater
  attachment into pressure-driven (suction) and glue-like (bioadhesive) strategies
  and puts the octopus, tree frog, beetle, leech, snail and gecko designs on the pressure
  side. Many small compliant rims seal on micro-rough skin and share the load, so
  the patch resists shear while each cup stays small enough to conform to curvature;
  porosity keeps sweat from flooding the seal, and peeling breaks the cups one at
  a time, which is why removal is effortless. Different cup geometries were compared
  for adhesion.'
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Stereolithography (SLA resin) 3D printing named as the primary fabrication for these
  bioinspired electrophysiological sensors/patches, El-Atab and Alsharif 2024 (ECS
  meeting abstract), same group as the 2023 EMBC sucker-patch paper, whose abstract
  says only '3D-printed' without naming the process
actuation:
- passive
parameters:
- name: cup_d_mm
  min: 1.5
  max: 6
  unit: mm
  note: proposed; 'miniaturised' with no number in either abstract
- name: cup_height_mm
  min: 1
  max: 3
  unit: mm
  note: proposed
- name: cup_pitch_mm
  min: 3
  max: 10
  unit: mm
  note: proposed; geometry comparison is reported without values
- name: backing_t_mm
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed thin compliant backing
- name: backing_void_frac
  min: 0.05
  max: 0.4
  unit: '-'
  note: permeability is the claim; the source reports no porosity number
- name: patch_d_mm
  min: 20
  max: 40
  unit: mm
  note: proposed pad size for a gripper face
references:
- doi: 10.1109/embc40787.2023.10340373
  arxiv: null
  title: Permeable Skin Patch with Miniaturized Octopus-Like Suckers for Biosignal
    Monitoring
  year: 2023
  resolved: true
- doi: 10.1149/ma2024-01331640mtgabs
  arxiv: null
  title: (Invited) 3D-Printed Bio-Inspired Electrophysiological Sensors
  year: 2024
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.35
status: verified
restricted: false
notes: 'WHY THIS IS HERE: it is the seed''s cleanest statement of adhesion with no
  vacuum source and no glue, and of the one property a cleaning gripper needs from
  a sucker - re-attachable wet adhesion that releases at a peel. ABSTRACT-ONLY for
  both sources; no adhesion pressure (kPa), peel force (N) or cup size is reported
  in either abstract, so every number above is flagged as my proposal. FDM EVIDENCE
  ABSENT and process conflict is the key finding: the 2023 paper says only ''3D-printed'',
  while the 2024 invited abstract from the same group states the fabrication is primarily
  SLA - so the miniaturised cups were made in resin, and an FDM version is an open
  question (a 1.5-6 mm cup with a 0.4 mm nozzle is marginal but the array is printable
  at the coarse end); that is what caps confidence at 0.35. bio_scale_mm 1-10 mm is
  a proposal for the mini sucker cup as the functional unit, not a reported measurement.
  OVERLAP: pad_tread and pad_plain are the library''s friction faces; this is the
  first candidate for a patterned adhesion face that works wet, and it does not duplicate
  either. Application framing per this batch''s brief (skin-patch adhesion paper)
  - organism line names the octopus sucker as the biological model, with the device
  part given.'
provenance:
  query: octopus sucker 3D printed
  seed: c015
  source: openalex
  worker: c015
  batch: 4
---

# Permeable mini-sucker array patch

Organism: Octopus (Octopoda), sucker cup array; the device part is a permeable adhesive skin patch carrying the miniaturised suckers.

Structure. A thin porous backing sheet raised into an array of miniaturised cup-shaped suckers, compared in several geometries, printed in one piece; the backing passes fluid and the cups are shallow compliant rims rather than deep wells.

Function. Holds a biosignal electrode on skin under varying conditions - including wet skin and wound areas - with no glue, without irritation or contamination, and comes off effortlessly; reported signals are comparable to commercial electrodes.

Mechanism. Suction, not adhesive chemistry: the source's own framing splits underwater attachment into pressure-driven (suction) and glue-like (bioadhesive) strategies and puts the octopus, tree frog, beetle, leech, snail and gecko designs on the pressure side. Many small compliant rims seal on micro-rough skin and share the load, so the patch resists shear while each cup stays small enough to conform to curvature; porosity keeps sweat from flooding the seal, and peeling breaks the cups one at a time, which is why removal is effortless. Different cup geometries were compared for adhesion.

Scale: organism 1 to 10 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- Stereolithography (SLA resin) 3D printing named as the primary fabrication for these bioinspired electrophysiological sensors/patches, El-Atab and Alsharif 2024 (ECS meeting abstract), same group as the 2023 EMBC sucker-patch paper, whose abstract says only '3D-printed' without naming the process

References:
- Permeable Skin Patch with Miniaturized Octopus-Like Suckers for Biosignal Monitoring (2023), doi:10.1109/embc40787.2023.10340373
- (Invited) 3D-Printed Bio-Inspired Electrophysiological Sensors (2024), doi:10.1149/ma2024-01331640mtgabs

Notes. WHY THIS IS HERE: it is the seed's cleanest statement of adhesion with no vacuum source and no glue, and of the one property a cleaning gripper needs from a sucker - re-attachable wet adhesion that releases at a peel. ABSTRACT-ONLY for both sources; no adhesion pressure (kPa), peel force (N) or cup size is reported in either abstract, so every number above is flagged as my proposal. FDM EVIDENCE ABSENT and process conflict is the key finding: the 2023 paper says only '3D-printed', while the 2024 invited abstract from the same group states the fabrication is primarily SLA - so the miniaturised cups were made in resin, and an FDM version is an open question (a 1.5-6 mm cup with a 0.4 mm nozzle is marginal but the array is printable at the coarse end); that is what caps confidence at 0.35. bio_scale_mm 1-10 mm is a proposal for the mini sucker cup as the functional unit, not a reported measurement. OVERLAP: pad_tread and pad_plain are the library's friction faces; this is the first candidate for a patterned adhesion face that works wet, and it does not duplicate either. Application framing per this batch's brief (skin-patch adhesion paper) - organism line names the octopus sucker as the biological model, with the device part given.
