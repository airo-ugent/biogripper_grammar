---
id: blk_fin_ray_finger_with_form_closure_notch
name: Fin ray finger with form-closure notch
organism: Actinopterygii (ray-finned fishes), fin ray / lepidotrichia
structure: In a fish fin two outer wall membranes enclose rows of bony rays with cross-beams
  bridging between them, so the fin is a thin ribbed sheet. The printed finger copies
  that ribbing as an internal lattice between two outer walls and adds a shoulder
  notch at the tip where the part seats.
function: The ribbed fin lets a fish bend the membrane smoothly while transmitting
  muscle force to the fin edge and resisting stretch along the rays. The gripper version
  grips a plug or connector at the fingertip and pushes along the insertion axis without
  losing contact.
mechanism: Rib (infill) direction and rib density set the bulk stiffness and the position
  of the rendered remote center of compliance, which the paper shows depends on rib
  angle; a rectangular rather than V-shaped wall profile makes the tip translate instead
  of rotating as it deflects. The notch converts a friction grip into form closure
  so assembly force is carried over a small contact area. Net result is a directionally
  dependent stiffness, reported as an insertion-to-transverse ratio of 14-36, giving
  a 7.5 mm tolerance window at 1.3 m/s approach.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- Monolithic finray-effect compliant fingers with notched form-closure fingertips,
  fused deposition modeling named but the filament material not stated in the text
  read, Hartisch & Haninger 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: rib / infill direction angle
  min: null
  max: null
  unit: deg
  note: Sets the effective remote center of compliance; the numeric sweep range was
    stripped from the extracted text (math rendered blank)
- name: infill density (rib density)
  min: 20
  max: 100
  unit: '%'
  note: Lower bound from the same group's FDM flexure practice (20% infill, 2022);
    paper lists rib density as a first-order stiffness parameter
- name: layer height
  min: 0.15
  max: 0.15
  unit: mm
  note: Print setting of the companion FDM flexure study by the same authors (2022),
    not stated for the fingers
- name: wall profile form
  min: null
  max: null
  unit: null
  note: V-shaped (classical finray, enveloping) vs rectangular walls forming a parallelogram
    (translating tip, this design)
- name: fingertip form
  min: null
  max: null
  unit: null
  note: 'Five options listed: rounded top, flat top, notched rounded top, flat angled,
    notched top with contact plane'
- name: notch rotation / finger mounting angle
  min: null
  max: null
  unit: deg
  note: Notch is rotated to match the mounting angle so its contact plane is parallel
    to the grasped part; value depends on the part
- name: notch size relative to part
  min: null
  max: null
  unit: mm
  note: Oversized notch loses contact or interferes with insertion, undersized gives
    small contact area and an unstable grip; no dimension reported
- name: 'directional stiffness ratio (insertion : transverse)'
  min: 14
  max: 36
  unit: ratio
  note: Reported for the printed fingers; tolerance window 7.5 mm and approach speed
    1.3 m/s follow from it
references:
- doi: null
  arxiv: '2307.15589'
  title: High-speed electrical connector assembly by structured compliance in a finray-effect
    gripper
  year: 2023
  resolved: true
tags:
- grasp
- conform
- stiffen
- reach
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: fin_ray / blk_fin_ray and blk_fish_fin_ray_crossbeam_conforming_finger
  (same organism, enveloping V-shape). What this card adds: an inverted use of the
  finray effect (fingertip grip, not enveloping), a remote center of compliance located
  by rib angle rather than by a linkage, form-closure notch, and a measured directional
  stiffness ratio 14-36 with 7.5 mm tolerance at 1.3 m/s. bio_scale_mm is NOT source-reported
  - the paper gives no fish dimension; 10-100 mm is my estimate for a fin of a small
  ray-finned fish and should be replaced from a zoology source. print_scale_mm 40-90
  mm is my proposal (no finger dimension in the read text), chosen as a cobot fingertip
  finger long enough to reach into a socket while leaving the inserted part free.
  The FDM fingers'' filament is not named in the text I read (20 kchar truncation),
  so the evidence line says so rather than inferring TPU/PETG; the same group''s 2022
  flexure paper (arXiv 2203.07130) shows PLA/Tough PLA/ABS and flexible copolyester
  ribs work, but warns that printed ribs are not isotropic and that a stiffness model
  assuming isotropy missed the transverse direction by 68-74% - expect the same in
  a TPU/PETG finger and tune rib angle empirically. Relevant to the cleaning use case:
  a notched compliant fingertip is also a media-carrying tip (sponge/wipe pocket)
  that can still push along one axis.'
provenance:
  query: remote center compliance
  seed: t006
  source: arxiv
  worker: t006
  batch: 2
---

# Fin ray finger with form-closure notch

Organism: Actinopterygii (ray-finned fishes), fin ray / lepidotrichia.

Structure. In a fish fin two outer wall membranes enclose rows of bony rays with cross-beams bridging between them, so the fin is a thin ribbed sheet. The printed finger copies that ribbing as an internal lattice between two outer walls and adds a shoulder notch at the tip where the part seats.

Function. The ribbed fin lets a fish bend the membrane smoothly while transmitting muscle force to the fin edge and resisting stretch along the rays. The gripper version grips a plug or connector at the fingertip and pushes along the insertion axis without losing contact.

Mechanism. Rib (infill) direction and rib density set the bulk stiffness and the position of the rendered remote center of compliance, which the paper shows depends on rib angle; a rectangular rather than V-shaped wall profile makes the tip translate instead of rotating as it deflects. The notch converts a friction grip into form closure so assembly force is carried over a small contact area. Net result is a directionally dependent stiffness, reported as an insertion-to-transverse ratio of 14-36, giving a 7.5 mm tolerance window at 1.3 m/s approach.

Scale: organism 10 to 100 mm; proposed brick 40 to 90 mm.

FDM evidence:
- Monolithic finray-effect compliant fingers with notched form-closure fingertips, fused deposition modeling named but the filament material not stated in the text read, Hartisch & Haninger 2023

References:
- High-speed electrical connector assembly by structured compliance in a finray-effect gripper (2023), arXiv:2307.15589

Notes. OVERLAP: fin_ray / blk_fin_ray and blk_fish_fin_ray_crossbeam_conforming_finger (same organism, enveloping V-shape). What this card adds: an inverted use of the finray effect (fingertip grip, not enveloping), a remote center of compliance located by rib angle rather than by a linkage, form-closure notch, and a measured directional stiffness ratio 14-36 with 7.5 mm tolerance at 1.3 m/s. bio_scale_mm is NOT source-reported - the paper gives no fish dimension; 10-100 mm is my estimate for a fin of a small ray-finned fish and should be replaced from a zoology source. print_scale_mm 40-90 mm is my proposal (no finger dimension in the read text), chosen as a cobot fingertip finger long enough to reach into a socket while leaving the inserted part free. The FDM fingers' filament is not named in the text I read (20 kchar truncation), so the evidence line says so rather than inferring TPU/PETG; the same group's 2022 flexure paper (arXiv 2203.07130) shows PLA/Tough PLA/ABS and flexible copolyester ribs work, but warns that printed ribs are not isotropic and that a stiffness model assuming isotropy missed the transverse direction by 68-74% - expect the same in a TPU/PETG finger and tune rib angle empirically. Relevant to the cleaning use case: a notched compliant fingertip is also a media-carrying tip (sponge/wipe pocket) that can still push along one axis.
