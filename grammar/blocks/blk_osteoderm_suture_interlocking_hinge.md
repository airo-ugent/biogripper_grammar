---
id: blk_osteoderm_suture_interlocking_hinge
name: Osteoderm suture interlocking hinge
organism: Dasypus novemcinctus (nine-banded armadillo)
structure: The five dermal shields of the carapace meet one another along seams rather
  than as one fused tube, and the plates within a shield abut edge to edge as mineralization
  spreads asynchronously across the shield. The functional unit is a seam and the
  two stiff margins that meet at it.
function: Joins separate armour shields into a single protective carapace while leaving
  the trunk free to flex at the seams, and lets the skeleton grow and mineralize plate
  by plate instead of all at once.
mechanism: Where two stiff margins interdigitate, the interface can slide past itself
  in one sense of rotation but the digits bear on one another in the other, so bending
  stiffness and the angle at which motion stops differ by sign. A soft layer between
  the digits keeps the joint open at small angles and then closes onto hard contact,
  giving a free hinge followed by a sharp stiffness rise at a designed angle. Put
  three or four of these in a chain and the brick is limp when it is laid onto a surface
  and near-rigid the moment a tendon or the host jaw pulls the chain taut.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: suture_wavelength_mm
  min: 3
  max: 12
  unit: mm
  note: pitch of one digit pair along the seam; fine pitch = more, softer engagement
    steps
- name: suture_amplitude_mm
  min: 0.8
  max: 4
  unit: mm
  note: depth of interdigitation; the larger of amplitude or overlap sets the lock
    angle
- name: digit_count
  min: 3
  max: 9
  unit: count
  note: interdigitations across the width of the joint; load-sharing rather than a
    single stopper
- name: interlayer_mm
  min: 0.4
  max: 2
  unit: mm
  note: soft skin between the digits; its thickness sets the free-bend window
- name: engage_angle_deg
  min: 10
  max: 45
  unit: deg
  note: rotation at which digits bear; design target, no source value
- name: margin_thickness_mm
  min: 1.2
  max: 4
  unit: mm
  note: stiff wall thickness of each shield margin
- name: stiffness_ratio
  min: 2
  max: 10
  unit: ratio
  note: locked-versus-free bending stiffness the seam should reach; tune amplitude
    and interlayer to hit it
- name: joint_width_mm
  min: 8
  max: 30
  unit: mm
  note: seam length across the finger
references:
- doi: 10.1002/jmor.10475
  arxiv: null
  title: Osteoderm morphology and development in the nine-banded armadillo, Dasypus
    novemcinctus (Mammalia, Xenarthra, Cingulata)
  year: 2006
  resolved: true
- doi: 10.7717/peerj.4066/fig-8
  arxiv: null
  title: 'Figure 8: Plots illustrating osteoderm count, variation, and linear measurements
    across the transverse osteoderm rows.'
  year: null
  resolved: true
tags:
- stiffen
- lock
- scrape
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_brittle_star_lock / brick intervertebral (a geometric boss-and-recess
  that engages beyond a set rotation, already promoted) and brick flexure; the difference
  to test is the distributed interdigitating seam, which gives asymmetric stiffness
  in the two bend directions in one printed part instead of a single central stopper.
  The curator may well merge this into intervertebral as a variant rather than promote
  a new brick. CAUTION ON EVIDENCE: the abstract I was given states only that the
  pectoral, banded and pelvic shields ''articulate to form the carapace'' and that
  ossification spreads craniomedially then caudally and laterally. It does not describe
  the seam as interdigitating, so the suture geometry here is my inference from ''articulate''
  plus ''discrete assemblages'' and must be checked against the full text or a morphological
  source before any of it is drawn. bio_scale_mm [10, 60] is an estimate for a seam
  plus its two margins; no dimension appears in the abstract, and 10.7717/peerj.4066/fig-8
  and fig-12 are cited as pointers to where osteoderm counts and linear measurements
  do exist (I saw only their captions). print_scale_mm [15, 60]: 15 mm for a single
  joint pair on a fingertip link, 60 mm for a three-joint wrist or finger chain; digits
  3-12 mm because a sub-millimetre interlock is not printable reliably on a 0.4 mm
  nozzle in TPU. Plain print argument: print the two margins in PETG or PLA and the
  seam as a monolithic TPU web, or print the whole hinge in TPU 95A and rely on the
  thick-thin contrast; the engagement is geometry, so no insert or assembly is strictly
  required.'
provenance:
  query: armadillo osteoderm flexible armour
  seed: s045
  source: crossref
  worker: s045
  batch: 1
---

# Osteoderm suture interlocking hinge

Organism: Dasypus novemcinctus (nine-banded armadillo).

Structure. The five dermal shields of the carapace meet one another along seams rather than as one fused tube, and the plates within a shield abut edge to edge as mineralization spreads asynchronously across the shield. The functional unit is a seam and the two stiff margins that meet at it.

Function. Joins separate armour shields into a single protective carapace while leaving the trunk free to flex at the seams, and lets the skeleton grow and mineralize plate by plate instead of all at once.

Mechanism. Where two stiff margins interdigitate, the interface can slide past itself in one sense of rotation but the digits bear on one another in the other, so bending stiffness and the angle at which motion stops differ by sign. A soft layer between the digits keeps the joint open at small angles and then closes onto hard contact, giving a free hinge followed by a sharp stiffness rise at a designed angle. Put three or four of these in a chain and the brick is limp when it is laid onto a surface and near-rigid the moment a tendon or the host jaw pulls the chain taut.

Scale: organism 10 to 60 mm; proposed brick 15 to 60 mm.

References:
- Osteoderm morphology and development in the nine-banded armadillo, Dasypus novemcinctus (Mammalia, Xenarthra, Cingulata) (2006), doi:10.1002/jmor.10475
- Figure 8: Plots illustrating osteoderm count, variation, and linear measurements across the transverse osteoderm rows. (None), doi:10.7717/peerj.4066/fig-8

Notes. Overlaps blk_brittle_star_lock / brick intervertebral (a geometric boss-and-recess that engages beyond a set rotation, already promoted) and brick flexure; the difference to test is the distributed interdigitating seam, which gives asymmetric stiffness in the two bend directions in one printed part instead of a single central stopper. The curator may well merge this into intervertebral as a variant rather than promote a new brick. CAUTION ON EVIDENCE: the abstract I was given states only that the pectoral, banded and pelvic shields 'articulate to form the carapace' and that ossification spreads craniomedially then caudally and laterally. It does not describe the seam as interdigitating, so the suture geometry here is my inference from 'articulate' plus 'discrete assemblages' and must be checked against the full text or a morphological source before any of it is drawn. bio_scale_mm [10, 60] is an estimate for a seam plus its two margins; no dimension appears in the abstract, and 10.7717/peerj.4066/fig-8 and fig-12 are cited as pointers to where osteoderm counts and linear measurements do exist (I saw only their captions). print_scale_mm [15, 60]: 15 mm for a single joint pair on a fingertip link, 60 mm for a three-joint wrist or finger chain; digits 3-12 mm because a sub-millimetre interlock is not printable reliably on a 0.4 mm nozzle in TPU. Plain print argument: print the two margins in PETG or PLA and the seam as a monolithic TPU web, or print the whole hinge in TPU 95A and rely on the thick-thin contrast; the engagement is geometry, so no insert or assembly is strictly required.
