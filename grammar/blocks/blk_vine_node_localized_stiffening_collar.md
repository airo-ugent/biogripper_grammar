---
id: blk_vine_node_localized_stiffening_collar
name: Vine node localized stiffening collar
organism: Vine shoots (Vitaceae, e.g. Vitis vinifera); the node between hollow internodes
structure: Along a vine stem the nodes are discrete junctions with denser, differently
  arranged tissue than the internodal tube, and they carry the leaf and tendril attachments.
  Oyejide et al. map root, trunk, node and apical meristem onto a base station, an
  everting pressurised tube, a chambered collar and the growing tip.
function: The node lets a soft, fast-extending stem stay bendable between nodes yet
  hold up leaves and fruit clusters without buckling, and it biases bending to particular
  places. In the robot that role becomes a collar whose stiffness is dialled up or
  down on demand while growth continues.
mechanism: 'The robotic node is a ring of symmetrically arranged thin pouch chambers
  thermally sealed in LDPE film and fitted inline between soft-body segments. When
  pressurised against the trunk''s own internal pressure, each chamber bulges to a
  seam-defined footprint and pushes distributed contact force onto the trunk, so friction
  between collar and body resists relative rotation of the neighbouring segments:
  local bending stiffness rises and the set curvature is held, while the segments
  either side stay compliant. Steering tendons then bend a body whose stiffness is
  tuned at discrete nodes, so rigidity is localised sharply instead of smeared along
  a layered region, and no vacuum is needed at all.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
parameters:
- name: chamber width (unpressurised, seam-defined)
  min: null
  max: null
  unit: mm
  note: Table I symbol w_c in arXiv 2604.15907; the numeric value is stripped from
    the extracted text, so it must be recovered from the paper
- name: chamber height / axial length of one chamber
  min: null
  max: null
  unit: mm
  note: Table I symbol h_c; value stripped from the extracted text
- name: axial length of one RPJ module (collar width)
  min: null
  max: null
  unit: mm
  note: Table I symbol l_j; value stripped from the extracted text
- name: number of chambers distributed symmetrically around the node
  min: null
  max: null
  unit: count
  note: the source states a symmetric arrangement to direct pressure radially and
    avoid torsion, but not the count
- name: effective chamber-to-trunk contact area
  min: null
  max: null
  unit: mm^2
  note: Table I variable; governs the contact force and hence the friction lock
- name: chamber pressure above trunk pressure
  min: null
  max: null
  unit: kPa
  note: abstract says 'moderate pressure requirements for eversion'; no figure in
    the accessible text
- name: film elastic modulus (LDPE in source)
  min: null
  max: null
  unit: MPa
  note: printed analogue would be a TPU/PETG skin of comparable stretch; the source
    gives the symbol E only
- name: free-space payload carried by a stiffened body
  min: 202
  max: 202
  unit: g
  note: demonstrated payload transport in free space with the RPJs engaged (abstract)
references:
- doi: null
  arxiv: '2604.15907'
  title: A Reconfigurable Pneumatic Joint Enabling Localized Selective Stiffening
    and Shape Locking in Vine-Inspired Robots
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: the library already holds the vine biology as growth/reach cards
  (''Tip eversion growth of vine shoots'', ''Granular-jamming growing spine'', ''Twining
  vine helical stem wrap''), and ''Regional stiffening patches select joints'' plus
  ''Pressure-stiffened self-supporting stem'' for the stiffening idea; this card''s
  new content is a DISCRETE, vacuum-free, pressure-tunable node stiffener that the
  source benchmarks head-to-head against layer jamming, which none of those cards
  provides. bio_scale_mm is NOT a reported value: the accessible text gives no dimension
  for the biological node, so [5, 20] mm is my order-of-magnitude reading of a vine
  stem/node width and should be treated as a placeholder, not a measurement. print_scale_mm
  [30, 70] mm is chosen as a finger- or wrist-length collar for a cobot digit (comparable
  to the 32-46 mm proximal phalanx scale in card 4), not from the source. No print
  evidence: chambers are heat-sealed LDPE film and extensible fabric strips, so the
  file is not a print at all and belongs in neither evidence list. Residual risk for
  FDM: a printed one-piece TPU collar with internal chambers must hold a differential
  pressure against the trunk without the seam-defined footprint, which is where I
  dock confidence to 0.5. All geometry parameters are named-but-null because the numeric
  values were stripped from the first 20,000 characters of the extracted text; a follow-up
  fetch of the figures/tables would fill them.'
provenance:
  query: tendon-driven layer jamming finger without vacuum
  seed: r033
  source: s2
  worker: r033
  batch: 2
---

# Vine node localized stiffening collar

Organism: Vine shoots (Vitaceae, e.g. Vitis vinifera); the node between hollow internodes.

Structure. Along a vine stem the nodes are discrete junctions with denser, differently arranged tissue than the internodal tube, and they carry the leaf and tendril attachments. Oyejide et al. map root, trunk, node and apical meristem onto a base station, an everting pressurised tube, a chambered collar and the growing tip.

Function. The node lets a soft, fast-extending stem stay bendable between nodes yet hold up leaves and fruit clusters without buckling, and it biases bending to particular places. In the robot that role becomes a collar whose stiffness is dialled up or down on demand while growth continues.

Mechanism. The robotic node is a ring of symmetrically arranged thin pouch chambers thermally sealed in LDPE film and fitted inline between soft-body segments. When pressurised against the trunk's own internal pressure, each chamber bulges to a seam-defined footprint and pushes distributed contact force onto the trunk, so friction between collar and body resists relative rotation of the neighbouring segments: local bending stiffness rises and the set curvature is held, while the segments either side stay compliant. Steering tendons then bend a body whose stiffness is tuned at discrete nodes, so rigidity is localised sharply instead of smeared along a layered region, and no vacuum is needed at all.

Scale: organism 5 to 20 mm; proposed brick 30 to 70 mm.

References:
- A Reconfigurable Pneumatic Joint Enabling Localized Selective Stiffening and Shape Locking in Vine-Inspired Robots (2026), arXiv:2604.15907

Notes. Overlap: the library already holds the vine biology as growth/reach cards ('Tip eversion growth of vine shoots', 'Granular-jamming growing spine', 'Twining vine helical stem wrap'), and 'Regional stiffening patches select joints' plus 'Pressure-stiffened self-supporting stem' for the stiffening idea; this card's new content is a DISCRETE, vacuum-free, pressure-tunable node stiffener that the source benchmarks head-to-head against layer jamming, which none of those cards provides. bio_scale_mm is NOT a reported value: the accessible text gives no dimension for the biological node, so [5, 20] mm is my order-of-magnitude reading of a vine stem/node width and should be treated as a placeholder, not a measurement. print_scale_mm [30, 70] mm is chosen as a finger- or wrist-length collar for a cobot digit (comparable to the 32-46 mm proximal phalanx scale in card 4), not from the source. No print evidence: chambers are heat-sealed LDPE film and extensible fabric strips, so the file is not a print at all and belongs in neither evidence list. Residual risk for FDM: a printed one-piece TPU collar with internal chambers must hold a differential pressure against the trunk without the seam-defined footprint, which is where I dock confidence to 0.5. All geometry parameters are named-but-null because the numeric values were stripped from the first 20,000 characters of the extracted text; a follow-up fetch of the figures/tables would fill them.
