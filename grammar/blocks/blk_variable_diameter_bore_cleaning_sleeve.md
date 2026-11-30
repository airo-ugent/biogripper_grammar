---
id: blk_variable_diameter_bore_cleaning_sleeve
name: Variable-diameter bore cleaning sleeve
organism: 'none (in-pipe cleaning robot: radially adjustable cleaning element on a
  peristaltic-crawler hybrid carriage)'
structure: A single tubular platform that carries a cleaning element whose diameter
  can be changed to match the pipe, on a carriage whose locomotion mixes peristaltic
  wave motion with crawler contact, plus a forward camera and defect detection (YOLOv5s)
  and a split radio link (LoRa for control, separate channel for video).
function: Cleans and inspects the inside of subsea and municipal pipes without divers
  or scaffolding, keeping contact while the bore changes and reporting defects in
  real time.
mechanism: Radial adjustment sets the cleaning element's working diameter so contact
  force does not depend on guessing the bore, and the peristaltic-crawler hybrid grip
  is used specifically to overcome slippage on the pipe wall - sequential anchoring
  rather than continuous wheel friction. Signal attenuation in the enclosed pipe is
  handled by splitting control and video onto different links. Laboratory tests in
  a simulated pipe gave reliable command acknowledgment, defect detection at 12.87
  FPS and a continuous run of over 30 minutes.
bio_scale_mm:
- 100.0
- 500.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- pneumatic
parameters:
- name: cleaning_element_diameter_mm
  min: null
  max: null
  unit: mm
  note: source advertises a variable-diameter cleaning mechanism but the abstract
    gives no diameters
- name: radial_adjustment_stroke_mm
  min: null
  max: null
  unit: mm
  note: unknown from the abstract; the useful template knob if the full text reports
    it
- name: peristaltic_phase_count
  min: null
  max: null
  unit: count
  note: number of gripping waves per cycle; not stated in the abstract
- name: wall_slip_margin
  min: null
  max: null
  unit: '-'
  note: the mechanism exists to beat pipe-wall slippage; no force or friction number
    given
- name: detection_rate_fps
  min: 12.87
  max: 12.87
  unit: fps
  note: YOLOv5s real-time defect detection in laboratory simulated-pipe tests
- name: continuous_run_min
  min: 30
  max: null
  unit: min
  note: preliminary continuous-operation test lasting over 30 min
references:
- doi: 10.1109/icmae70752.2026.11709035
  arxiv: null
  title: Design and Experimental Validation of a Multi-functional In-Pipe Cleaning
    Robot
  year: 2026
  resolved: true
tags:
- conform
- scrape
- clean
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract only - no full text was available for this hit, so every parameter
  that the paper would have quantified is left null rather than guessed, and the confidence
  is correspondingly low. No organism, so bio_scale_mm [100, 500] mm is the pipe/robot
  scale implied by the abstract (no number is given) and print_scale_mm [40, 100]
  mm is my proposal for a gripper-mounted sleeve that spans 40-100 mm tube bores.
  Overlaps the k009 carriage card above in intent (bore-conforming contact) but differs
  in mechanism: this one changes the element diameter actively instead of absorbing
  it with a passive spring, and adds a peristaltic grip; the library has no peristaltic
  bore-grip entry, and jamming_string is the nearest neighbour in spirit. No printing
  stated, so both evidence lists are empty.'
provenance:
  query: laboratory glassware cleaning robot
  seed: k009
  source: s2
  worker: k009
  batch: 4
---

# Variable-diameter bore cleaning sleeve

Organism: none (in-pipe cleaning robot: radially adjustable cleaning element on a peristaltic-crawler hybrid carriage).

Structure. A single tubular platform that carries a cleaning element whose diameter can be changed to match the pipe, on a carriage whose locomotion mixes peristaltic wave motion with crawler contact, plus a forward camera and defect detection (YOLOv5s) and a split radio link (LoRa for control, separate channel for video).

Function. Cleans and inspects the inside of subsea and municipal pipes without divers or scaffolding, keeping contact while the bore changes and reporting defects in real time.

Mechanism. Radial adjustment sets the cleaning element's working diameter so contact force does not depend on guessing the bore, and the peristaltic-crawler hybrid grip is used specifically to overcome slippage on the pipe wall - sequential anchoring rather than continuous wheel friction. Signal attenuation in the enclosed pipe is handled by splitting control and video onto different links. Laboratory tests in a simulated pipe gave reliable command acknowledgment, defect detection at 12.87 FPS and a continuous run of over 30 minutes.

Scale: organism 100 to 500 mm; proposed brick 40 to 100 mm.

References:
- Design and Experimental Validation of a Multi-functional In-Pipe Cleaning Robot (2026), doi:10.1109/icmae70752.2026.11709035

Notes. Abstract only - no full text was available for this hit, so every parameter that the paper would have quantified is left null rather than guessed, and the confidence is correspondingly low. No organism, so bio_scale_mm [100, 500] mm is the pipe/robot scale implied by the abstract (no number is given) and print_scale_mm [40, 100] mm is my proposal for a gripper-mounted sleeve that spans 40-100 mm tube bores. Overlaps the k009 carriage card above in intent (bore-conforming contact) but differs in mechanism: this one changes the element diameter actively instead of absorbing it with a passive spring, and adds a peristaltic grip; the library has no peristaltic bore-grip entry, and jamming_string is the nearest neighbour in spirit. No printing stated, so both evidence lists are empty.
