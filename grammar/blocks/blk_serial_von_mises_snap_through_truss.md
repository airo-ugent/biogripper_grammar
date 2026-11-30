---
id: blk_serial_von_mises_snap_through_truss
name: Serial von Mises snap-through truss chain
organism: none (monolithic 3D-printed von Mises truss snap-through chain)
structure: A compact member of two to four identical bistable von Mises truss units
  printed in one operation, held coaxial by self-releasing hinges. Each unit carries
  a sliding support that can be locked or released, setting its boundary stiffness
  independently of its neighbours.
function: Gives a finger or wrist link a force-displacement curve with several discrete
  give-and-reharden events instead of one, i.e. a passive force limiter with staged
  thresholds for pressing against curved surfaces.
mechanism: Each truss stores energy as its apex loads, then snaps through past its
  critical force; in series the weakest unit fires first. Engagement gaps and the
  support lock state govern the transition sequence and the post-snap re-hardening.
  Writing each unit as a nonlinear compliance delta(F) lets an inverted-compliance
  model predict the whole force ladder from geometry.
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Chains of two to four monolithic von Mises truss units, single-operation print with
  self-releasing hinges, process not named in the retrieved abstract, Santos 2026
actuation:
- passive
- host_jaw
parameters:
- name: units_per_chain
  min: 2
  max: 4
  unit: count
  note: Source prints chains of two to four units; each adds one snap transition.
- name: engagement_gap
  min: null
  max: null
  unit: mm
  note: Named by the source as the control on transition order and re-hardening; no
    value in the abstract.
- name: sliding_support_state
  min: null
  max: null
  unit: locked|released
  note: Per-unit boundary-stiffness switch.
- name: apex_height_to_span_ratio_h_over_L
  min: null
  max: null
  unit: '-'
  note: Zhang 2020 gives h/L and t/L as the criteria for a stable snap-through state
    to exist.
- name: thickness_to_span_ratio_t_over_L
  min: null
  max: null
  unit: '-'
  note: Second sweep axis of the same parametric pair.
- name: unit_span
  min: 12
  max: 35
  unit: mm
  note: My proposal for a 30-70 mm chain; source reports no absolute dimensions.
references:
- doi: 10.1002/adem.202502854
  arxiv: null
  title: 3D-Printed Serial Snap-Through Architectures for Programmable Mechanical
    Response
  year: 2026
  resolved: true
- doi: 10.1016/j.ijmecsci.2020.106172
  arxiv: null
  title: Rotational snap-through behavior of multi-stable beam-type metastructures
  year: 2020
  resolved: true
- doi: 10.1002/adma.202110384
  arxiv: null
  title: 'Bistable and Multistable Actuators for Soft Robots: Structures, Materials,
    and Functionalities'
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.65
status: parked
restricted: false
notes: 'No snap force (N) and no snap time reported in the retrieved abstract, so
  this class''s key record is still open; the hit has no text_file and I could not
  fetch the OA pdf. Zhang 2020 adds that in a planar array of bistable snap-through
  beams the rotational transitions require less energy than the translational ones,
  and that rotational stability is set by choosing h/L and t/L; Chi 2022 lists linkages
  with flexible hinges as one of five bistable families. Overlap: not one of the four
  snap bricks already in the library (PVC snap clamp, spherical rim, sea-anemone pin
  dome, helical origami coil) and not tip_bistable, which is a pinching snap; this
  is a serial force ladder inside a link. bio_scale_mm [25,60] is a device-scale placeholder,
  not a source value; print_scale_mm is one brick.'
provenance:
  query: 3D printed bistable curved beam snap-through force
  seed: s010
  source: openalex
  worker: s010
  batch: 4
---

# Serial von Mises snap-through truss chain

Organism: none (monolithic 3D-printed von Mises truss snap-through chain).

Structure. A compact member of two to four identical bistable von Mises truss units printed in one operation, held coaxial by self-releasing hinges. Each unit carries a sliding support that can be locked or released, setting its boundary stiffness independently of its neighbours.

Function. Gives a finger or wrist link a force-displacement curve with several discrete give-and-reharden events instead of one, i.e. a passive force limiter with staged thresholds for pressing against curved surfaces.

Mechanism. Each truss stores energy as its apex loads, then snaps through past its critical force; in series the weakest unit fires first. Engagement gaps and the support lock state govern the transition sequence and the post-snap re-hardening. Writing each unit as a nonlinear compliance delta(F) lets an inverted-compliance model predict the whole force ladder from geometry.

Scale: organism 25 to 60 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Chains of two to four monolithic von Mises truss units, single-operation print with self-releasing hinges, process not named in the retrieved abstract, Santos 2026

References:
- 3D-Printed Serial Snap-Through Architectures for Programmable Mechanical Response (2026), doi:10.1002/adem.202502854
- Rotational snap-through behavior of multi-stable beam-type metastructures (2020), doi:10.1016/j.ijmecsci.2020.106172
- Bistable and Multistable Actuators for Soft Robots: Structures, Materials, and Functionalities (2022), doi:10.1002/adma.202110384

Notes. No snap force (N) and no snap time reported in the retrieved abstract, so this class's key record is still open; the hit has no text_file and I could not fetch the OA pdf. Zhang 2020 adds that in a planar array of bistable snap-through beams the rotational transitions require less energy than the translational ones, and that rotational stability is set by choosing h/L and t/L; Chi 2022 lists linkages with flexible hinges as one of five bistable families. Overlap: not one of the four snap bricks already in the library (PVC snap clamp, spherical rim, sea-anemone pin dome, helical origami coil) and not tip_bistable, which is a pinching snap; this is a serial force ladder inside a link. bio_scale_mm [25,60] is a device-scale placeholder, not a source value; print_scale_mm is one brick.
