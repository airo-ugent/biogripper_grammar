---
id: blk_in_plane_prestressed_hair_clip_snap
name: In-plane prestressed hair-clip snap ribbon
organism: none, bistable hair clip abstracted as a kinked prestressed ribbon; the
  source also cites snapping organisms (Dionaea flytrap lobe, Impatiens seedpod, Esox
  pike strike) without dimensions
structure: A slender ribbon of film - two straight segments L1 (core end) and L2 (far
  end) of lengths 12.5 mm and 75 mm in the modelled case, about 15 mm wide, 0.381
  mm thick - kinked in its own plane by an angle theta and then assembled by forcing
  its two free ends together and pinning them, as on a hair clip. The assembly leaves
  the ribbon in-plane prestressed and pre-buckled, held in a dome-like 3D shape. The
  authors built versions in plastic and steel film, paper and carbon-fibre/epoxy.
function: A two-state latch that converts slow energy loading into one fast reversible
  shape change, released in tens of milliseconds with an audible snap; in the source
  it drives aquatic propulsion 2-3 times faster than an otherwise identical monostable
  structure, and the abstract also claims it inspires a finger-like soft gripper.
mechanism: 'Pinning the ends of the kinked ribbon prestresses it; loading it further
  makes the slender ribbon fail by lateral-torsional buckling and snap through to
  the mirrored state, releasing stored elastic energy in several to tens of milliseconds
  and overshooting into oscillation that dissipates the excess. The out-of-plane bending
  angle at the tip depends ONLY on the dimensionless shape factors theta and gamma_s
  = L2/L1, not on Young''s modulus, ribbon length, width or thickness, so the mechanism
  is scale-free - the stated enabler for moving it up or down into printed brick sizes.
  Thickness does change the absolute energy: doubling the wall leaves the swing angle
  and the dimensionless energy gap untouched but multiplies the barrier about eight-fold,
  and the snap time scales as (2l)^2 / (t sqrt(E/rho)) from the source''s Eq. 3.'
bio_scale_mm:
- 0.381
- 175.0
print_scale_mm:
- 50.0
- 175.0
fdm_evidence: []
other_print_evidence:
- Hollow fish-head carrier with cast ballast, process unstated ('3D-printed'), on
  pneumatic and motor-driven hair-clip robots, Xiong et al. 2022
actuation:
- pneumatic
- servo
- passive
parameters:
- name: kink_angle_theta_deg
  min: -23.5
  max: 20
  unit: deg
  note: theta = 10 and 20 in the characterisation, -3 for the pneumatic fish, -23.5
    for the motor fish; increasing theta raises the energy barrier and the pressure
    needed to snap
- name: segment_ratio_L2_over_L1
  min: 2
  max: 6
  unit: '-'
  note: gamma_s; one of only two shape numbers that set the swing amplitude
- name: total_ribbon_length_mm
  min: 174
  max: 175
  unit: mm
  note: 2l = 2(L1+L2) for both fish robots
- name: core_segment_L1_mm
  min: 12.5
  max: 29
  unit: mm
  note: 12.5 mm stated directly (h/L1 = 15 mm/12.5 mm, gamma_s = 6); 29 mm is my division
    of the motor fish's 174 mm total at gamma_s = 2, derived not quoted
- name: width_over_L1
  min: 1.2
  max: 1.2
  unit: '-'
  note: h/L1 = 15 mm / 12.5 mm in the modelled geometry
- name: wall_thickness_mm
  min: 0.381
  max: 0.762
  unit: mm
  note: body film in the two fish; 0.127-0.191 mm for the riveted caudal fin; doubling
    thickness gives about 8x the energy barrier at the same swing angle
- name: tip_bending_angle_deg
  min: 34
  max: 39
  unit: deg
  note: 'psi_l: 39 deg for the pneumatic ribbon, 34 deg for the motor one (total swing
    2 psi_l = 68 deg); error of the analytic estimate about 5% against experiment'
- name: snap_time_ms
  min: 16
  max: 68
  unit: ms
  note: measured 40 ms plastic (t 0.381 mm, E 1.73 GPa, rho 1.2 g/cm3) and 16 ms steel
    (t 0.254 mm, E about 200 GPa), Eq. 3 giving 67 ms and 24 ms; theory 68 ms for
    the pneumatic fish body, 34 ms for the motor one, and 17 ms in air versus 50 ms
    in water for the same motor ribbon
references:
- doi: null
  arxiv: '2206.14867'
  title: Pre-stressed Bi-stable Hair Clip Mechanism for Faster Swimming Robots
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- brush
- capture
confidence: 0.62
status: verified
restricted: false
notes: 'All measurements are from the source: snap times 40 ms (plastic film) and
  16 ms (steel) with angular speeds 4e3 and 14e3 deg/s, theory 67 ms and 24 ms; energy
  barrier about 10% max error between Eq. 2 and FEM; dimensionless barrier and swing
  angle set by theta and gamma_s alone; loading stage about 5 s, release several to
  tens of ms; no force in newtons is reported anywhere in the text I read, so this
  card carries a measured TIME but no measured snap force. fdm_evidence is deliberately
  EMPTY: the ribbons were cut or bought film (plastic, steel, paper, carbon-fibre/epoxy)
  with rivet pins, and the brief forbids inferring the process; the only 3D-printed
  item is the fish head, process unstated. print_scale_mm 50-175 mm: I keep the upper
  bound at the source ribbon length because the scaling law says the swing angle is
  size-independent, and the lower bound at 50 mm since a fingertip brick must sit
  on a finger; at that length the source''s own Eq. 3 predicts a faster absolute snap,
  and a 0.4-0.8 mm printed wall is what the layer height will actually allow. My estimate,
  not the source''s: for TPU 95A (E about 3e7 Pa) the wave speed term drops roughly
  60x against the paper''s plastic, so a geometrically scaled TPU ribbon would snap
  far slower than 40 ms, while PETG or PLA at the same wall would be closer to the
  measured plastic; verify before templating. Overlap: same family as tip_bistable
  (Venus flytrap bistable leaf), and it directly overlaps the existing sources blk_prestressed_ribbon_snap_pinch_cloth_cusp
  and blk_bistable_snap_pinch_gathers_fabric_cusp; what it adds over them is a printed-size
  parameter map for theta and gamma_s, the scale-invariance law and measured snap
  times. It is NOT one of the four forbidden snap bricks: the dome one is out-of-plane
  shell snap-through, the helical one is origami, the spherical one is a rim, and
  the hummingbird one is a PVC jaw clamp - this one is in-plane prestress plus lateral-torsional
  buckling of a straight ribbon. Doubt: reproducing the assembly is the hard part,
  since the prestress exists only after the ends are pulled together and pinned, which
  for FDM means printing the ribbon flat and riveting it closed, exactly as the authors
  did.'
