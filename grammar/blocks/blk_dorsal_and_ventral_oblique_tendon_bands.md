---
id: blk_dorsal_and_ventral_oblique_tendon_bands
name: Dorsal and ventral oblique tendon bands
organism: Loxodonta africana (African elephant) trunk muscle groups
structure: In the biological trunk the deep and superficial oblique layers run on
  the ventral side and the longitudinal muscles dorsally, and together these groups
  are more than half of trunk volume. ELEANOR keeps exactly that layout as six full-length
  tendons laid out symmetrically about the sagittal plane - obliques ventral, longitudinal
  dorsal - all anchored on the distal plate and pulled from motors on a fixed base
  frame.
function: Those few muscle groups let an elephant steer the organ, bend it up or down,
  twist it out of plane, and curl its distal half around a load. With six inputs the
  robot gets planar downward bending, planar upward bending, and non-planar bending
  from a single unilateral oblique pull, which is enough for whole-body grasping.
mechanism: Symmetric activation of a tendon set gives in-plane curvature while asymmetric
  activation of the two handed oblique layers couples bend to twist, so out-of-plane
  posture falls out of geometry rather than from fine segment-by-segment control.
  Opposite-handed oblique coupling means two geometric numbers sweep a large posture
  library, which is the low-dimensional control claim in the dual-helicity paper.
  Pretension that shortens the body about 7 percent keeps every cord taut so left
  and right commands stay matched; the same antagonism is reproduced with three cables
  (one dorsal, two ventral) in the spiralling robot and three contracting fibres in
  the shape-space-graph model.
bio_scale_mm:
- 130.0
- 1700.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Six full-length Kevlar tendons routed through the lattice cells of an 850 mm tapered
  continuum trunk, Elastic DL160A resin body with silicone-sleeved cords, Naselli,
  Nardin, Joe et al. 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: tendon_count
  min: 3
  max: 6
  unit: count
  note: 6 in ELEANOR; 3 in the spiralling manipulator; 3 artificial muscle fibres
    in the shape-space-graph robot
- name: tendon_layers
  min: 2
  max: 3
  unit: layers
  note: dorsal longitudinal versus ventral superficial and deep oblique, i.e. two
    ventral radii and one dorsal
- name: oblique_handedness
  min: null
  max: null
  unit: '-'
  note: two opposite-handed oblique layers; varying their two geometric couplings
    alone generates a broad posture library (arXiv 2609.18050). Absolute offsets from
    the neutral axis are not reported
- name: axial_precompression
  min: 3
  max: 7
  unit: '% of length'
  note: pretension set at the starting pose to avoid slack tendons and keep left/right
    symmetric
- name: dedicated_tendon_channels
  min: 0
  max: 0
  unit: count
  note: 'none needed: cords run straight through open lattice cells, and structural
    damping absorbs stick-slip wear'
- name: cord_construction
  min: null
  max: null
  unit: null
  note: Kevlar fibre cord inside a silicone tube; for an FDM brick the tube can be
    replaced by printed guide loops at the split nodes
- name: tendon_anchor
  min: null
  max: null
  unit: null
  note: every tendon spans the full length and terminates on the distal plate; actuators
    stay on the fixed base frame
references:
- doi: null
  arxiv: '2607.07622'
  title: 'Continuous and large-scale: ELEANOR, the soft architected arm inspired by
    the elephant trunk'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2609.18050'
  title: 'Geometric Shortcuts for Complex Trunk Postures: Dual-Helicity Coupling Enables
    Low-Dimensional Control'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2504.01507'
  title: 'Grasping by Spiraling: Reproducing Elephant Movements with Rigid-Soft Robot
    Synergy'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2510.03547'
  title: 'Shape-Space Graphs: Fast and Collision-Free Path Planning for Soft Robots'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2607.11018'
  title: Whole-Body Semantic-to-Actuation Grounding of Elephant-Inspired Soft-Trunk
    Motion via Lightweight Flow Matching
  year: 2026
  resolved: true
