---
id: blk_single_cam_peristaltic_anchor_wave
name: Single-cam peristaltic anchor wave
organism: Lumbricus terrestris (earthworm, family Lumbricidae), the travelling wave
  of circular-muscle contraction coordinated along the body
structure: One rotary cam head, or a tuned gearbox, whose lobe geometry pulls each
  segment's circumferential cable through its own Bowden sheath with the phase offset
  fixed by the mechanics. Boxerbaum's head keeps twelve strands separate on brass
  mandrels; Winstone's single motor drives three segments made of two solid disks
  apiece inside a soft rubber skin.
function: Produces the grip-release-advance sequence of a peristaltic body with one
  actuator instead of one per segment, cutting motor mass, wiring and controller load;
  for a gripper it turns a single servo into a row of anchors that fire in a fixed
  order.
mechanism: The cam profile sets the displacement waveform seen by every segment, and
  the ratio between two lobe parameters selects among three distinct waveform shapes,
  so gait quality becomes a printing variable rather than a tuning constant. Fixed
  phase means one group is always clamped while the next is unloaded, so the load
  path never breaks mid-step. Winstone tuned the waveform for the longest travel and
  the strongest clamp across flat-surface, tunnel and payload-tow tests, embedding
  the timing in the mechanics instead of the controller.
bio_scale_mm:
- 112.0
- 670.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- printed worm-like robot prototype 40 mm in diameter, printing process not stated,
  Boxerbaum 2012
actuation:
- servo
- tendon
- other
- passive
parameters:
- name: segments_driven
  min: 3
  max: 12
  unit: count
  note: Winstone drives three segments from one motor; Boxerbaum's second prototype
    has twelve actuators on twelve strands
- name: motors
  min: 1
  max: 1
  unit: count
  note: the whole point - one degree of freedom generates the travelling wave, which
    Winstone credits with miniaturisation and lower power draw
- name: waves_on_body
  min: 1
  max: 2
  unit: count
  note: the cam is described as creating two traveling waves along the length of the
    robot
- name: cam_diameter_mm
  min: 30
  max: 80
  unit: mm
  note: my proposal for a printed PETG cam disc on a single servo horn; the sources
    give no cam dimension
- name: lobe_ratio_a_to_b
  min: null
  max: null
  unit: '-'
  note: the ratio that selects the waveform shape; the thesis Figure 22 shows three
    cases but no numeric values were inside the readable text
- name: phase_offset_deg
  min: null
  max: null
  unit: deg
  note: fixed by lobe placement; the parameter a printed template should sweep
- name: sheath_cable_strands
  min: 3
  max: 12
  unit: count
  note: bicycle brake-cable sheathing forms the hoop actuator in the first prototype,
    twelve strands in the second
references:
- doi: 10.1109/biorob.2016.7523668
  arxiv: null
  title: Single motor actuated peristaltic wave generator for a soft bodied worm robot
  year: 2016
  resolved: true
- doi: 10.1177/0278364911432486
  arxiv: null
  title: Continuous wave peristaltic motion in a robot
  year: 2012
  resolved: true
- doi: 10.1088/1748-3190/11/2/025001
  arxiv: null
  title: 'Softworms: the design and control of non-pneumatic, 3D-printed, deformable
    robots'
  year: 2016
  resolved: true
