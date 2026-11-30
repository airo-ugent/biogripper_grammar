---
id: blk_ball_and_socket_digit_root_for_borehole
name: Ball-and-socket digit root for borehole steering
organism: Daubentonia madagascariensis (aye-aye)
structure: The long thin third digit is held on a ball-and-socket joint at its base,
  which Wang et al. credit with 360 degrees of movement; the digit itself is slender,
  flexible and multi-jointed, and the forelimb dissection by Avakian et al. confirms
  an unusually mobile manus dedicated to this one finger.
function: After the tap tells the animal where the gallery is, the same digit is pushed
  into the opening the incisors have made and steered inside it to hook out the larvae;
  the wide root mobility is what lets a straight thin finger search a cavity whose
  axis is not the axis of the arm.
mechanism: Mobility is concentrated in the root rather than distributed along the
  digit, so a slender, buckling-prone rod can be pointed anywhere inside a hemisphere
  while its shaft stays nearly straight and the insertion load stays axial. Steering
  comes from rotation at the ball plus the flexion of the two digit links, which is
  why a two-link model is enough to replay the tracked tip trajectories. The trade-off
  is that the same digit is far too gracile to load in other contexts, which is why
  the animal unloads it elsewhere (see the curl-off card).
bio_scale_mm:
- 6.0
- 15.0
print_scale_mm:
- 10.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: rotational freedom at the digit root
  min: 360
  max: 360
  unit: deg
  note: 'Wang 2024: the elongated middle finger is supported by a ball-and-socket
    joint allowing 360 degrees of movement.'
- name: steerable cone half-angle of the tip
  min: 20
  max: 45
  unit: deg
  note: Proposed template for the printed joint, below the biological 360-degree figure.
- name: ball diameter at the joint
  min: 4
  max: 10
  unit: mm
  note: Proposed; scaled to an FDM wall stack of at least 3 perimeters on a 0.4 mm
    nozzle.
- name: insertion depth into a bore
  min: 25
  max: 80
  unit: mm
  note: Proposed template; no depth in the sources.
- name: smallest bore the digit enters
  min: 5
  max: 18
  unit: mm
  note: Proposed template for larvae galleries; the sources give no opening size.
- name: tubular shaft wall thickness
  min: 1.2
  max: 4
  unit: mm
  note: Proposed; governs whether a 100 mm+ slender probe survives side load in PETG.
- name: links distal to the root
  min: 2
  max: 2
  unit: count
  note: Masurkar 2023 two-link model.
references:
- doi: 10.1101/2024.12.13.628352
  arxiv: null
  title: Unprecedented female mutation bias in aye-ayes
  year: 2024
  resolved: true
- doi: 10.1096/fasebj.2018.32.1_supplement.780.7
  arxiv: null
  title: Neurovasculature of the Upper Extremity in the Aye-aye, Daubentonia madagascariensis
  year: 2018
  resolved: true
- doi: 10.1016/j.birob.2023.100134
  arxiv: null
  title: Aye-aye middle finger kinematic modeling and motion tracking during tap-scanning
  year: 2023
  resolved: true
- doi: 10.1242/jeb.040014
  arxiv: null
  title: Hand and foot pressures in the aye-aye (Daubentonia madagascariensis) reveal
    novel biomechanical trade-offs required for walking on gracile digits
  year: 2010
  resolved: true
tags:
- reach
- grasp
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps blk_thumb_saddle_cmc_opposition_joint (the library''s finger_root),
  blk_coaxial_direct_driven_thumb_cmc and blk_decoupled_parallel_ball_pivot_wrist:
  those give opposition and wrist pointing, none gives a digit root that points a
  slender probe inside a cavity from a single 360-degree joint, and none is scoped
  to insertion through a small mouth. What this card adds is the aye-aye reference
  for a 360-degree digit root plus the paired evidence that the rod is gracile, i.e.
  steering must be at the root, not by bending a loaded shaft. bio_scale_mm [6,15]
  mm is the joint unit; it is my estimate, NOT reported by any of these sources, and
  print_scale_mm [10,25] mm is the printed ball-and-socket knuckle sized up from the
  FDM wall and ball-stack limits. Both lists of print evidence are empty: no source
  printed anything. Main risk to the 0.55 confidence is FDM tolerance on a small printed
  socket (a ball joint at 10 mm prints, but the fit degrades with the number of perimeters);
  a flexure or a PTFE-lined socket is the fallback. Wang et al. is a genomics preprint,
  cited here only for its one-paragraph functional-morphology description of the digit
  and incisors.'
provenance:
  query: aye-aye third finger foraging
  seed: c013
  source: openalex
  worker: c013
  batch: 2
---

# Ball-and-socket digit root for borehole steering

Organism: Daubentonia madagascariensis (aye-aye).

Structure. The long thin third digit is held on a ball-and-socket joint at its base, which Wang et al. credit with 360 degrees of movement; the digit itself is slender, flexible and multi-jointed, and the forelimb dissection by Avakian et al. confirms an unusually mobile manus dedicated to this one finger.

Function. After the tap tells the animal where the gallery is, the same digit is pushed into the opening the incisors have made and steered inside it to hook out the larvae; the wide root mobility is what lets a straight thin finger search a cavity whose axis is not the axis of the arm.

Mechanism. Mobility is concentrated in the root rather than distributed along the digit, so a slender, buckling-prone rod can be pointed anywhere inside a hemisphere while its shaft stays nearly straight and the insertion load stays axial. Steering comes from rotation at the ball plus the flexion of the two digit links, which is why a two-link model is enough to replay the tracked tip trajectories. The trade-off is that the same digit is far too gracile to load in other contexts, which is why the animal unloads it elsewhere (see the curl-off card).

Scale: organism 6 to 15 mm; proposed brick 10 to 25 mm.

References:
- Unprecedented female mutation bias in aye-ayes (2024), doi:10.1101/2024.12.13.628352
- Neurovasculature of the Upper Extremity in the Aye-aye, Daubentonia madagascariensis (2018), doi:10.1096/fasebj.2018.32.1_supplement.780.7
- Aye-aye middle finger kinematic modeling and motion tracking during tap-scanning (2023), doi:10.1016/j.birob.2023.100134
- Hand and foot pressures in the aye-aye (Daubentonia madagascariensis) reveal novel biomechanical trade-offs required for walking on gracile digits (2010), doi:10.1242/jeb.040014

Notes. Overlaps blk_thumb_saddle_cmc_opposition_joint (the library's finger_root), blk_coaxial_direct_driven_thumb_cmc and blk_decoupled_parallel_ball_pivot_wrist: those give opposition and wrist pointing, none gives a digit root that points a slender probe inside a cavity from a single 360-degree joint, and none is scoped to insertion through a small mouth. What this card adds is the aye-aye reference for a 360-degree digit root plus the paired evidence that the rod is gracile, i.e. steering must be at the root, not by bending a loaded shaft. bio_scale_mm [6,15] mm is the joint unit; it is my estimate, NOT reported by any of these sources, and print_scale_mm [10,25] mm is the printed ball-and-socket knuckle sized up from the FDM wall and ball-stack limits. Both lists of print evidence are empty: no source printed anything. Main risk to the 0.55 confidence is FDM tolerance on a small printed socket (a ball joint at 10 mm prints, but the fit degrades with the number of perimeters); a flexure or a PTFE-lined socket is the fallback. Wang et al. is a genomics preprint, cited here only for its one-paragraph functional-morphology description of the digit and incisors.
