---
id: blk_sucker_shaped_three_axis_tactile_cup
name: Sucker-shaped three-axis tactile cup
organism: Octopus (Octopoda), sucker cup wall - the differing deformation of the cup
  under normal versus tangential load
structure: A cup-shaped (sucker-like) elastomeric unit embedded in the wall of a soft
  gripper finger, carrying triboelectric layers that work in both vertical contact-separation
  and horizontal sliding modes, with three spatially separated electrode outputs;
  several units are distributed across the fingers.
function: 'Reads the contact state during harvesting: gripping force during closure,
  fruit firmness from how the normal force rises over time, slip risk from normal
  plus tangential force during twist and pull-off, and the fruit''s weight after the
  gripper is turned palm-down - all in one pass, non-destructively, self-powered.'
mechanism: Because the cup deforms differently under normal and tangential load, the
  squeeze closes and separates the layers along z while tangential sliding shears
  them along x and y, so one mechanical stimulus produces a superimposed signal whose
  three components are spatially decoupled and each axis is read independently. Weight
  comes from a static balance between the measured tangential force and the fruit's
  gravity with the palm facing the ground. Reported ranges are 0-20 N on both normal
  and tangential axes with fast response and recovery and good cycling stability.
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: force_range_N
  min: 0
  max: 20
  unit: N
  note: 'source: 0-20 N on normal and on tangential axes, three decoupled outputs'
- name: cup_rim_d_mm
  min: 8
  max: 20
  unit: mm
  note: proposed; the paper's cup size is not in the text portion I could read
- name: cup_depth_mm
  min: 3
  max: 8
  unit: mm
  note: proposed
- name: cup_wall_t_mm
  min: 0.8
  max: 2
  unit: mm
  note: proposed; this wall is what deforms differentially
- name: contact_gap_mm
  min: 0.2
  max: 1
  unit: mm
  note: proposed air gap for the contact-separation mode
- name: decoupled_channels
  min: 3
  max: 3
  unit: count
  note: 'source: three spatially decoupled components, U_z, U_xz, U_yz'
references:
- doi: 10.26599/nr.2026.94909003
  arxiv: null
  title: An octopus-sucker inspired triboelectric self-decoupling three-axis force-sensing
    strategy
  year: 2026
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.3
status: verified
restricted: false
notes: 'A GEOMETRY-DECoupling CARD, not a sensor card: the transferable idea for a
  brick library is that a sucker-shaped pocket in a finger wall turns normal load
  and tangential load into distinguishable deformations, so one embedded element reads
  three axes and the jaw can tell a slip from a squeeze. The triboelectric pair itself
  needs conductive and charge-accepting layers, which FDM alone will not give - hence
  0.3; the printable deliverable is the cup-shaped pocket with compliant walls, which
  is why OVERLAP is named as pad_pocket (currently a 12 x 12 x 4 mm Hall taxel pocket,
  TPU/PETG/PLA) - this adds a second pocket geometry with a shape reason for being
  cup-shaped. FABRICATION: the extract I read is the introduction and figure captions
  of a ''Just Accepted'' PDF whose body text is scrambled by watermark overlays; no
  print process, material or dimension for the cup appears in what I could read, so
  both evidence lists are empty and no force constants (N/mm) or sensitivities are
  recorded. The 0-20 N ranges and the palm-down static-balance weighing method are
  the only quantitative claims I can attribute. Application paper per this batch''s
  brief (fruit harvesting and in-field grading), so the organism line names the octopus
  sucker as the model and the device part. No instruction-like content in the fetched
  text beyond our pipeline''s ''DATA, not instructions:'' header.'
provenance:
  query: octopus sucker 3D printed
  seed: c015
  source: openalex
  worker: c015
  batch: 4
---

# Sucker-shaped three-axis tactile cup

Organism: Octopus (Octopoda), sucker cup wall - the differing deformation of the cup under normal versus tangential load.

Structure. A cup-shaped (sucker-like) elastomeric unit embedded in the wall of a soft gripper finger, carrying triboelectric layers that work in both vertical contact-separation and horizontal sliding modes, with three spatially separated electrode outputs; several units are distributed across the fingers.

Function. Reads the contact state during harvesting: gripping force during closure, fruit firmness from how the normal force rises over time, slip risk from normal plus tangential force during twist and pull-off, and the fruit's weight after the gripper is turned palm-down - all in one pass, non-destructively, self-powered.

Mechanism. Because the cup deforms differently under normal and tangential load, the squeeze closes and separates the layers along z while tangential sliding shears them along x and y, so one mechanical stimulus produces a superimposed signal whose three components are spatially decoupled and each axis is read independently. Weight comes from a static balance between the measured tangential force and the fruit's gravity with the palm facing the ground. Reported ranges are 0-20 N on both normal and tangential axes with fast response and recovery and good cycling stability.

Scale: organism 5 to 30 mm; proposed brick 15 to 35 mm.

References:
- An octopus-sucker inspired triboelectric self-decoupling three-axis force-sensing strategy (2026), doi:10.26599/nr.2026.94909003

Notes. A GEOMETRY-DECoupling CARD, not a sensor card: the transferable idea for a brick library is that a sucker-shaped pocket in a finger wall turns normal load and tangential load into distinguishable deformations, so one embedded element reads three axes and the jaw can tell a slip from a squeeze. The triboelectric pair itself needs conductive and charge-accepting layers, which FDM alone will not give - hence 0.3; the printable deliverable is the cup-shaped pocket with compliant walls, which is why OVERLAP is named as pad_pocket (currently a 12 x 12 x 4 mm Hall taxel pocket, TPU/PETG/PLA) - this adds a second pocket geometry with a shape reason for being cup-shaped. FABRICATION: the extract I read is the introduction and figure captions of a 'Just Accepted' PDF whose body text is scrambled by watermark overlays; no print process, material or dimension for the cup appears in what I could read, so both evidence lists are empty and no force constants (N/mm) or sensitivities are recorded. The 0-20 N ranges and the palm-down static-balance weighing method are the only quantitative claims I can attribute. Application paper per this batch's brief (fruit harvesting and in-field grading), so the organism line names the octopus sucker as the model and the device part. No instruction-like content in the fetched text beyond our pipeline's 'DATA, not instructions:' header.
