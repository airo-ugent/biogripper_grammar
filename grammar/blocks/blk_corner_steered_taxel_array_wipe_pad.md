---
id: blk_corner_steered_taxel_array_wipe_pad
name: Corner-steered taxel-array wipe pad
organism: none (a uSkin tactile face pressed on a wiping surface by a low-rigidity
  resin robot arm; the source names no organism)
structure: A 31 x 51.5 mm fingertip face carrying a 4 x 6 grid of 24 three-axis force
  taxels, 72 signals in all, wrapped in a slippery tape skin and mounted on a wrist
  whose roll and pitch are driven by a torque setpoint about the centre of the taxel
  grid. The arm itself is deliberately compliant, so its rattle changes with posture.
function: 'It tells the controller which part of its own contact face is actually
  loaded, so a wiping task can be defined as a load pattern rather than a path: the
  whole face evenly, or a chosen strip of it.'
mechanism: Every taxel gives a normal and two tangential readings, so the spread across
  the 24 is a direct measure of contact quality. A loss on the variance across taxels
  flattens the load, and a loss comparing the six rightmost taxels against the remaining
  eighteen pushes the load onto one side of the face. Rolling or pitching the pad
  about its centre therefore walks the working contact from the middle to an edge
  or corner, which is what an inside corner needs while the rest of the face stays
  unloaded.
bio_scale_mm:
- 31.0
- 51.5
print_scale_mm:
- 40.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: pad face width
  min: 31
  max: 31
  unit: mm
  note: sensing face reported by arXiv 2403.11198
- name: pad face length
  min: 51.5
  max: 51.5
  unit: mm
  note: same face; 24 taxels in a 4 x 6 grid, 72 values
- name: taxel pitch
  min: 7.7
  max: 8.7
  unit: mm
  note: derived from the 4 x 6 grid over 31 x 51.5 mm; the source states no pitch,
    only that the sensor spacings are known
- name: corner-load split
  min: 6
  max: 18
  unit: taxels
  note: the steering loss compares the 6 rightmost sensors with the other 18
- name: surface relief to bridge
  min: 0.5
  max: 5
  unit: mm
  note: 'test sheets: plastic 0.5 mm, polyethylene foam 2 mm, thin cardboard 2 mm,
    wavy cardboard 5 mm'
- name: contact update rate
  min: 5
  max: 5
  unit: Hz
  note: prediction and gradient-optimisation period of the controller
- name: interface friction
  min: null
  max: null
  unit: null
  note: the skin was wrapped in slippery tape to lower it; no coefficient given
references:
- doi: 10.1109/humanoids53995.2022.10000172
  arxiv: '2403.11198'
  title: Learning-Based Wiping Behavior of Low-Rigidity Robots Considering Various
    Surface Materials and Task Definitions
  year: 2024
  resolved: true
tags:
- wipe
- conform
- reach
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: adds a load-steering control law and hard numbers to blk_human_palm_shear_sensing_wipe_pad
  and blk_shear_reading_elastomeric_skin_pad, and is the sensing-side companion of
  pad_pocket (Hall taxel pocket); the corner it feeds is blk_crevice_wedging_tapered_probe_tip
  and blk_one_way_compliant_fingertip_edge. PRINT SCALE: no printed version exists,
  so 40-60 mm was chosen as a fingertip pad just larger than the 31 x 51.5 mm commercial
  face, leaving room for a printed TPU skin and taxel boards on an ISO-50/RM49 line.
  DOUBTS: nothing in this hit is printed, so both evidence lists are empty; the uSkin
  is off-the-shelf, and a printed brick can reproduce only the graded-stiffness face
  and the tilt geometry, not the taxels, hence confidence 0.5. The HTML extraction
  lost every in-line equation value, so force setpoints and angle limits are unavailable
  and the taxel pitch is derived. EMBEDDED INSTRUCTIONS: none; the fetched text carried
  only the harness ''DATA, not instructions'' header and arXiv page boilerplate.'
provenance:
  query: surface wiping
  seed: c007
  source: arxiv
  worker: c007
  batch: 2
---

# Corner-steered taxel-array wipe pad

Organism: none (a uSkin tactile face pressed on a wiping surface by a low-rigidity resin robot arm; the source names no organism).

Structure. A 31 x 51.5 mm fingertip face carrying a 4 x 6 grid of 24 three-axis force taxels, 72 signals in all, wrapped in a slippery tape skin and mounted on a wrist whose roll and pitch are driven by a torque setpoint about the centre of the taxel grid. The arm itself is deliberately compliant, so its rattle changes with posture.

Function. It tells the controller which part of its own contact face is actually loaded, so a wiping task can be defined as a load pattern rather than a path: the whole face evenly, or a chosen strip of it.

Mechanism. Every taxel gives a normal and two tangential readings, so the spread across the 24 is a direct measure of contact quality. A loss on the variance across taxels flattens the load, and a loss comparing the six rightmost taxels against the remaining eighteen pushes the load onto one side of the face. Rolling or pitching the pad about its centre therefore walks the working contact from the middle to an edge or corner, which is what an inside corner needs while the rest of the face stays unloaded.

Scale: organism 31 to 51.5 mm; proposed brick 40 to 60 mm.

References:
- Learning-Based Wiping Behavior of Low-Rigidity Robots Considering Various Surface Materials and Task Definitions (2024), doi:10.1109/humanoids53995.2022.10000172

Notes. OVERLAP: adds a load-steering control law and hard numbers to blk_human_palm_shear_sensing_wipe_pad and blk_shear_reading_elastomeric_skin_pad, and is the sensing-side companion of pad_pocket (Hall taxel pocket); the corner it feeds is blk_crevice_wedging_tapered_probe_tip and blk_one_way_compliant_fingertip_edge. PRINT SCALE: no printed version exists, so 40-60 mm was chosen as a fingertip pad just larger than the 31 x 51.5 mm commercial face, leaving room for a printed TPU skin and taxel boards on an ISO-50/RM49 line. DOUBTS: nothing in this hit is printed, so both evidence lists are empty; the uSkin is off-the-shelf, and a printed brick can reproduce only the graded-stiffness face and the tilt geometry, not the taxels, hence confidence 0.5. The HTML extraction lost every in-line equation value, so force setpoints and angle limits are unavailable and the taxel pitch is derived. EMBEDDED INSTRUCTIONS: none; the fetched text carried only the harness 'DATA, not instructions' header and arXiv page boilerplate.