provenance:
  query: bistable beam gripper
  seed: s004
  source: arxiv
  worker: s004
  batch: 4
---

# In-plane prestressed hair-clip snap ribbon

Organism: none, bistable hair clip abstracted as a kinked prestressed ribbon; the source also cites snapping organisms (Dionaea flytrap lobe, Impatiens seedpod, Esox pike strike) without dimensions.

Structure. A slender ribbon of film - two straight segments L1 (core end) and L2 (far end) of lengths 12.5 mm and 75 mm in the modelled case, about 15 mm wide, 0.381 mm thick - kinked in its own plane by an angle theta and then assembled by forcing its two free ends together and pinning them, as on a hair clip. The assembly leaves the ribbon in-plane prestressed and pre-buckled, held in a dome-like 3D shape. The authors built versions in plastic and steel film, paper and carbon-fibre/epoxy.

Function. A two-state latch that converts slow energy loading into one fast reversible shape change, released in tens of milliseconds with an audible snap; in the source it drives aquatic propulsion 2-3 times faster than an otherwise identical monostable structure, and the abstract also claims it inspires a finger-like soft gripper.

Mechanism. Pinning the ends of the kinked ribbon prestresses it; loading it further makes the slender ribbon fail by lateral-torsional buckling and snap through to the mirrored state, releasing stored elastic energy in several to tens of milliseconds and overshooting into oscillation that dissipates the excess. The out-of-plane bending angle at the tip depends ONLY on the dimensionless shape factors theta and gamma_s = L2/L1, not on Young's modulus, ribbon length, width or thickness, so the mechanism is scale-free - the stated enabler for moving it up or down into printed brick sizes. Thickness does change the absolute energy: doubling the wall leaves the swing angle and the dimensionless energy gap untouched but multiplies the barrier about eight-fold, and the snap time scales as (2l)^2 / (t sqrt(E/rho)) from the source's Eq. 3.

Scale: organism 0.381 to 175 mm; proposed brick 50 to 175 mm.

Other print evidence (not FDM):
- Hollow fish-head carrier with cast ballast, process unstated ('3D-printed'), on pneumatic and motor-driven hair-clip robots, Xiong et al. 2022

References:
- Pre-stressed Bi-stable Hair Clip Mechanism for Faster Swimming Robots (2022), arXiv:2206.14867

Notes. All measurements are from the source: snap times 40 ms (plastic film) and 16 ms (steel) with angular speeds 4e3 and 14e3 deg/s, theory 67 ms and 24 ms; energy barrier about 10% max error between Eq. 2 and FEM; dimensionless barrier and swing angle set by theta and gamma_s alone; loading stage about 5 s, release several to tens of ms; no force in newtons is reported anywhere in the text I read, so this card carries a measured TIME but no measured snap force. fdm_evidence is deliberately EMPTY: the ribbons were cut or bought film (plastic, steel, paper, carbon-fibre/epoxy) with rivet pins, and the brief forbids inferring the process; the only 3D-printed item is the fish head, process unstated. print_scale_mm 50-175 mm: I keep the upper bound at the source ribbon length because the scaling law says the swing angle is size-independent, and the lower bound at 50 mm since a fingertip brick must sit on a finger; at that length the source's own Eq. 3 predicts a faster absolute snap, and a 0.4-0.8 mm printed wall is what the layer height will actually allow. My estimate, not the source's: for TPU 95A (E about 3e7 Pa) the wave speed term drops roughly 60x against the paper's plastic, so a geometrically scaled TPU ribbon would snap far slower than 40 ms, while PETG or PLA at the same wall would be closer to the measured plastic; verify before templating. Overlap: same family as tip_bistable (Venus flytrap bistable leaf), and it directly overlaps the existing sources blk_prestressed_ribbon_snap_pinch_cloth_cusp and blk_bistable_snap_pinch_gathers_fabric_cusp; what it adds over them is a printed-size parameter map for theta and gamma_s, the scale-invariance law and measured snap times. It is NOT one of the four forbidden snap bricks: the dome one is out-of-plane shell snap-through, the helical one is origami, the spherical one is a rim, and the hummingbird one is a PVC jaw clamp - this one is in-plane prestress plus lateral-torsional buckling of a straight ribbon. Doubt: reproducing the assembly is the hard part, since the prestress exists only after the ends are pulled together and pinned, which for FDM means printing the ribbon flat and riveting it closed, exactly as the authors did.