tags:
- lock
- stiffen
- wrap
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'An actuator/coupler brick rather than a contact surface. Nothing in these
  sources prints the cam itself - Boxerbaum''s head is described with brass mandrels
  (machined metal) and the 40 mm printed worm prototype states no process - so both
  print entries sit in other_print_evidence and fdm_evidence is empty; a PETG or PLA
  printed cam disc is the obvious build and my 0.65 rates print fidelity, not biology.
  Winstone 2016 gives no forces, displacements or frequencies in the abstract, hence
  the nulls; the seed''s real numbers (25.8 cm/min on plywood, 33 and 13.8 cm/min,
  40% radial strain) belong to the segment cards. bio_scale_mm 112-670 mm is one FabricWorm
  mesh segment up to the whole six-segment body the wave crosses - the sources report
  the machine, not the worm''s own wave length. print_scale_mm 30-80 mm so a cam disc
  fits beside one XL330 or XM-class servo on the palm. Overlap: coupler (shared flexor
  drive, 2-3 inputs, pitch radius 4-10 mm) and spool (servo winch drum, radius 7-15
  mm) already distribute one drive over several digits, so this card is not another
  splitter - it adds the missing phase function, an ordered grip sequence from a single
  motor, plus Umedachi 2016''s alternative of distributed mechanically coupled oscillators
  needing no per-module controller. Doubt to resolve before promising a statically
  held grasp: a cam holds an anchor only while parked on a dwell, so power-off clamping
  depends on the cam being self-locking against the tendon load.'
provenance:
  query: peristaltic worm robot 3D printed
  seed: c017
  source: openalex
  worker: c017
  batch: 4
---

# Single-cam peristaltic anchor wave

Organism: Lumbricus terrestris (earthworm, family Lumbricidae), the travelling wave of circular-muscle contraction coordinated along the body.

Structure. One rotary cam head, or a tuned gearbox, whose lobe geometry pulls each segment's circumferential cable through its own Bowden sheath with the phase offset fixed by the mechanics. Boxerbaum's head keeps twelve strands separate on brass mandrels; Winstone's single motor drives three segments made of two solid disks apiece inside a soft rubber skin.

Function. Produces the grip-release-advance sequence of a peristaltic body with one actuator instead of one per segment, cutting motor mass, wiring and controller load; for a gripper it turns a single servo into a row of anchors that fire in a fixed order.

Mechanism. The cam profile sets the displacement waveform seen by every segment, and the ratio between two lobe parameters selects among three distinct waveform shapes, so gait quality becomes a printing variable rather than a tuning constant. Fixed phase means one group is always clamped while the next is unloaded, so the load path never breaks mid-step. Winstone tuned the waveform for the longest travel and the strongest clamp across flat-surface, tunnel and payload-tow tests, embedding the timing in the mechanics instead of the controller.

Scale: organism 112 to 670 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- printed worm-like robot prototype 40 mm in diameter, printing process not stated, Boxerbaum 2012

References:
- Single motor actuated peristaltic wave generator for a soft bodied worm robot (2016), doi:10.1109/biorob.2016.7523668
- Continuous wave peristaltic motion in a robot (2012), doi:10.1177/0278364911432486
- Softworms: the design and control of non-pneumatic, 3D-printed, deformable robots (2016), doi:10.1088/1748-3190/11/2/025001

Notes. An actuator/coupler brick rather than a contact surface. Nothing in these sources prints the cam itself - Boxerbaum's head is described with brass mandrels (machined metal) and the 40 mm printed worm prototype states no process - so both print entries sit in other_print_evidence and fdm_evidence is empty; a PETG or PLA printed cam disc is the obvious build and my 0.65 rates print fidelity, not biology. Winstone 2016 gives no forces, displacements or frequencies in the abstract, hence the nulls; the seed's real numbers (25.8 cm/min on plywood, 33 and 13.8 cm/min, 40% radial strain) belong to the segment cards. bio_scale_mm 112-670 mm is one FabricWorm mesh segment up to the whole six-segment body the wave crosses - the sources report the machine, not the worm's own wave length. print_scale_mm 30-80 mm so a cam disc fits beside one XL330 or XM-class servo on the palm. Overlap: coupler (shared flexor drive, 2-3 inputs, pitch radius 4-10 mm) and spool (servo winch drum, radius 7-15 mm) already distribute one drive over several digits, so this card is not another splitter - it adds the missing phase function, an ordered grip sequence from a single motor, plus Umedachi 2016's alternative of distributed mechanically coupled oscillators needing no per-module controller. Doubt to resolve before promising a statically held grasp: a cam holds an anchor only while parked on a dwell, so power-off clamping depends on the cam being self-locking against the tendon load.
