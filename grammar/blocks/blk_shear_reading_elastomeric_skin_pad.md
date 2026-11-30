---
id: blk_shear_reading_elastomeric_skin_pad
name: Shear-reading elastomeric skin pad
organism: Homo sapiens (glabrous fingertip skin over the finger pulp)
structure: A thin ridged epidermis is bonded to a soft viscoelastic pulp, so tangential
  drag at the contact displaces and buckles the skin over the core and the embedded
  receptors read that strain field. The robotic copies are an elastomer membrane over
  a cavity, with a marker pattern on its inner face and a camera or photodiode grid
  looking at it.
function: Gives the animal the tangential signal that says when a held sheet is about
  to slip and where its edge lies. In the gripper the same skin reports cloth edge
  position and orientation, distinguishes edge from corner, fold, all-fabric and no-fabric,
  and detects slip while the fabric is dragged through the grasp.
mechanism: The membrane is compliant in shear but supported behind, so pulling cloth
  across it moves the markers and turns the imprinted cloth edge into a bright/dark
  boundary that can be reduced to a centroid and a piecewise-linear border line. Shear
  from marker motion is a proxy for friction force, and a proportional controller
  holds the edge at a fixed height in the field while the opposing jaw pulls fabric
  through the grip. A multi-layer grasp deforms the skin earlier in the closing stroke,
  so a short image sequence also separates folds from true edges.
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 35.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Elastomeric sensing membrane with an internal marker pattern for GelSight-type fingertip
  pads, forming process not stated in the text read, Sunil et al. 2022
- DIGIT-type elastomeric pad skins on both finger faces of the Touch G.O.G. gripper,
  forming process not stated, Lee et al. 2026
- Cast silicone plus heat-formed TPU outer skin over a printed backing, Proesmans
  & wyffels 2023
actuation:
- passive
- host_jaw
parameters:
- name: membrane thickness
  min: 1
  max: 4
  unit: mm
  note: design range; thick enough to survive a rubbing stroke, thin enough to shear
    under cloth drag
- name: membrane hardness
  min: 10
  max: 40
  unit: Shore 00
  note: design range for a printed or cast TPU/silicone equivalent
- name: marker pitch
  min: 1
  max: 3
  unit: mm
  note: dot spacing that sets edge-localisation resolution; the source achieves sub-millimetre
    edge position
- name: marker dot diameter
  min: 0.3
  max: 1
  unit: mm
  note: design range
- name: cavity depth behind membrane
  min: 3
  max: 10
  unit: mm
  note: space for the optics or electronics; keep the whole pad slanted and thin at
    the leading edge
- name: pad footprint width
  min: 20
  max: 40
  unit: mm
  note: source sensorised area is ~38 mm
- name: pad surface curvature radius
  min: 0
  max: 60
  unit: mm
  note: flat for a tile, convex for a pipe or bowl interior; 0 means flat
- name: edge-orientation error budget
  min: 4.5
  max: 10
  unit: deg
  note: 4.5 deg reported for the printed DIGIT system; sets how coarse the pad may
    be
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
  arxiv: '2306.05902'
  title: Augmenting Off-the-Shelf Grippers with Tactile Sensing
  year: 2023
  resolved: true
- doi: null
  arxiv: '2209.13042'
  title: Self-Supervised Visuo-Tactile Pretraining to Locate and Follow Garment Features
  year: 2022
  resolved: true
tags:
- wipe
- conform
- grasp
- capture
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: pad_plain and pad_pocket (this is a skin over a sensing cavity, i.e.
  a pad_pocket variant), and the batch''s conforming-pad seeds s049 (human fingertip
  pulp mechanics), s050 (fingerprint ridges) and s057 (primate friction-ridged skin),
  which should supply the primary biology; none of this seed''s hits is biological,
  so the pulp/skin framing rests on the sources'' own words ''human dexterity'' and
  ''human-inspired sliding''. Doubt: no hit here reports an FDM-printed elastomer
  membrane, all skins are cast or unstated, so the printed TPU skin is a proposal,
  not evidence; the one printed skin layer in the seed (heat-formed Bemis TPU sheet)
  is on card 1.'
provenance:
  query: cloth edge tactile
  seed: s184
  source: arxiv
  worker: s184
  batch: 1
---

# Shear-reading elastomeric skin pad

Organism: Homo sapiens (glabrous fingertip skin over the finger pulp).

Structure. A thin ridged epidermis is bonded to a soft viscoelastic pulp, so tangential drag at the contact displaces and buckles the skin over the core and the embedded receptors read that strain field. The robotic copies are an elastomer membrane over a cavity, with a marker pattern on its inner face and a camera or photodiode grid looking at it.

Function. Gives the animal the tangential signal that says when a held sheet is about to slip and where its edge lies. In the gripper the same skin reports cloth edge position and orientation, distinguishes edge from corner, fold, all-fabric and no-fabric, and detects slip while the fabric is dragged through the grasp.

Mechanism. The membrane is compliant in shear but supported behind, so pulling cloth across it moves the markers and turns the imprinted cloth edge into a bright/dark boundary that can be reduced to a centroid and a piecewise-linear border line. Shear from marker motion is a proxy for friction force, and a proportional controller holds the edge at a fixed height in the field while the opposing jaw pulls fabric through the grip. A multi-layer grasp deforms the skin earlier in the closing stroke, so a short image sequence also separates folds from true edges.

Scale: organism 12 to 25 mm; proposed brick 35 to 60 mm.

Other print evidence (not FDM):
- Elastomeric sensing membrane with an internal marker pattern for GelSight-type fingertip pads, forming process not stated in the text read, Sunil et al. 2022
- DIGIT-type elastomeric pad skins on both finger faces of the Touch G.O.G. gripper, forming process not stated, Lee et al. 2026
- Cast silicone plus heat-formed TPU outer skin over a printed backing, Proesmans & wyffels 2023

References:
- Visuotactile Affordances for Cloth Manipulation with Local Control (2022), arXiv:2212.05108
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609
- Augmenting Off-the-Shelf Grippers with Tactile Sensing (2023), arXiv:2306.05902
- Self-Supervised Visuo-Tactile Pretraining to Locate and Follow Garment Features (2022), arXiv:2209.13042

Notes. Overlap: pad_plain and pad_pocket (this is a skin over a sensing cavity, i.e. a pad_pocket variant), and the batch's conforming-pad seeds s049 (human fingertip pulp mechanics), s050 (fingerprint ridges) and s057 (primate friction-ridged skin), which should supply the primary biology; none of this seed's hits is biological, so the pulp/skin framing rests on the sources' own words 'human dexterity' and 'human-inspired sliding'. Doubt: no hit here reports an FDM-printed elastomer membrane, all skins are cast or unstated, so the printed TPU skin is a proposal, not evidence; the one printed skin layer in the seed (heat-formed Bemis TPU sheet) is on card 1.
