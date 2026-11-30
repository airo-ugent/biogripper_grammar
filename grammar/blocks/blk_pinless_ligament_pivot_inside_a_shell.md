---
id: blk_pinless_ligament_pivot_inside_a_shell
name: Pinless ligament pivot inside a shell
organism: 'Proterochersis robusta (Late Triassic stem turtle) and extant turtles;
  body part: scapulacoracoid (pectoral girdle) suspended in the shell'
structure: The pectoral girdle is a triradiate bone whose long dorsal process and
  short acromion hang from ligaments onto the nuchal at the front of the shell and
  onto the plastron below. There is no socket, pin or facet between girdle and shell,
  and the acromion stops a small gap short of the plastron.
function: The entire shoulder girdle rotates about a vertical axis, which gives a
  shelled animal a longer stride even though its trunk cannot move.
mechanism: 'Two compliant attachments, separated in height and in plan, act as a virtual
  bearing: forelimb reaction loads enter the shell across broad fibrous contacts instead
  of a hard joint. Their combined constraint leaves exactly one soft degree of rotation.
  Keeping the dorsal process vertical holds the swinging element clear of the ribcage
  behind it.'
bio_scale_mm:
- 30.0
- 70.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: glenoid facet dihedral angle
  min: 120
  max: 120
  unit: deg
  note: the flat coracoid and scapular facets are arranged at 120 degrees to one another
    (source value)
- name: acromion length / dorsal process length
  min: 0.4
  max: 0.6
  unit: ratio
  note: acromial process only half the length of the dorsal process (source value)
- name: number of flexible shell attachments per link
  min: 2
  max: 2
  unit: count
  note: dorsal process to the nuchal, acromion to the plastron
- name: tip-to-plastron gap at the lower tether
  min: 0.5
  max: 3
  unit: mm
  note: the source says only 'a small gap'; value is my print estimate
- name: vertical separation of the two tethers
  min: 10
  max: 40
  unit: mm
  note: sets the soft rotation axis and its wobble; print estimate
- name: dorsal-process inclination from vertical
  min: 0
  max: 20
  unit: deg
  note: vertically oriented scapula, seated in front of the ribcage
- name: coracoid foramen diameter
  min: 2
  max: 8
  unit: mm
  note: a large coracoid foramen is reported; reuse it as an integral tendon eye
references:
- doi: 10.1186/1471-2148-13-266
  arxiv: null
  title: The girdles of the oldest fossil turtle, Proterochersis robusta, and the
    age of the turtle crown
  year: 2013
  resolved: true
tags:
- reach
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Read in full text. Overlap: blk_ligament_mimetic_crossed_flexure_wrist and
  blk_abducting_finger_root_hinge cover ligament-guided and abducting roots, but both
  use flexured or pinned geometry; what is new here is a yaw pivot with NO bearing
  surface at all — a virtual axis defined by two tethered compliant mounts at different
  heights, inside an intact outer shell (a link with nothing to machine, align or
  wear out). Proposed as a wrist/finger-root brick where the tendon route and the
  outer skin stay continuous while the inner link yaws. Two hard numbers survive from
  the source (120 deg facet angle, 0.5 process ratio); the rest are flagged estimates.
  bio_scale_mm: no measurement in the text for the girdle, so estimated as roughly
  a quarter of the 140-230 mm shell lengths reported elsewhere in this seed. print_scale_mm
  chosen to keep the two tether centres inside a 25-60 mm wrist envelope. No FDM or
  other print evidence in this seed, so confidence is capped by the fact that tether
  stiffness, not geometry, will set the actual axis.'
provenance:
  query: turtle shell scute suture flexibility
  seed: b032
  source: openalex
  worker: b032
  batch: 3
---

# Pinless ligament pivot inside a shell

Organism: Proterochersis robusta (Late Triassic stem turtle) and extant turtles; body part: scapulacoracoid (pectoral girdle) suspended in the shell.

Structure. The pectoral girdle is a triradiate bone whose long dorsal process and short acromion hang from ligaments onto the nuchal at the front of the shell and onto the plastron below. There is no socket, pin or facet between girdle and shell, and the acromion stops a small gap short of the plastron.

Function. The entire shoulder girdle rotates about a vertical axis, which gives a shelled animal a longer stride even though its trunk cannot move.

Mechanism. Two compliant attachments, separated in height and in plan, act as a virtual bearing: forelimb reaction loads enter the shell across broad fibrous contacts instead of a hard joint. Their combined constraint leaves exactly one soft degree of rotation. Keeping the dorsal process vertical holds the swinging element clear of the ribcage behind it.

Scale: organism 30 to 70 mm; proposed brick 25 to 60 mm.

References:
- The girdles of the oldest fossil turtle, Proterochersis robusta, and the age of the turtle crown (2013), doi:10.1186/1471-2148-13-266

Notes. Read in full text. Overlap: blk_ligament_mimetic_crossed_flexure_wrist and blk_abducting_finger_root_hinge cover ligament-guided and abducting roots, but both use flexured or pinned geometry; what is new here is a yaw pivot with NO bearing surface at all — a virtual axis defined by two tethered compliant mounts at different heights, inside an intact outer shell (a link with nothing to machine, align or wear out). Proposed as a wrist/finger-root brick where the tendon route and the outer skin stay continuous while the inner link yaws. Two hard numbers survive from the source (120 deg facet angle, 0.5 process ratio); the rest are flagged estimates. bio_scale_mm: no measurement in the text for the girdle, so estimated as roughly a quarter of the 140-230 mm shell lengths reported elsewhere in this seed. print_scale_mm chosen to keep the two tether centres inside a 25-60 mm wrist envelope. No FDM or other print evidence in this seed, so confidence is capped by the fact that tether stiffness, not geometry, will set the actual axis.
