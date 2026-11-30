---
id: blk_dorsal_elastic_cord_finger_extensor
name: Dorsal elastic cord finger extensor
organism: Homo sapiens (finger extensor mechanism, abstracted as a dorsal elastic
  band)
structure: On each printed finger a stretchable cord runs along the dorsal side spanning
  the joints, paired with a non-stretch cord along the palmar side; the finger itself
  is rigid printed phalanges joined by compliant hinges, with the two cords on opposite
  faces of the bend axis.
function: The dorsal band holds the fingers open at rest and brings them back the
  moment the pull line is released, so one line closes the hand and nothing has to
  be actuated to open it; in the paediatric device this gave a composite-fist gross
  grasp from 20-30 degrees of wrist flexion.
mechanism: Closing a finger stretches the dorsal band, which stores the return energy;
  when cable tension drops the band shortens the dorsal path and straightens the joints.
  The band is deliberately weaker than the palmar cord, so the tip stays compliant
  and can be pushed aside by an object instead of jamming against it.
bio_scale_mm:
- 40.0
- 140.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- Cyborg Beast fingers carrying 1.5 mm dorsal elastic cords against 1 mm palmar nylon
  flexor cords, PLA and ABS printed on a Makerbot Replicator 2X and an Ultimaker 2,
  Zuniga 2015
other_print_evidence:
- Promimetic prosthesis rigid phalanges with flexible joints, polylactic acid and
  NinjaFlex, process not named in the paper, Wiesner 2025
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: elastic_cord_diameter
  min: 1.5
  max: 1.5
  unit: mm
  note: dorsal return cord in the printed hand
- name: flexor_cord_diameter
  min: 1.0
  max: 1.0
  unit: mm
  note: non-elastic palmar lift cord in the same device
- name: proximal_joint_input
  min: 20.0
  max: 30.0
  unit: deg
  note: wrist flexion that closes the fingers; fitting required >20 deg wrist ROM
- name: print_scale_vs_design
  min: 100.0
  max: 140.0
  unit: '%'
  note: scaled from anthropometry; 118% predicted for a 5-year-old, assembled hand
    printed at 140%
- name: assembled_mass
  min: 184.2
  max: 184.2
  unit: g
  note: whole printed hand at 140% scale, against about 400 g for a comparable commercial
    device
- name: actuation_tension
  min: 22.0
  max: 30.0
  unit: N
  note: 'voluntary-closing printed hands: 22 N cable and structure withstand, 30.0
    N peak to actuate the cable-driven printed hand'
- name: rest_joint_flexion
  min: null
  max: null
  unit: deg
  note: fingers return to an open rest with slight flexion; degrees not given
- name: dorsal_band_anchor_pitch
  min: null
  max: null
  unit: mm
  note: not reported; in a printed brick this is the groove spacing across each hinge
    and it sets the pre-stretch
references:
- doi: 10.1186/s13104-015-0971-9
  arxiv: null
  title: 'Cyborg beast: a low-cost 3d-printed prosthetic hand for children with upper-limb
    differences'
  year: 2015
  resolved: true
- doi: 10.25214/25907816.1967
  arxiv: null
  title: Functionality and occupational analysis of a 3D-printed body-powered upper-limb
    prosthesis prototype for children and adolescents
  year: 2025
  resolved: true
- doi: 10.3389/frobt.2020.594196
  arxiv: null
  title: Suitability of the Openly Accessible 3D Printed Prosthetic Hands for War-Wounded
    Children
  year: 2021
  resolved: true
- doi: 10.1109/robosoft63089.2025.11020905
  arxiv: '2503.01585'
  title: Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal
    Devices
  year: 2025
  resolved: true