tags:
- wrap
- grasp
- reach
confidence: 0.82
status: verified
restricted: false
notes: 'OVERLAP: the route brick (family tendon, biology intersegmental muscle bands)
  already carries generic tendon routing, and dxl_joint and flexure carry single-plane
  bending. This card''s addition is the layered dorsal/ventral antagonism with two
  ventral radii, stated as a printable layout: 3-6 cords, 2-3 layers, zero printed
  channels, and 7 percent global precompression as an assembly parameter. The dual-helicity
  paper (2609.18050) is abstract-only for me - no text_file - so the two-g parameterisation
  is quoted from its abstract and its prototype geometry is unknown; do not trust
  it as a measured value. 2607.11018 is a control paper: it is here only as evidence
  that one tendon-channel set reproduces a 16-class bending/curling/extension/retraction
  repertoire; its Table I numeric channel counts were stripped by the fetcher, so
  no number from it is used. SCALES: bio pair is the inferred distal trunk width (~130
  mm, from ELEANOR''s 90 x 65 mm distal section at the stated 0.5 rescale) to trunk
  length ~1700 mm; print pair is a two- or three-segment tendon finger blank, my choice,
  not a printed dimension from the source. FDM: none reported.'
provenance:
  query: elephant trunk robot
  seed: s004
  source: arxiv
  worker: s004
  batch: 1
---

# Dorsal and ventral oblique tendon bands

Organism: Loxodonta africana (African elephant) trunk muscle groups.

Structure. In the biological trunk the deep and superficial oblique layers run on the ventral side and the longitudinal muscles dorsally, and together these groups are more than half of trunk volume. ELEANOR keeps exactly that layout as six full-length tendons laid out symmetrically about the sagittal plane - obliques ventral, longitudinal dorsal - all anchored on the distal plate and pulled from motors on a fixed base frame.

Function. Those few muscle groups let an elephant steer the organ, bend it up or down, twist it out of plane, and curl its distal half around a load. With six inputs the robot gets planar downward bending, planar upward bending, and non-planar bending from a single unilateral oblique pull, which is enough for whole-body grasping.

Mechanism. Symmetric activation of a tendon set gives in-plane curvature while asymmetric activation of the two handed oblique layers couples bend to twist, so out-of-plane posture falls out of geometry rather than from fine segment-by-segment control. Opposite-handed oblique coupling means two geometric numbers sweep a large posture library, which is the low-dimensional control claim in the dual-helicity paper. Pretension that shortens the body about 7 percent keeps every cord taut so left and right commands stay matched; the same antagonism is reproduced with three cables (one dorsal, two ventral) in the spiralling robot and three contracting fibres in the shape-space-graph model.

Scale: organism 130 to 1700 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- Six full-length Kevlar tendons routed through the lattice cells of an 850 mm tapered continuum trunk, Elastic DL160A resin body with silicone-sleeved cords, Naselli, Nardin, Joe et al. 2026

References:
- Continuous and large-scale: ELEANOR, the soft architected arm inspired by the elephant trunk (2026), arXiv:2607.07622
- Geometric Shortcuts for Complex Trunk Postures: Dual-Helicity Coupling Enables Low-Dimensional Control (2026), arXiv:2609.18050
- Grasping by Spiraling: Reproducing Elephant Movements with Rigid-Soft Robot Synergy (2025), arXiv:2504.01507
- Shape-Space Graphs: Fast and Collision-Free Path Planning for Soft Robots (2025), arXiv:2510.03547
- Whole-Body Semantic-to-Actuation Grounding of Elephant-Inspired Soft-Trunk Motion via Lightweight Flow Matching (2026), arXiv:2607.11018

Notes. OVERLAP: the route brick (family tendon, biology intersegmental muscle bands) already carries generic tendon routing, and dxl_joint and flexure carry single-plane bending. This card's addition is the layered dorsal/ventral antagonism with two ventral radii, stated as a printable layout: 3-6 cords, 2-3 layers, zero printed channels, and 7 percent global precompression as an assembly parameter. The dual-helicity paper (2609.18050) is abstract-only for me - no text_file - so the two-g parameterisation is quoted from its abstract and its prototype geometry is unknown; do not trust it as a measured value. 2607.11018 is a control paper: it is here only as evidence that one tendon-channel set reproduces a 16-class bending/curling/extension/retraction repertoire; its Table I numeric channel counts were stripped by the fetcher, so no number from it is used. SCALES: bio pair is the inferred distal trunk width (~130 mm, from ELEANOR's 90 x 65 mm distal section at the stated 0.5 rescale) to trunk length ~1700 mm; print pair is a two- or three-segment tendon finger blank, my choice, not a printed dimension from the source. FDM: none reported.
