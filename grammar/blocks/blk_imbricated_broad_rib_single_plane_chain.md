---
id: blk_imbricated_broad_rib_single_plane_chain
name: Imbricated broad rib single-plane chain
organism: 'Eunotosaurus africanus (Middle Permian stem turtle); body part: broad T-section
  dorsal ribs, with Odontochelys semitestacea as the comparison'
structure: Nine pairs of broad, strongly curved, T-section dorsal ribs, each overlapping
  the rib behind it for most of its length, with two rib-head facets set almost vertically
  against the vertebra.
function: Before the ribs fused into a shell, the overlapping broad blades braced
  the trunk against torsion during locomotion and still allowed a small cranio-caudal
  swing.
mechanism: The near-vertical alignment of the two head facets fixes the swing axis,
  so each plate can only travel in one plane. Under bending, one lap face slides on
  the next until the overlap edges bind, so the chain is compliant one way and jammed
  the other. Widening the plates and extending the overlap trades swing for stiffness.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: lap overlap as a fraction of plate length
  min: 0.5
  max: 0.9
  unit: ratio
  note: '''overlap sequentially and for the majority of their length'' (source; the
    upper bound is my inference from ''majority'')'
- name: rib/plate pairs in the chain
  min: 9
  max: 9
  unit: count
  note: nine pairs in both stem turtles studied (source)
- name: head-facet alignment from vertical
  min: 0
  max: 20
  unit: deg
  note: capitulum and tuberculum in 'nearly vertical alignment', which is what locks
    the axis (source is qualitative)
- name: T-section flange width / web height
  min: 1.5
  max: 4
  unit: ratio
  note: the source names the T-shape but no proportions; estimate for a printed rib
- name: plate transverse curvature radius
  min: 10
  max: 60
  unit: mm
  note: '''strongly curved'' ribs; radius scaled from the 1 cm and 2 cm photo scale
    bars'
- name: single-plate width
  min: 10
  max: 40
  unit: mm
  note: order set by the scale bars on the rib photographs in fig. 3
- name: lap clearance
  min: 0.2
  max: 1.2
  unit: mm
  note: print estimate for PETG-on-PETG sliding laps
references:
- doi: 10.1038/ncomms6211
  arxiv: null
  title: Origin of the unique ventilatory apparatus of turtles
  year: 2014
  resolved: true
tags:
- conform
- stiffen
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'From the full text of the ventilatory paper, where the stem-turtle rib series
  is described in enough geometric detail to build a template. Overlap: blk_pangolin_imbricated_scale_shingle_skin,
  blk_armadillo_banded_plate_chain and blk_overlapping_laminate_layer_jamming all
  carry overlapping-plate skins; blk_overlapping_cervical_rib_stays is the closest
  neighbour (also ribs, also a stay function, but a different taxon and no plane-locking
  claim). The addition here is the DIRECTION CONSTRAINT from the near-vertical twin
  head facets — a plate chain that can only swing in one plane and jams once the laps
  bind, i.e. a segment for a wiping stroke that needs bending in the stroke plane
  and torsional rigidity about everything else, printed as T-section PETG laps riding
  on a TPU spine. bio_scale_mm taken from the 1 cm/2 cm scale bars on the rib photos
  (order of magnitude, not measured — flagged). print_scale_mm chosen so six to nine
  laps span a 30-80 mm finger segment. No FDM or other print evidence in this seed.'
provenance:
  query: turtle shell scute suture flexibility
  seed: b032
  source: openalex
  worker: b032
  batch: 3
---

# Imbricated broad rib single-plane chain

Organism: Eunotosaurus africanus (Middle Permian stem turtle); body part: broad T-section dorsal ribs, with Odontochelys semitestacea as the comparison.

Structure. Nine pairs of broad, strongly curved, T-section dorsal ribs, each overlapping the rib behind it for most of its length, with two rib-head facets set almost vertically against the vertebra.

Function. Before the ribs fused into a shell, the overlapping broad blades braced the trunk against torsion during locomotion and still allowed a small cranio-caudal swing.

Mechanism. The near-vertical alignment of the two head facets fixes the swing axis, so each plate can only travel in one plane. Under bending, one lap face slides on the next until the overlap edges bind, so the chain is compliant one way and jammed the other. Widening the plates and extending the overlap trades swing for stiffness.

Scale: organism 10 to 60 mm; proposed brick 30 to 80 mm.

References:
- Origin of the unique ventilatory apparatus of turtles (2014), doi:10.1038/ncomms6211

Notes. From the full text of the ventilatory paper, where the stem-turtle rib series is described in enough geometric detail to build a template. Overlap: blk_pangolin_imbricated_scale_shingle_skin, blk_armadillo_banded_plate_chain and blk_overlapping_laminate_layer_jamming all carry overlapping-plate skins; blk_overlapping_cervical_rib_stays is the closest neighbour (also ribs, also a stay function, but a different taxon and no plane-locking claim). The addition here is the DIRECTION CONSTRAINT from the near-vertical twin head facets — a plate chain that can only swing in one plane and jams once the laps bind, i.e. a segment for a wiping stroke that needs bending in the stroke plane and torsional rigidity about everything else, printed as T-section PETG laps riding on a TPU spine. bio_scale_mm taken from the 1 cm/2 cm scale bars on the rib photos (order of magnitude, not measured — flagged). print_scale_mm chosen so six to nine laps span a 30-80 mm finger segment. No FDM or other print evidence in this seed.
