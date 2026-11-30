---
id: blk_radial_layer_jamming_cord_lock
name: Radial layer-jamming cord lock
organism: None named by the source (nested thin-walled cylinders squeezed by a pulled
  cord); nearest organic analogue is overlapping dermal or tubular layers braced in
  shear, already carried by the library's Armadillo osteoderm layer jamming - the
  analogy is mine
structure: Several thin-walled cylinders nested one inside another as a sleeve, with
  a cord or wire threaded through them in a 'string configuration' so that pulling
  it clamps the tubular layers together radially. The paper describes three tendon-driven
  variants of this stack, built as joint prototypes.
function: 'It is a joint lock: the sleeve twists or bends almost freely while the
  cord is slack and becomes a torque-transmitting column when the cord is tensioned,
  with tunable holding stiffness. For a gripper it lets the same tendon line that
  steers a joint also hold it, with no vacuum line and no pump on the wrist.'
mechanism: Tensioning the string applies a radial clamping force between the concentric
  walls, and the friction between layers resists their relative sliding, so bending
  and torsional stiffness jump. The paper evaluates the effect as the holding torque
  of the joint prototypes and states the stiffness is tunable by the pulling wire,
  i.e. continuous in cord tension rather than an on/off lock.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Three string-configuration tendon-driven jamming prototypes; the abstract calls
  them prototypes but does not state a fabrication process, so no print evidence is
  claimed, Mukaide et al. 2019
actuation:
- tendon
- servo
- passive
parameters:
- name: sleeve_outer_diameter
  min: 15
  max: 35
  unit: mm
  note: proposed template range for a finger-joint or wrist collar; the abstract gives
    no dimensions
- name: cylinder_wall_thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: proposal; two or three perimeters of PETG or TPU, stiffer walls clamp harder
- name: cylinder_count
  min: 3
  max: 8
  unit: count
  note: '''multi cylindrical walls'' in the abstract; count is not given'
- name: axial_overlap_length
  min: 20
  max: 60
  unit: mm
  note: proposal - the friction area the cord can clamp; more overlap holds more torque
- name: cord_diameter
  min: 0.5
  max: 2.0
  unit: mm
  note: matches the library's monofilament and flat-belt tendon cards
- name: cord_pull_force
  min: null
  max: null
  unit: N
  note: the control variable; the abstract reports holding torque only as an experiment,
    no values available to me
references:
- doi: null
  arxiv: '1912.01291'
  title: Radial-Layer Jamming Mechanism for String Configuration
  year: 2019
  resolved: true
tags:
- lock
- stiffen
- grasp
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps the library''s planar/sandwich layer-jamming cards (Rotational layer
  jamming printed finger, Cross-layer jamming finger body, Layer-jammed printed lamina
  finger, Overlapping laminate layer-jamming sheath) but adds the RADIAL geometry
  locked by a tendon instead of by vacuum - the only hit in this seed whose stiffness
  switching needs no pump at all, which suits a wrist collar or a locking finger joint.
  Weak evidence: this hit has no text_file, so the card is built from the abstract
  alone and carries no source numbers; the parameter ranges are template proposals
  and are labelled as such. bio_scale_mm is the human finger-joint sizing reference
  used by sibling cards, not a source-reported organism size.'
provenance:
  query: tendon jamming
  seed: j004
  source: arxiv
  worker: j004
  batch: 3
---

# Radial layer-jamming cord lock

Organism: None named by the source (nested thin-walled cylinders squeezed by a pulled cord); nearest organic analogue is overlapping dermal or tubular layers braced in shear, already carried by the library's Armadillo osteoderm layer jamming - the analogy is mine.

Structure. Several thin-walled cylinders nested one inside another as a sleeve, with a cord or wire threaded through them in a 'string configuration' so that pulling it clamps the tubular layers together radially. The paper describes three tendon-driven variants of this stack, built as joint prototypes.

Function. It is a joint lock: the sleeve twists or bends almost freely while the cord is slack and becomes a torque-transmitting column when the cord is tensioned, with tunable holding stiffness. For a gripper it lets the same tendon line that steers a joint also hold it, with no vacuum line and no pump on the wrist.

Mechanism. Tensioning the string applies a radial clamping force between the concentric walls, and the friction between layers resists their relative sliding, so bending and torsional stiffness jump. The paper evaluates the effect as the holding torque of the joint prototypes and states the stiffness is tunable by the pulling wire, i.e. continuous in cord tension rather than an on/off lock.

Scale: organism 15 to 25 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Three string-configuration tendon-driven jamming prototypes; the abstract calls them prototypes but does not state a fabrication process, so no print evidence is claimed, Mukaide et al. 2019

References:
- Radial-Layer Jamming Mechanism for String Configuration (2019), arXiv:1912.01291

Notes. Overlaps the library's planar/sandwich layer-jamming cards (Rotational layer jamming printed finger, Cross-layer jamming finger body, Layer-jammed printed lamina finger, Overlapping laminate layer-jamming sheath) but adds the RADIAL geometry locked by a tendon instead of by vacuum - the only hit in this seed whose stiffness switching needs no pump at all, which suits a wrist collar or a locking finger joint. Weak evidence: this hit has no text_file, so the card is built from the abstract alone and carries no source numbers; the parameter ranges are template proposals and are labelled as such. bio_scale_mm is the human finger-joint sizing reference used by sibling cards, not a source-reported organism size.
