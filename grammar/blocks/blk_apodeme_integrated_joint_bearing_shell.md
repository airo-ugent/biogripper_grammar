---
id: blk_apodeme_integrated_joint_bearing_shell
name: Apodeme-integrated joint bearing shell
organism: 'Arthropoda (insect and crustacean endocuticle: apodemes and endosclerites
  invaginated from the shell)'
structure: The arthropod shell is not a hollow casing; its inside is thrown into ridges,
  cups and struts that are continuous with the cuticle and carry the muscle attachments,
  joint sockets and ligament anchors. RealDexUMI follows the same pattern with a single
  shell that integrates actuator seats, finger mounts and screw holes without separate
  support brackets.
function: It gives a thin external shell the internal anchorage a vertebrate buys
  with a separate skeleton, at almost no extra mass, and keeps every attachment on
  the load path. In a hand module this is what makes an 11-degree dexterous hand light
  enough to be worn for hours.
mechanism: 'Because bosses and bearings grow out of the wall rather than being fastened
  to it, there is no bracket interface to loosen and no second tolerance stack, and
  material is placed only where a joint or actuator loads the shell. Wall thickness
  then follows local stress instead of the worst case, so mass falls while stiffness
  holds. YUBI reaches the same rule from the print side: its support grip is printed
  as one piece with the jaw geometry and doubles as the load-bearing fulcrum.'
bio_scale_mm:
- 2.0
- 25.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- YUBI gripper structure, including the integrated support grip that acts as the mechanical
  fulcrum, 3D-printed parts, process unstated, Ohkawa et al. 2026 (arXiv 2606.10244)
actuation:
- passive
parameters:
- name: shell wall thickness
  min: 1.2
  max: 4.0
  unit: mm
  note: proposal for PETG or PLA; the sources give no wall dimensions
- name: boss height grown above the wall
  min: 2
  max: 8
  unit: mm
  note: proposal for an integral bearing or actuator-seat boss
- name: fastener boss outer diameter
  min: 6
  max: 12
  unit: mm
  note: proposal; must give the printed thread enough pull-out area
- name: finger-mount to actuator-seat spacing
  min: 10
  max: 30
  unit: mm
  note: proposal; RealDexUMI names both functions as integrated but gives no dimensions
- name: internal rib spacing
  min: 8
  max: 25
  unit: mm
  note: proposal for ribs running to the load path, as in an apodeme ridge
- name: module mass target
  min: 200
  max: 700
  unit: g
  note: 'sourced endpoints: YUBI gripper 200 g; RealDexUMI 11-DoF hand module 680
    g, achieved by integrating the seats into one PC shell'
references:
- doi: null
  arxiv: '2606.06033'
  title: 'RealDexUMI: A Wearable Universal Manipulation Interface for Dexterous Robot
    Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2606.10244'
  title: 'YUBI: Yielding Universal Bidigital Interface for Bimanual Dexterous Manipulation
    at Scale'
  year: 2026
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.9
status: verified
restricted: false
notes: 'Overlap: closest existing cards are blk_parallel_carpal_shell_with_hollow_bore,
  blk_articulated_primate_palm_carpus and blk_kirigami_cut_pattern_finger_shell, all
  shells, plus the hub brick palm. None of them states the attachment rule of growing
  actuator, joint and fastener anchors out of the wall as one piece, and none cites
  a servo-integrated hand that quantifies the mass this saves, which is why this card
  is worth promoting for the grammar''s hub and root family. RealDexUMI''s own shell
  is machined polycarbonate rather than printed, so the only print evidence is YUBI''s
  printed structure and the process is unstated, keeping it out of fdm_evidence. The
  biological scale is the size range of an arthropod apodeme framework across small
  to large insects and crustaceans; it is an estimate, as no session source gives
  it. All mm ranges are print-template proposals except the module masses.'
provenance:
  query: Universal Manipulation Interface
  seed: v008
  source: arxiv
  worker: v008
  batch: 2
---

# Apodeme-integrated joint bearing shell

Organism: Arthropoda (insect and crustacean endocuticle: apodemes and endosclerites invaginated from the shell).

Structure. The arthropod shell is not a hollow casing; its inside is thrown into ridges, cups and struts that are continuous with the cuticle and carry the muscle attachments, joint sockets and ligament anchors. RealDexUMI follows the same pattern with a single shell that integrates actuator seats, finger mounts and screw holes without separate support brackets.

Function. It gives a thin external shell the internal anchorage a vertebrate buys with a separate skeleton, at almost no extra mass, and keeps every attachment on the load path. In a hand module this is what makes an 11-degree dexterous hand light enough to be worn for hours.

Mechanism. Because bosses and bearings grow out of the wall rather than being fastened to it, there is no bracket interface to loosen and no second tolerance stack, and material is placed only where a joint or actuator loads the shell. Wall thickness then follows local stress instead of the worst case, so mass falls while stiffness holds. YUBI reaches the same rule from the print side: its support grip is printed as one piece with the jaw geometry and doubles as the load-bearing fulcrum.

Scale: organism 2 to 25 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- YUBI gripper structure, including the integrated support grip that acts as the mechanical fulcrum, 3D-printed parts, process unstated, Ohkawa et al. 2026 (arXiv 2606.10244)

References:
- RealDexUMI: A Wearable Universal Manipulation Interface for Dexterous Robot Learning (2026), arXiv:2606.06033
- YUBI: Yielding Universal Bidigital Interface for Bimanual Dexterous Manipulation at Scale (2026), arXiv:2606.10244

Notes. Overlap: closest existing cards are blk_parallel_carpal_shell_with_hollow_bore, blk_articulated_primate_palm_carpus and blk_kirigami_cut_pattern_finger_shell, all shells, plus the hub brick palm. None of them states the attachment rule of growing actuator, joint and fastener anchors out of the wall as one piece, and none cites a servo-integrated hand that quantifies the mass this saves, which is why this card is worth promoting for the grammar's hub and root family. RealDexUMI's own shell is machined polycarbonate rather than printed, so the only print evidence is YUBI's printed structure and the process is unstated, keeping it out of fdm_evidence. The biological scale is the size range of an arthropod apodeme framework across small to large insects and crustaceans; it is an estimate, as no session source gives it. All mm ranges are print-template proposals except the module masses.