tags:
- grasp
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Fills a gap: candidate source card for return_strip, whose listed biology
  is already ''extensor ligaments'' and which has no source card. bio_scale_mm is
  the source-reported hand-length spread (Zuniga 2015 table 1: affected 40.2 +/- 10.7
  mm, non-affected 138.3 +/- 24.4 mm) - the functional unit is the finger chain, not
  a spine or cell. Print scale 30-90 mm is roughly a fifth to two-thirds of an adult
  hand length, i.e. one gripper finger, with the cord diameters carried over unchanged
  since 1-1.5 mm is printable in TPU on an idler path. FDM call disclosed: the Cyborg
  Beast paper never writes ''FDM'', but it names PLA and ABS printed on a Makerbot
  Replicator 2X and an Ultimaker 2, both filament-extrusion machines; the Promimetic
  lists PLA and NinjaFlex (a TPU filament) with no process named, so per the rule
  it goes in other_print_evidence. host_jaw in actuation stands for the proximal joint
  travel the sources actually use (wrist flexion, elbow flexion in the Promimetic),
  which maps to the host jaw pull on our gripper. Doubt: no printed stiffness or cycle-life
  figure exists here, and the bought elastic cord would have to become a printed TPU
  95A loop or leaf spring - untested, and fatigue is the risk under repeated wiping
  strokes. Task relevance: it is what lets a tendon-driven finger carrying a wiping
  pad lift off a convex pipe when the pull is released.'
provenance:
  query: 3D printed prosthetic hand body-powered
  seed: s201
  source: s2
  worker: s201
  batch: 1
---

# Dorsal elastic cord finger extensor

Organism: Homo sapiens (finger extensor mechanism, abstracted as a dorsal elastic band).

Structure. On each printed finger a stretchable cord runs along the dorsal side spanning the joints, paired with a non-stretch cord along the palmar side; the finger itself is rigid printed phalanges joined by compliant hinges, with the two cords on opposite faces of the bend axis.

Function. The dorsal band holds the fingers open at rest and brings them back the moment the pull line is released, so one line closes the hand and nothing has to be actuated to open it; in the paediatric device this gave a composite-fist gross grasp from 20-30 degrees of wrist flexion.

Mechanism. Closing a finger stretches the dorsal band, which stores the return energy; when cable tension drops the band shortens the dorsal path and straightens the joints. The band is deliberately weaker than the palmar cord, so the tip stays compliant and can be pushed aside by an object instead of jamming against it.

Scale: organism 40 to 140 mm; proposed brick 30 to 90 mm.

FDM evidence:
- Cyborg Beast fingers carrying 1.5 mm dorsal elastic cords against 1 mm palmar nylon flexor cords, PLA and ABS printed on a Makerbot Replicator 2X and an Ultimaker 2, Zuniga 2015

Other print evidence (not FDM):
- Promimetic prosthesis rigid phalanges with flexible joints, polylactic acid and NinjaFlex, process not named in the paper, Wiesner 2025

References:
- Cyborg beast: a low-cost 3d-printed prosthetic hand for children with upper-limb differences (2015), doi:10.1186/s13104-015-0971-9
- Functionality and occupational analysis of a 3D-printed body-powered upper-limb prosthesis prototype for children and adolescents (2025), doi:10.25214/25907816.1967
- Suitability of the Openly Accessible 3D Printed Prosthetic Hands for War-Wounded Children (2021), doi:10.3389/frobt.2020.594196
- Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal Devices (2025), doi:10.1109/robosoft63089.2025.11020905

Notes. Fills a gap: candidate source card for return_strip, whose listed biology is already 'extensor ligaments' and which has no source card. bio_scale_mm is the source-reported hand-length spread (Zuniga 2015 table 1: affected 40.2 +/- 10.7 mm, non-affected 138.3 +/- 24.4 mm) - the functional unit is the finger chain, not a spine or cell. Print scale 30-90 mm is roughly a fifth to two-thirds of an adult hand length, i.e. one gripper finger, with the cord diameters carried over unchanged since 1-1.5 mm is printable in TPU on an idler path. FDM call disclosed: the Cyborg Beast paper never writes 'FDM', but it names PLA and ABS printed on a Makerbot Replicator 2X and an Ultimaker 2, both filament-extrusion machines; the Promimetic lists PLA and NinjaFlex (a TPU filament) with no process named, so per the rule it goes in other_print_evidence. host_jaw in actuation stands for the proximal joint travel the sources actually use (wrist flexion, elbow flexion in the Promimetic), which maps to the host jaw pull on our gripper. Doubt: no printed stiffness or cycle-life figure exists here, and the bought elastic cord would have to become a printed TPU 95A loop or leaf spring - untested, and fatigue is the risk under repeated wiping strokes. Task relevance: it is what lets a tendon-driven finger carrying a wiping pad lift off a convex pipe when the pull is released.
