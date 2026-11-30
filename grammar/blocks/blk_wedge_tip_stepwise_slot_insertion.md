---
id: blk_wedge_tip_stepwise_slot_insertion
name: Wedge tip stepwise slot insertion
organism: none (wedge-form vs cylindrical dental implant bodies driven into a pre-cut
  kerf in polyurethane foam bone surrogate; no organism in the source)
structure: A slender insertion body whose section grows along its own axis, so the
  entering end is a taper and the part left standing in the slot is the widest shank.
  The study compares it against a straight cylindrical body of the same kind, both
  seated in a narrow cut made in a rigid foam block instrumented with strain gauges
  on the two faces.
function: It lets a wide section be seated in a ridge that is too thin to receive
  a cylinder of that section, by converting the axial push into progressive lateral
  spreading of the two slot walls. The wedge form was introduced for horizontal bone
  deficiency, i.e. for a gap narrower than the tool.
mechanism: Because the section grows along the insertion axis, wall strain rises in
  discrete steps each time a new wider part of the taper passes the wall, whereas
  a straight shank loads the wall continuously. The wedged body concentrated strain
  on the wall the tip meets first (significantly greater on that face) and relieved
  the far wall, but it also held significantly less firmly in the block than the cylinder,
  so entry ease was bought with pull-out retention; the authors' remedy for the overloaded
  near wall is to reduce the under-preparation, that is, to cut the slot closer to
  the wedge's own section.
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: Wedge cam length (axial length of the taper at the leading end)
  min: 5
  max: 20
  unit: mm
  note: my proposal for a fingertip brick; the source gives no geometry
- name: Included apex angle of the wedge section
  min: 10
  max: 45
  unit: deg
  note: not in the source; the main template knob, trading insertion force against
    lateral spread and pull-out retention
- name: Under-preparation of the slot (deficit between slot width and tool shank width)
  min: 0
  max: 1.5
  unit: mm
  note: the source only says to reduce it to protect the near wall; the range is my
    proposal for a printed wall
- name: Face strain recorded during insertion
  min: -724
  max: 9132
  unit: microstrain (um/m)
  note: overall range measured by strain gauges on the two faces of the foam block
    across both groups; the sign change is one face in compression
- name: Near-wall strain, wedge vs straight shank
  min: null
  max: null
  unit: microstrain (um/m)
  note: greater for the wedge on the first-engaged wall (P = .0137) and significantly
    lower on the far wall (P = .0012); the abstract gives no absolute values
- name: Retention penalty of the wedge (primary stability)
  min: null
  max: null
  unit: resonance-frequency value
  note: significantly lower for the wedge than the cylinder (P = .0005); no absolute
    figures in the abstract
- name: Straight land behind the taper (recovered retention length)
  min: 0
  max: 10
  unit: mm
  note: 'my proposal: a short parallel section recovers part of the pull-out resistance
    the pure taper loses'
references:
- doi: 10.1563/aaid-joi-d-21-00135
  arxiv: null
  title: 'Wedge Shaped vs Round Implants: Bone Strain During the Insertion Process'
  year: 2022
  resolved: true
tags:
- reach
- lock
confidence: 0.65
status: verified
restricted: false
notes: 'Engineering-only card, kept because the abstract quantifies the trade-off
  every wedge fingertip inherits: a taper enters a too-narrow gap in steps and loads
  the near wall, but a wedged body is held less firmly than one with a parallel shank.
  No organism, no printed version, no manufacturer geometry. Overlaps blk_crevice_wedging_tapered_probe_tip
  (earthworm crevice wedging) and blk_human_fingertip_scoop_under_wedge, and its retention
  half touches blk_friction_plug_anchor_in_a_tube - the curator should read this as
  a merge that adds a measured entry-vs-retention trade-off, not as a new brick; it
  fails promotion criterion 1 (no built version) unless the plain mechanical argument
  for a wedge coupon is accepted. bio_scale_mm [8, 15] is a disclosed placeholder:
  the abstract reports no dimensions at all, and 8-15 mm is only the ordinary length
  of an implant body, not a source value. print_scale_mm is my proposal for a fingertip
  brick whose camming section is the leading 5-20 mm. Caveat on transfer: the surrogate
  block is far stiffer than a printed TPU or PETG wall, so the absolute strain numbers
  are a rig result, not a design value for the brick.'
provenance:
  query: wedge-shaped fingertip insertion gripper thin gap
  seed: c019
  source: crossref
  worker: c019
  batch: 2
---

# Wedge tip stepwise slot insertion

Organism: none (wedge-form vs cylindrical dental implant bodies driven into a pre-cut kerf in polyurethane foam bone surrogate; no organism in the source).

Structure. A slender insertion body whose section grows along its own axis, so the entering end is a taper and the part left standing in the slot is the widest shank. The study compares it against a straight cylindrical body of the same kind, both seated in a narrow cut made in a rigid foam block instrumented with strain gauges on the two faces.

Function. It lets a wide section be seated in a ridge that is too thin to receive a cylinder of that section, by converting the axial push into progressive lateral spreading of the two slot walls. The wedge form was introduced for horizontal bone deficiency, i.e. for a gap narrower than the tool.

Mechanism. Because the section grows along the insertion axis, wall strain rises in discrete steps each time a new wider part of the taper passes the wall, whereas a straight shank loads the wall continuously. The wedged body concentrated strain on the wall the tip meets first (significantly greater on that face) and relieved the far wall, but it also held significantly less firmly in the block than the cylinder, so entry ease was bought with pull-out retention; the authors' remedy for the overloaded near wall is to reduce the under-preparation, that is, to cut the slot closer to the wedge's own section.

Scale: organism 8 to 15 mm; proposed brick 20 to 50 mm.

References:
- Wedge Shaped vs Round Implants: Bone Strain During the Insertion Process (2022), doi:10.1563/aaid-joi-d-21-00135

Notes. Engineering-only card, kept because the abstract quantifies the trade-off every wedge fingertip inherits: a taper enters a too-narrow gap in steps and loads the near wall, but a wedged body is held less firmly than one with a parallel shank. No organism, no printed version, no manufacturer geometry. Overlaps blk_crevice_wedging_tapered_probe_tip (earthworm crevice wedging) and blk_human_fingertip_scoop_under_wedge, and its retention half touches blk_friction_plug_anchor_in_a_tube - the curator should read this as a merge that adds a measured entry-vs-retention trade-off, not as a new brick; it fails promotion criterion 1 (no built version) unless the plain mechanical argument for a wedge coupon is accepted. bio_scale_mm [8, 15] is a disclosed placeholder: the abstract reports no dimensions at all, and 8-15 mm is only the ordinary length of an implant body, not a source value. print_scale_mm is my proposal for a fingertip brick whose camming section is the leading 5-20 mm. Caveat on transfer: the surrogate block is far stiffer than a printed TPU or PETG wall, so the absolute strain numbers are a rig result, not a design value for the brick.
