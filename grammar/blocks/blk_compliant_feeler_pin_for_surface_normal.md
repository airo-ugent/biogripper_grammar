---
id: blk_compliant_feeler_pin_for_surface_normal
name: Compliant feeler pin for surface normal
organism: none (engineered sensing mount; the source names no organism)
structure: 'Three parts in one stack: a purpose-built three-axis force/torque sensor,
  a single compliant contact pin that touches the workpiece ahead of the tool, and
  a data-acquisition board with automatic weight compensation, carried on a six-axis
  industrial robot (Ahmad 2023, abstract).'
function: Reads how deep the surface is and how far the tool axis leans from the local
  surface normal in real time, with no prior geometric model of the part, so the arm
  can be re-postured to hold the tool perpendicular as it travels over unknown curved
  and concave surfaces.
mechanism: The contact load bends the compliant pin, and the three force and torque
  components resolve that bend into a depth deviation and two tilt deviations; a pose-correction
  algorithm uses them to set the standoff distance and the perpendicularity while
  the robot follows the surface. Reported maximum average errors are 0.13 mm in depth
  and 0.64 degrees in angle.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: depth deviation error, maximum average
  min: 0.13
  max: 0.13
  unit: mm
  note: reported for the six-axis robot surface-tracking trials
- name: angle deviation error, maximum average
  min: 0.64
  max: 0.64
  unit: deg
  note: reported for the same trials
- name: contact pin length
  min: null
  max: null
  unit: mm
  note: not reported at abstract level; sets the bending compliance and the reachable
    standoff
- name: contact pin diameter and tip radius
  min: null
  max: null
  unit: mm
  note: not reported; the tip radius trades point contact against digging into the
    cloth or media
- name: pin protrusion ahead of the working pad
  min: null
  max: null
  unit: mm
  note: not reported; the feeler must touch before the wiping surface does
- name: normal-direction stiffness of the pin
  min: null
  max: null
  unit: N/mm
  note: not reported; a printed pin would be tuned by wall thickness and length rather
    than by material
references:
- doi: 10.1109/jsen.2022.3226492
  arxiv: null
  title: Design of a Compliant Robotic End-Effector Tool for Normal Contact Estimation
  year: 2023
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the feeler-ahead-of-the-pad idea is already in blk_follicle_mounted_vibrissa_edge_feeler
  (biology: a whisker in a follicle sensing an edge); this card adds the engineered
  version with numbers - 0.13 mm depth and 0.64 deg normal-tilt accuracy on an unknown
  surface - which is the quantity a wrist brick needs to decide whether a printed
  probe plus a wrist load cell is worth the stack height. Also adjacent to blk_necked_mushroom_contact_tilt_tolerance
  (passive tilt tolerance rather than measured tilt). EVIDENCE: no print evidence;
  the abstract says the tool was ''indigenously developed'' but never states printing,
  so both evidence lists are empty - the cantilever pin itself prints trivially in
  PETG as a solid cone or tapered post, which is the plain mechanical argument for
  printability. SCALES: bio_scale_mm [30, 80] mm is a scout estimate for a feeler
  post standing off a gripper face, not a source figure - flag for the curator; print_scale_mm
  [40, 90] mm covers the printed pin and its seat, with the three-axis sensor left
  as bought-in hardware. TASK FIT: keeping a cloth perpendicular to a concave bowl
  wall, a pipe crown or an inside corner is the difference between wiping and skidding,
  and this is a sensor-side rather than structure-side mechanism. DOUBTS: abstract-level
  only; half the mechanism (F/T sensor, DAQ) is not printable, so as a brick this
  is a wrist-cartridge cavity and a tapered pin, not a self-contained element. Lower
  confidence for that reason.'
provenance:
  query: compliant end effector wiping force surface
  seed: r152
  source: s2
  worker: r152
  batch: 2
---

# Compliant feeler pin for surface normal

Organism: none (engineered sensing mount; the source names no organism).

Structure. Three parts in one stack: a purpose-built three-axis force/torque sensor, a single compliant contact pin that touches the workpiece ahead of the tool, and a data-acquisition board with automatic weight compensation, carried on a six-axis industrial robot (Ahmad 2023, abstract).

Function. Reads how deep the surface is and how far the tool axis leans from the local surface normal in real time, with no prior geometric model of the part, so the arm can be re-postured to hold the tool perpendicular as it travels over unknown curved and concave surfaces.

Mechanism. The contact load bends the compliant pin, and the three force and torque components resolve that bend into a depth deviation and two tilt deviations; a pose-correction algorithm uses them to set the standoff distance and the perpendicularity while the robot follows the surface. Reported maximum average errors are 0.13 mm in depth and 0.64 degrees in angle.

Scale: organism 30 to 80 mm; proposed brick 40 to 90 mm.

References:
- Design of a Compliant Robotic End-Effector Tool for Normal Contact Estimation (2023), doi:10.1109/jsen.2022.3226492

Notes. OVERLAP: the feeler-ahead-of-the-pad idea is already in blk_follicle_mounted_vibrissa_edge_feeler (biology: a whisker in a follicle sensing an edge); this card adds the engineered version with numbers - 0.13 mm depth and 0.64 deg normal-tilt accuracy on an unknown surface - which is the quantity a wrist brick needs to decide whether a printed probe plus a wrist load cell is worth the stack height. Also adjacent to blk_necked_mushroom_contact_tilt_tolerance (passive tilt tolerance rather than measured tilt). EVIDENCE: no print evidence; the abstract says the tool was 'indigenously developed' but never states printing, so both evidence lists are empty - the cantilever pin itself prints trivially in PETG as a solid cone or tapered post, which is the plain mechanical argument for printability. SCALES: bio_scale_mm [30, 80] mm is a scout estimate for a feeler post standing off a gripper face, not a source figure - flag for the curator; print_scale_mm [40, 90] mm covers the printed pin and its seat, with the three-axis sensor left as bought-in hardware. TASK FIT: keeping a cloth perpendicular to a concave bowl wall, a pipe crown or an inside corner is the difference between wiping and skidding, and this is a sensor-side rather than structure-side mechanism. DOUBTS: abstract-level only; half the mechanism (F/T sensor, DAQ) is not printable, so as a brick this is a wrist-cartridge cavity and a tapered pin, not a self-contained element. Lower confidence for that reason.
