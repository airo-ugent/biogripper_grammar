---
id: blk_segment_latch_for_body_wrap_manipulation
name: Segment latch for body wrap manipulation
organism: Caterpillar (Lepidoptera larvae), abstracted in the O'Connor and Plecnik
  modular robot
structure: Body segments are joined by a spherical four-bar linkage that enforces
  one chosen curved path of motion instead of a free three-degree-of-freedom joint,
  and a shape-memory-alloy element latches neighbouring segments. Each segment also
  carries synthesized prolegs and two DC motors.
function: It lets a serpentine body hold a wrapped shape around an object while it
  walks, steers, climbs and manipulates, so the loop of body pressing on the object
  can transmit force rather than just drape over it.
mechanism: 'When the latch is engaged the joint becomes rigid, so contraction elsewhere
  in the body is delivered as load into whatever the body is wrapped around; releasing
  the latch restores free bending so the body can conform again. The wrapped shape
  is not discovered by trial but designed: the desired one-degree-of-freedom curve
  in SO(3) is specified as discrete task positions and the linkage is synthesized
  by solving the stationary conditions with numerical homotopy continuation, the same
  procedure used to size the prolegs.'
bio_scale_mm:
- 0.4
- 5.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- servo
- passive
parameters:
- name: segment length
  min: 40
  max: 90
  unit: mm
  note: proposed for a chain that wraps a 40-150 mm object; the source gives no dimensions
- name: segment outer diameter
  min: 20
  max: 45
  unit: mm
  note: proposed; must house two motors
- name: segments in chain
  min: 4
  max: 10
  unit: count
  note: proposed
- name: prolegs per segment
  min: 2
  max: 4
  unit: count
  note: source says prolegs are designed by the same synthesis, without a number
- name: motors per segment
  min: 2
  max: 2
  unit: count
  note: from the source abstract
- name: latch actuators per segment
  min: 1
  max: 1
  unit: count
  note: one shape-memory-alloy element per segment for latching and unlatching, from
    the source abstract
- name: joint DOF
  min: 1
  max: 1
  unit: count
  note: deliberate concession of 3-DOF control to one synthesized SO(3) curve
- name: latch release force
  min: null
  max: null
  unit: N
  note: not reported in the abstract
references:
- doi: 10.1109/icra55743.2025.11127993
  arxiv: null
  title: Design of an Articulated Modular Caterpillar Using Spherical Linkages
  year: 2025
  resolved: true
tags:
- wrap
- lock
- stiffen
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'This is a lock-and-stiffen brick found inside a grasp-and-wrap seed, which
  is why I flag it: it overlaps blk_bird_tendon_lock (ratchet, passive tendon lock)
  and blk_brittle_star_lock (intervertebral boss-and-recess) as a releasable intersegmental
  lock, and blk_beaded_string (jamming_string) as body stiffness switching. Its genuinely
  new content is that the joint''s one-DOF curve is synthesized for chosen task positions,
  so a printed brick template could carry a linkage table rather than a free hinge,
  and that the same synthesis sizes the prolegs. bio_scale_mm is derived, not measured:
  the 3 mm amber larva has thoracic segments about 0.47 mm across and a 0.33 mm body,
  so one segment is roughly 10-13 percent of body length, applied to the 38 mm Pieris
  larva gives an upper bound near 5 mm. No print evidence: the source reports a prototype
  but never states 3D printing or a process, and the printable part is the four-bar
  linkage housing while the SMA is bought, hence the mid-range confidence.'
provenance:
  query: caterpillar proleg grasping
  seed: s015
  source: s2
  worker: s015
  batch: 1
---

# Segment latch for body wrap manipulation

Organism: Caterpillar (Lepidoptera larvae), abstracted in the O'Connor and Plecnik modular robot.

Structure. Body segments are joined by a spherical four-bar linkage that enforces one chosen curved path of motion instead of a free three-degree-of-freedom joint, and a shape-memory-alloy element latches neighbouring segments. Each segment also carries synthesized prolegs and two DC motors.

Function. It lets a serpentine body hold a wrapped shape around an object while it walks, steers, climbs and manipulates, so the loop of body pressing on the object can transmit force rather than just drape over it.

Mechanism. When the latch is engaged the joint becomes rigid, so contraction elsewhere in the body is delivered as load into whatever the body is wrapped around; releasing the latch restores free bending so the body can conform again. The wrapped shape is not discovered by trial but designed: the desired one-degree-of-freedom curve in SO(3) is specified as discrete task positions and the linkage is synthesized by solving the stationary conditions with numerical homotopy continuation, the same procedure used to size the prolegs.

Scale: organism 0.4 to 5 mm; proposed brick 40 to 90 mm.

References:
- Design of an Articulated Modular Caterpillar Using Spherical Linkages (2025), doi:10.1109/icra55743.2025.11127993

Notes. This is a lock-and-stiffen brick found inside a grasp-and-wrap seed, which is why I flag it: it overlaps blk_bird_tendon_lock (ratchet, passive tendon lock) and blk_brittle_star_lock (intervertebral boss-and-recess) as a releasable intersegmental lock, and blk_beaded_string (jamming_string) as body stiffness switching. Its genuinely new content is that the joint's one-DOF curve is synthesized for chosen task positions, so a printed brick template could carry a linkage table rather than a free hinge, and that the same synthesis sizes the prolegs. bio_scale_mm is derived, not measured: the 3 mm amber larva has thoracic segments about 0.47 mm across and a 0.33 mm body, so one segment is roughly 10-13 percent of body length, applied to the 38 mm Pieris larva gives an upper bound near 5 mm. No print evidence: the source reports a prototype but never states 3D printing or a process, and the printable part is the four-bar linkage housing while the SMA is bought, hence the mid-range confidence.
