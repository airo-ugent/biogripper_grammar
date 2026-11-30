---
id: blk_opposed_wall_pressing_brace
name: Opposed-wall pressing brace
organism: none (pressing mechanism of a sewer cleaning robot mobile platform)
structure: Two synchronised linear actuators push opposed shoes outward from the chassis
  so both feet bear on the pipe wall at once, turning the bore into a two-point constraint
  around the vehicle, and the same actuators re-track as the bore size changes. Ahead
  of them sits a 3-DoF arm whose two pitch joints are also driven by double linear
  actuators.
function: It stops the platform slipping on a wet sewer invert and absorbs the reaction
  of cutting, chipping and grinding, so the tool can load a hard deposit instead of
  pushing the robot backwards. It also lets one vehicle work across a wide range of
  bore sizes.
mechanism: 'Bracing sets the normal force from actuator force rather than from vehicle
  weight, so holding power scales with what the strut delivers and not with gravity
  or wheel friction. For a gripper brick the analogue is a pair of compliant TPU feet
  either side of a scraper: the jaw opens, the feet jam against the two faces that
  form an inside corner, and the scraper is then free to push into the corner. A purely
  passive printed version works, because jaw opening sets the brace force through
  the compliance of the feet and strut.'
bio_scale_mm:
- 280.0
- 780.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
- passive
parameters:
- name: adaptable_bore_mm
  min: 280
  max: 780
  unit: mm
  note: source range for sewers the robot cleans; Table 1 labels it Adaptable Pipe
    Radius while the abstract calls these diameters, so treat as ambiguous
- name: brace_span_mm
  min: 40
  max: 120
  unit: mm
  note: 'proposed print: distance between the two shoe faces when open'
- name: brace_stroke_mm
  min: 5
  max: 40
  unit: mm
  note: proposed travel needed to take up corner-to-corner tolerance
- name: shoe_width_mm
  min: 8
  max: 30
  unit: mm
  note: proposed contact face per shoe
- name: shoe_tread_pitch_mm
  min: 1.2
  max: 8
  unit: mm
  note: borrowed from the library pad_tread range for a knurled TPU friction face
- name: shoe_relief_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: borrowed from pad_tread relief
- name: tool_speed_rpm
  min: 0
  max: 3000
  unit: rpm
  note: source end-effector motor maximum; sets the torque the brace must react
- name: brace_force_n
  min: null
  max: null
  unit: N
  note: NOT reported anywhere in the source; this is the missing number for a printed
    version
references:
- doi: 10.3390/app15073426
  arxiv: null
  title: 'Sewer Cleaning Robot: A Visually Assisted Cleaning Robot for Sewers'
  year: 2025
  resolved: true
tags:
- conform
- lock
- reach
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Read in full to the 20k-character cap; the experimental section was never
  reached. Measured and reported values: sewers 280-780 mm; robot 1210 mm long; mass
  43 kg in the text and 42 kg in Table 1, stainless steel construction; 50 m operating
  cable with auto-spooling; five linear actuators total, arm pitch joints on 400 mm
  stroke double actuators, pressing mechanism on two actuators driven by one dual-synchronous
  24 V driver over RS485; 48 V hollow roll motor with +/-180 deg range; 48 V waterproof
  end-effector motor 1400 W continuous and 3000 rpm maximum with a 30 A peak driver;
  two pinhole cameras 1920x1080 at 25 fps with a 6 mm F1.4 fixed-focus lens, 70 deg
  horizontal field of view, gimbals pitching 0-90 deg; YOLOv5 defect detection over
  six defect classes trained on 1317 images. No printing of any kind is reported.
  Overlap: braces by friction like the fin_ray entry Angled Fin Ray strut friction-lock,
  and its wall-conformal foot face overlaps pad_tread (knurled TPU) and pad_core (conforming
  contact liner). bio_scale_mm is the bore the brace spans, taken straight from the
  source, not an anatomy. Value of this brick: it names the reaction-force problem
  that any gripper-mounted scraper working inside a corner has to solve.'
provenance:
  query: grout cleaning robot
  seed: k007
  source: s2
  worker: k007
  batch: 4
---

# Opposed-wall pressing brace

Organism: none (pressing mechanism of a sewer cleaning robot mobile platform).

Structure. Two synchronised linear actuators push opposed shoes outward from the chassis so both feet bear on the pipe wall at once, turning the bore into a two-point constraint around the vehicle, and the same actuators re-track as the bore size changes. Ahead of them sits a 3-DoF arm whose two pitch joints are also driven by double linear actuators.

Function. It stops the platform slipping on a wet sewer invert and absorbs the reaction of cutting, chipping and grinding, so the tool can load a hard deposit instead of pushing the robot backwards. It also lets one vehicle work across a wide range of bore sizes.

Mechanism. Bracing sets the normal force from actuator force rather than from vehicle weight, so holding power scales with what the strut delivers and not with gravity or wheel friction. For a gripper brick the analogue is a pair of compliant TPU feet either side of a scraper: the jaw opens, the feet jam against the two faces that form an inside corner, and the scraper is then free to push into the corner. A purely passive printed version works, because jaw opening sets the brace force through the compliance of the feet and strut.

Scale: organism 280 to 780 mm; proposed brick 40 to 120 mm.

References:
- Sewer Cleaning Robot: A Visually Assisted Cleaning Robot for Sewers (2025), doi:10.3390/app15073426

Notes. Read in full to the 20k-character cap; the experimental section was never reached. Measured and reported values: sewers 280-780 mm; robot 1210 mm long; mass 43 kg in the text and 42 kg in Table 1, stainless steel construction; 50 m operating cable with auto-spooling; five linear actuators total, arm pitch joints on 400 mm stroke double actuators, pressing mechanism on two actuators driven by one dual-synchronous 24 V driver over RS485; 48 V hollow roll motor with +/-180 deg range; 48 V waterproof end-effector motor 1400 W continuous and 3000 rpm maximum with a 30 A peak driver; two pinhole cameras 1920x1080 at 25 fps with a 6 mm F1.4 fixed-focus lens, 70 deg horizontal field of view, gimbals pitching 0-90 deg; YOLOv5 defect detection over six defect classes trained on 1317 images. No printing of any kind is reported. Overlap: braces by friction like the fin_ray entry Angled Fin Ray strut friction-lock, and its wall-conformal foot face overlaps pad_tread (knurled TPU) and pad_core (conforming contact liner). bio_scale_mm is the bore the brace spans, taken straight from the source, not an anatomy. Value of this brick: it names the reaction-force problem that any gripper-mounted scraper working inside a corner has to solve.
