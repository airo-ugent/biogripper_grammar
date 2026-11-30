---
id: blk_tactile_slip_sensing_cloth_holding_pad
name: Tactile slip-sensing cloth-holding pad
organism: None reported (vision-based tactile fingertips reading cloth edge pose and
  contact marks)
structure: An elastomer grip skin over an imager that holds the cloth pad and simultaneously
  images its own contact surface, so edge pose, part identity and slip all come off
  the face that is already doing the holding.
function: Tells the controller whether it holds a free edge or a doubled interior,
  which way that edge runs, and when the media has started to slip, so a wiping pad
  can be slid and renewed in the grip without losing track of its corners.
mechanism: 'Cloth is thin, self-occluding and nearly featureless in depth images,
  so perception has to move into the grasp: the reported numbers are 96% accuracy
  separating edge, corner, interior region and failed grasp, sub-millimetre edge localisation
  and 4.5 deg orientation error, from real plus synthetic tactile images. That classification
  supervises an edge-grasp affordance and then an edge pose estimate that drives the
  slide, closing the loop the benchmark identifies as the hard part of tracing. Printable
  content is the housing, optics aperture and skin mould; the sensing itself needs
  transparent elastomer and illumination, which is why confidence is capped.'
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: edge localisation error
  min: null
  max: 1
  unit: mm
  note: reported as sub-millimetre; the only bound the source gives
- name: edge orientation error
  min: 4.5
  max: 4.5
  unit: deg
  note: PE-Net estimate from tactile images
- name: cloth part classification accuracy
  min: 0.96
  max: 0.96
  unit: fraction
  note: edge, corner, interior, grasp failure, four classes
- name: grip skin thickness over sensor
  min: 0.5
  max: 3
  unit: mm
  note: 'proposed, not in source: thin enough to resolve marks, thick enough to hold
    cloth'
- name: tactile image resolution for cloth marks
  min: null
  max: null
  unit: px
  note: not stated for cloth in what I read; synthetic-image generator used instead
    of measurement
references:
- doi: null
  arxiv: '2212.05108'
  title: Visuotactile Affordances for Cloth Manipulation with Local Control
  year: 2022
  resolved: true
- doi: null
  arxiv: '2603.10609'
  title: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via
    Single Robotic Arm
  year: 2026
  resolved: true
- doi: null
  arxiv: '2206.02881'
  title: Mesh-based Dynamics with Occlusion Reasoning for Cloth Manipulation
  year: 2022
  resolved: true
tags:
- grasp
- wipe
- clean
- conform
confidence: 0.35
status: verified
restricted: false
notes: Overlap with blk_corner_steered_taxel_array_wipe_pad, blk_human_palm_shear_sensing_wipe_pad
  and the pad_pocket family (Hall taxel pocket), and with blk_pivoting_sheet_clamp_grid_for_draping
  for holding. Low confidence because only the shell, lens holder and skin mould are
  FDM-able; the elastomer, mirror and LED path are not printed in TPU, PETG or PLA,
  and no source states a filament process. bio_scale_mm 15-30 mm estimated from typical
  vision-based tactile pads; the abstracts give no dimensions.
provenance:
  query: cloth unfolding
  seed: m026
  source: arxiv
  worker: m026
  batch: 3
---

# Tactile slip-sensing cloth-holding pad

Organism: None reported (vision-based tactile fingertips reading cloth edge pose and contact marks).

Structure. An elastomer grip skin over an imager that holds the cloth pad and simultaneously images its own contact surface, so edge pose, part identity and slip all come off the face that is already doing the holding.

Function. Tells the controller whether it holds a free edge or a doubled interior, which way that edge runs, and when the media has started to slip, so a wiping pad can be slid and renewed in the grip without losing track of its corners.

Mechanism. Cloth is thin, self-occluding and nearly featureless in depth images, so perception has to move into the grasp: the reported numbers are 96% accuracy separating edge, corner, interior region and failed grasp, sub-millimetre edge localisation and 4.5 deg orientation error, from real plus synthetic tactile images. That classification supervises an edge-grasp affordance and then an edge pose estimate that drives the slide, closing the loop the benchmark identifies as the hard part of tracing. Printable content is the housing, optics aperture and skin mould; the sensing itself needs transparent elastomer and illumination, which is why confidence is capped.

Scale: organism 15 to 30 mm; proposed brick 30 to 60 mm.

References:
- Visuotactile Affordances for Cloth Manipulation with Local Control (2022), arXiv:2212.05108
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609
- Mesh-based Dynamics with Occlusion Reasoning for Cloth Manipulation (2022), arXiv:2206.02881

Notes. Overlap with blk_corner_steered_taxel_array_wipe_pad, blk_human_palm_shear_sensing_wipe_pad and the pad_pocket family (Hall taxel pocket), and with blk_pivoting_sheet_clamp_grid_for_draping for holding. Low confidence because only the shell, lens holder and skin mould are FDM-able; the elastomer, mirror and LED path are not printed in TPU, PETG or PLA, and no source states a filament process. bio_scale_mm 15-30 mm estimated from typical vision-based tactile pads; the abstracts give no dimensions.
