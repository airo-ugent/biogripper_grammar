---
id: blk_marker_field_slip_sensing_fingertip_dome
name: Marker-field slip-sensing fingertip dome
organism: Homo sapiens (fingertip tactile end-organ field read through skin deformation);
  no organism named by the source
structure: A soft hemispherical shell about 21 mm in radius whose inner face carries
  a dense field of two-colour markers - the reported build packs 400 markers onto
  that hemisphere, two superimposed colour filters each. A camera inside the finger
  looks at the marker layer through the shell and reconstructs the three-dimensional
  deformation field at the contact.
function: 'It turns the slip, surface-feature and friction information that vision
  cannot reach into an image: colour mixing encodes the membrane''s normal deformation
  and centroid motion gives its lateral deformation, so incipient slip is visible
  before the object moves. During wiping this is the signal that tells the controller
  the pad has begun to skid and the cleaning media is being pushed rather than dragged.'
mechanism: Tangential and normal tractions at the contact deform the elastomer, displacing
  and stretching the marker field beneath it. Subtractive colour mixing between the
  two filters resolves each marker's out-of-plane displacement while centroid detection
  resolves in-plane motion, giving a dense regular deformation map instead of one
  force estimate. The reported consequence is a threefold gain in accuracy when finding
  object curvature against earlier implementations of the same idea.
bio_scale_mm:
- 8.0
- 18.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'Hemispherical tactile fingertip: multi-colour additive manufacturing of the superimposed
  two-colour marker filters plus silicone casting of the dome shell, 400 markers on
  a 21 mm radius hemisphere; the printer process is not stated in the abstract, Scharff,
  Boonstra, Willemet and Lin 2021'
actuation:
- passive
- host_jaw
parameters:
- name: Dome radius
  min: 21
  max: 21
  unit: mm
  note: source-built size of the hemisphere carrying the marker field
- name: Marker count per dome
  min: 400
  max: 400
  unit: count
  note: source reports 400 markers on the 21 mm hemisphere, allowing regular and dense
    deformation measurement
- name: Marker spacing
  min: 2
  max: 3
  unit: mm
  note: derived by us from 400 markers over roughly 2,800 mm squared of hemispherical
    surface
- name: Colour channels per marker
  min: 2
  max: 2
  unit: count
  note: two superimposed filters; subtractive mixing encodes the normal deformation
- name: Curvature recovery accuracy gain
  min: 3
  max: 3
  unit: x
  note: threefold increase over previous implementations; the source gives no absolute
    error
- name: Shell wall thickness
  min: null
  max: null
  unit: mm
  note: not in the abstract; must be set so the cast skin shears with the surface
    yet survives abrasion during wiping
references:
- doi: 10.1109/robosoft54090.2022.9762136
  arxiv: '2112.05536'
  title: Rapid manufacturing of color-based hemispherical soft tactile fingertips
  year: 2021
  resolved: true
- doi: null
  arxiv: '2003.13165'
  title: In-Hand Object-Dynamics Inference using Tactile Fingertips
  year: 2020
  resolved: true
- doi: 10.14722/ndss.2024.24618
  arxiv: '2404.09214'
  title: 'PrintListener: Uncovering the Vulnerability of Fingerprint Authentication
    via the Finger Friction Sound'
  year: 2024
  resolved: true
tags:
- grasp
- brush
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Included as the friction readout that the other three cards need: friction
  you cannot gate, sense or hold is useless for wiping, and this is the seed''s only
  source with a mould-and-cast print route. Overlaps blk_sensorised_soft_fingertip_dome
  and blk_fully_printed_tactile_fingertip_sensor, so it should be folded into whichever
  of those already carries an optical dome rather than promoted as a new brick; what
  it adds is the 21 mm radius with 400 two-colour markers and the threefold curvature
  gain, i.e. a density target for a printed template. Not FDM evidence: the process
  is unstated multi-colour additive manufacturing plus silicone casting in a printed
  mould, so the filament part of a real version would be the mould, the marker disc
  and the shell behind it. The dome is also a liability in the cleaning mission -
  an exposed elastomer optical face will be scuffed by the media and the surfaces
  being wiped, which no source here addresses. arXiv 2404.09214 is cited only for
  the friction-sound readout alternative, arXiv 2003.13165 for multi-fingertip tactile
  force sensing used to estimate friction by driving to slip.'
provenance:
  query: fingertip friction
  seed: g007
  source: arxiv
  worker: g007
  batch: 3
---

# Marker-field slip-sensing fingertip dome

Organism: Homo sapiens (fingertip tactile end-organ field read through skin deformation); no organism named by the source.

Structure. A soft hemispherical shell about 21 mm in radius whose inner face carries a dense field of two-colour markers - the reported build packs 400 markers onto that hemisphere, two superimposed colour filters each. A camera inside the finger looks at the marker layer through the shell and reconstructs the three-dimensional deformation field at the contact.

Function. It turns the slip, surface-feature and friction information that vision cannot reach into an image: colour mixing encodes the membrane's normal deformation and centroid motion gives its lateral deformation, so incipient slip is visible before the object moves. During wiping this is the signal that tells the controller the pad has begun to skid and the cleaning media is being pushed rather than dragged.

Mechanism. Tangential and normal tractions at the contact deform the elastomer, displacing and stretching the marker field beneath it. Subtractive colour mixing between the two filters resolves each marker's out-of-plane displacement while centroid detection resolves in-plane motion, giving a dense regular deformation map instead of one force estimate. The reported consequence is a threefold gain in accuracy when finding object curvature against earlier implementations of the same idea.

Scale: organism 8 to 18 mm; proposed brick 25 to 45 mm.

Other print evidence (not FDM):
- Hemispherical tactile fingertip: multi-colour additive manufacturing of the superimposed two-colour marker filters plus silicone casting of the dome shell, 400 markers on a 21 mm radius hemisphere; the printer process is not stated in the abstract, Scharff, Boonstra, Willemet and Lin 2021

References:
- Rapid manufacturing of color-based hemispherical soft tactile fingertips (2021), doi:10.1109/robosoft54090.2022.9762136
- In-Hand Object-Dynamics Inference using Tactile Fingertips (2020), arXiv:2003.13165
- PrintListener: Uncovering the Vulnerability of Fingerprint Authentication via the Finger Friction Sound (2024), doi:10.14722/ndss.2024.24618

Notes. Included as the friction readout that the other three cards need: friction you cannot gate, sense or hold is useless for wiping, and this is the seed's only source with a mould-and-cast print route. Overlaps blk_sensorised_soft_fingertip_dome and blk_fully_printed_tactile_fingertip_sensor, so it should be folded into whichever of those already carries an optical dome rather than promoted as a new brick; what it adds is the 21 mm radius with 400 two-colour markers and the threefold curvature gain, i.e. a density target for a printed template. Not FDM evidence: the process is unstated multi-colour additive manufacturing plus silicone casting in a printed mould, so the filament part of a real version would be the mould, the marker disc and the shell behind it. The dome is also a liability in the cleaning mission - an exposed elastomer optical face will be scuffed by the media and the surfaces being wiped, which no source here addresses. arXiv 2404.09214 is cited only for the friction-sound readout alternative, arXiv 2003.13165 for multi-fingertip tactile force sensing used to estimate friction by driving to slip.
