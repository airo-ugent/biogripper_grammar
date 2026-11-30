---
id: blk_spatial_four_bar_orbital_wiping_tip
name: Spatial four-bar orbital wiping tip
organism: None surveyed (engineered spatial linkage for a sewing looper)
structure: 'A four-bar loop whose two output joints are not revolute: the coupler
  meets the output bar through a spherical pair and the output bar sits in a cylindrical
  pair on the frame, so that bar can both swing about its own axis and slide along
  it. As a brick: a fingertip carrier bolted to a floating bar that rides a printed
  ball socket and a printed bore.'
function: In the machine a single rotating input makes the looper tip run a closed
  spatial ellipse, dipping through a needle loop and returning, which is the working
  motion; for a gripper the same orbit is a continuous small wiping-scraping path
  carried by one motor, and the axial slide lets the tip press into and out of a groove.
mechanism: 'The crank drives the coupler in its plane; the spherical joint absorbs
  the out-of-plane rotation while the cylindrical joint converts part of the same
  input rotation into travel along the output axis, so oscillation and reciprocation
  superpose at the tip. The design targets were an axial reciprocation of about 4.5
  mm, a swing of about 15 deg and a 20 mm distance between limit positions, all obtained
  from one continuous crank rotation. The tilt between output axis and frame (alpha23)
  is the controlling parameter: at 30 deg no usable closed path forms, at 90 deg the
  required trajectory is met, while the crank and coupler lengths only widen or narrow
  the ellipse.'
bio_scale_mm:
- 4.5
- 20.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: tip axial reciprocation stroke S
  min: 4.5
  max: 15
  unit: mm
  note: source design target about 4.5 mm; upper value is the scaled brick proposal
- name: output swing angle theta
  min: 15
  max: 40
  unit: deg
  note: source target about 15 deg about the output bar axis
- name: tip distance between limit positions L
  min: 20
  max: 60
  unit: mm
  note: source target about 20 mm; scaled up for a printed carrier arm
- name: output-axis tilt alpha23
  min: 60
  max: 90
  unit: deg
  note: 30 deg fails to form a trajectory, 90 deg satisfies the requirement (full
    text)
- name: frame tilt alpha30
  min: 0
  max: 90
  unit: deg
  note: reported as positively correlated with trajectory shape, i.e. the main shape
    dial after alpha23
- name: crank length L0 and coupler length L1
  min: null
  max: null
  unit: mm
  note: 'reported as weak factors: increasing them narrows then widens the ellipse,
    so leave them free for the template'
- name: spherical joint clearance
  min: 0.2
  max: 0.6
  unit: mm
  note: proposed printed ball-and-socket radial clearance, not from the source
references:
- doi: 10.5194/ms-15-269-2024
  arxiv: null
  title: Optimal design and experiments of a novel bobbin thread-hooking mechanism
    with RRSC (revolute–revolute–spherical–cylindrical) spatial four-bar linkage
  year: 2024
  resolved: true
tags:
- wipe
- scrape
- brush
- clean
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: nearest existing brick is blk_peaucellier_straight_line_pinch_joint,
  also an engineered linkage with no organism; this is the first spatial (out-of-plane)
  linkage in the library and the only one that turns a single crank into a 3-D orbital
  path at the tip, which is what a wiping or scraping brick needs. Only ONE reference:
  the abstract plus roughly the first half of the open-access full text were read;
  the fetched text was cut off before the prototype parameter table, so the exact
  link lengths are unknown and the ranges above are the four stated optimisation targets
  plus the two qualitative influence laws. The prototype was MACHINED and tested with
  a high-speed camera, never printed, so both evidence lists are empty. bio_scale_mm
  here is the machine''s own functional envelope (4.5-20 mm looper tip motion), not
  an organism measurement, and print_scale_mm scales that envelope to a finger-length
  carrier. Confidence 0.55 because FDM ball sockets and cylindrical guides wear and
  bind; suggest printing the socket in TPU or the bar in PETG with the pair replaceable
  as a wear brick. A curator may prefer to park this as an engineering brick rather
  than a biological one, since the seed supplies no organism for it.'
provenance:
  query: crossed four-bar linkage finger mechanism
  seed: k008
  source: s2
  worker: k008
  batch: 2
---

# Spatial four-bar orbital wiping tip

Organism: None surveyed (engineered spatial linkage for a sewing looper).

Structure. A four-bar loop whose two output joints are not revolute: the coupler meets the output bar through a spherical pair and the output bar sits in a cylindrical pair on the frame, so that bar can both swing about its own axis and slide along it. As a brick: a fingertip carrier bolted to a floating bar that rides a printed ball socket and a printed bore.

Function. In the machine a single rotating input makes the looper tip run a closed spatial ellipse, dipping through a needle loop and returning, which is the working motion; for a gripper the same orbit is a continuous small wiping-scraping path carried by one motor, and the axial slide lets the tip press into and out of a groove.

Mechanism. The crank drives the coupler in its plane; the spherical joint absorbs the out-of-plane rotation while the cylindrical joint converts part of the same input rotation into travel along the output axis, so oscillation and reciprocation superpose at the tip. The design targets were an axial reciprocation of about 4.5 mm, a swing of about 15 deg and a 20 mm distance between limit positions, all obtained from one continuous crank rotation. The tilt between output axis and frame (alpha23) is the controlling parameter: at 30 deg no usable closed path forms, at 90 deg the required trajectory is met, while the crank and coupler lengths only widen or narrow the ellipse.

Scale: organism 4.5 to 20 mm; proposed brick 30 to 90 mm.

References:
- Optimal design and experiments of a novel bobbin thread-hooking mechanism with RRSC (revolute–revolute–spherical–cylindrical) spatial four-bar linkage (2024), doi:10.5194/ms-15-269-2024

Notes. OVERLAP: nearest existing brick is blk_peaucellier_straight_line_pinch_joint, also an engineered linkage with no organism; this is the first spatial (out-of-plane) linkage in the library and the only one that turns a single crank into a 3-D orbital path at the tip, which is what a wiping or scraping brick needs. Only ONE reference: the abstract plus roughly the first half of the open-access full text were read; the fetched text was cut off before the prototype parameter table, so the exact link lengths are unknown and the ranges above are the four stated optimisation targets plus the two qualitative influence laws. The prototype was MACHINED and tested with a high-speed camera, never printed, so both evidence lists are empty. bio_scale_mm here is the machine's own functional envelope (4.5-20 mm looper tip motion), not an organism measurement, and print_scale_mm scales that envelope to a finger-length carrier. Confidence 0.55 because FDM ball sockets and cylindrical guides wear and bind; suggest printing the socket in TPU or the bar in PETG with the pair replaceable as a wear brick. A curator may prefer to park this as an engineering brick rather than a biological one, since the seed supplies no organism for it.
