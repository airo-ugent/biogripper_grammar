---
id: blk_finger_flexor_sheath_annular_pulleys
name: Finger flexor sheath annular pulleys
organism: Homo sapiens (human finger flexor sheath)
structure: 'A fibro-osseous tunnel over the phalanges: thick ring-like annular bands
  (A2 over the proximal phalanx, A4 over the middle phalanx) alternating with thinner
  cruciate bands, each annular band bound to bone and crossing the joint line. The
  printed analogue is a row of small separate guide blocks screwed or snapped onto
  the face of each segment, plus a terminal guide at the fingertip.'
function: Holds the flexor tendon against the bone during flexion so tendon tension
  becomes joint rotation instead of the tendon bowstringing away from the joint, and
  keeps the tendon aligned over the arc of motion.
mechanism: Each band fixes the moment arm at a small constant value, so a given tendon
  excursion produces a predictable joint angle and the force stays perpendicular to
  the segment. Spacing the bands sets the tendon path; the terminal guide removes
  cable slip. Because the guides are separate parts, they can be replaced after wear
  without rebuilding the finger.
bio_scale_mm:
- 4.0
- 45.0
print_scale_mm:
- 4.0
- 16.0
fdm_evidence:
- Seven external cable-guide pieces per segment plus a fingertip locking guide, PLA
  (with nylon cable), Al-Hadithi 2026
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: guides_per_segment
  min: 7
  max: 7
  unit: count
  note: 'Al-Hadithi 2026: seven independent guiding elements per segment, plus a final
    fingertip guide that locks the cable path'
- name: guide_spacing
  min: null
  max: null
  unit: mm
  note: Not reported; anatomically the two loaded annular bands sit over the mid-proximal
    and mid-middle phalanx, i.e. one per segment rather than evenly spaced
- name: moment_arm
  min: 3
  max: 8
  unit: mm
  note: Distance from joint axis to the routed tendon. My proposal, no source number;
    a small fixed arm is the whole point of the pulley
- name: guide_bore_diameter
  min: null
  max: null
  unit: mm
  note: Cable is nylon, gauge not reported in the fetched text; size the bore to the
    chosen cord
- name: wrap_angle_per_guide
  min: 60
  max: 180
  unit: deg
  note: My proposal; more wrap holds the cable but adds friction, and the source deliberately
    leaves the cable locally exposed to cut friction
- name: attachment_method
  min: null
  max: null
  unit: text
  note: Miniature screws in the source; a printed snap/press fit is the version worth
    templating so no metal fastener is needed
references:
- doi: 10.3390/electronics15040848
  arxiv: null
  title: Design and Experimental Validation of a 3D-Printed Hybrid Soft Robotic Gripper
    for Delicate Object Manipulation
  year: 2026
  resolved: true
tags:
- grasp
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: this is a source card for route (registry family tendon, biology
  ''intersegmental muscle bands'', currently no source card) and it is also the cable-fixing
  half of spool. Not a duplicate of flexure or dxl_joint. The mechanism is worth a
  brick because Al-Hadithi 2026 chose external guides specifically to avoid the embedded-channel
  routing of SpiRob and to make wear parts replaceable, which is exactly the maintenance
  argument for a printed hand. Anatomy (A2/A4 annular pulleys, cruciate bands) is
  from my own knowledge, not from any hit in this seed - the single reference here
  is the printed guide array. Confidence is high because a 4-16 mm PLA/PETG hook is
  a trivial print; the risk is wear of the printed bore against nylon cord, which
  the source only claims is ''adequate for the low actuation loads''. Small print
  scale chosen from the source''s own part size (a guide mounted on one segment of
  a four-segment finger).'
provenance:
  query: Dynamixel servo gripper design 3D printed
  seed: s163
  source: s2
  worker: s163
  batch: 1
---

# Finger flexor sheath annular pulleys

Organism: Homo sapiens (human finger flexor sheath).

Structure. A fibro-osseous tunnel over the phalanges: thick ring-like annular bands (A2 over the proximal phalanx, A4 over the middle phalanx) alternating with thinner cruciate bands, each annular band bound to bone and crossing the joint line. The printed analogue is a row of small separate guide blocks screwed or snapped onto the face of each segment, plus a terminal guide at the fingertip.

Function. Holds the flexor tendon against the bone during flexion so tendon tension becomes joint rotation instead of the tendon bowstringing away from the joint, and keeps the tendon aligned over the arc of motion.

Mechanism. Each band fixes the moment arm at a small constant value, so a given tendon excursion produces a predictable joint angle and the force stays perpendicular to the segment. Spacing the bands sets the tendon path; the terminal guide removes cable slip. Because the guides are separate parts, they can be replaced after wear without rebuilding the finger.

Scale: organism 4 to 45 mm; proposed brick 4 to 16 mm.

FDM evidence:
- Seven external cable-guide pieces per segment plus a fingertip locking guide, PLA (with nylon cable), Al-Hadithi 2026

References:
- Design and Experimental Validation of a 3D-Printed Hybrid Soft Robotic Gripper for Delicate Object Manipulation (2026), doi:10.3390/electronics15040848

Notes. Overlap: this is a source card for route (registry family tendon, biology 'intersegmental muscle bands', currently no source card) and it is also the cable-fixing half of spool. Not a duplicate of flexure or dxl_joint. The mechanism is worth a brick because Al-Hadithi 2026 chose external guides specifically to avoid the embedded-channel routing of SpiRob and to make wear parts replaceable, which is exactly the maintenance argument for a printed hand. Anatomy (A2/A4 annular pulleys, cruciate bands) is from my own knowledge, not from any hit in this seed - the single reference here is the printed guide array. Confidence is high because a 4-16 mm PLA/PETG hook is a trivial print; the risk is wear of the printed bore against nylon cord, which the source only claims is 'adequate for the low actuation loads'. Small print scale chosen from the source's own part size (a guide mounted on one segment of a four-segment finger).
