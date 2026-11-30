---
id: blk_rolled_multilayer_strip_finger_wall
name: Rolled multilayer strip finger wall
organism: none; the finger wall of a paper origami gripper, a sheet rolled into a
  multilayer cylinder
structure: The finger is not a solid link but a strip rolled into a multi-turn cylinder,
  so the wall is built up from m layers of sheet of thickness t, total wall h = t
  x m, around an outside diameter D. In the gripper the two rolled fingers meet each
  other when closed.
function: 'For the device: finger rigidity dominates how heavy an object the grip
  can carry, and rolling a limp sheet into a tube is what lets a 5 g gripper hold
  a 130 g object. The same geometry stays compliant in-plane while carrying bending
  load, so a wrapped finger can still conform to a curved surface.'
mechanism: 'Circularising the strip moves material off the neutral axis: the second
  area moment of the wall is I = pi h^3 r / 12 + pi h r^3 (eq. 8), which with h =
  t x m and r = (D - h)/2 becomes eq. 9, so extra turns and larger diameter both raise
  stiffness, the h^3 term favouring layers and the r^3 term favouring diameter. Stiffness
  k was measured from the initial slope of three-point bend curves over an 80 mm span
  (delta = P l^3 / 48 E I) and matched the analytical solution, and the authors report
  a correlation between finger stiffness and gripping performance.'
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Multilayer cylindrical fingers formed by inkjet-printing folding solution over the
  full sheet of plotter-cut paper, no filament (Okamoto 2024)
- Three-point bending fixture and load platform 3D printed, process and material unstated
  (Okamoto 2024)
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: sheet_t_mm
  min: 0.068
  max: 0.131
  unit: mm
  note: single-layer thickness tested (67.9-131 um paper); a printed PETG/PLA strip
    layer would be 0.4-1.2 mm
- name: layers_m
  min: 1
  max: 7
  unit: '-'
  note: seven rolled structures were prepared at different sheet thickness; wall build-up
    h = t x m
- name: wall_h_mm
  min: 0.068
  max: 0.9
  unit: mm
  note: h = t x m as built; printed equivalent 0.8-3 mm
- name: outside_d_mm
  min: 15
  max: 60
  unit: mm
  note: D not legible in the extract (Table 2 is image-only); range proposed for a
    cobot finger roll
- name: bend_span_mm
  min: 80
  max: 80
  unit: mm
  note: fulcrum distance l used for the stiffness measurement
- name: E_gpa
  min: 10.1
  max: 10.1
  unit: GPa
  note: paper tensile modulus used in eq. (10)-(12); PETG near 2 GPa so a printed
    roll needs more turns or larger D
- name: finger_len_mm
  min: 30
  max: 120
  unit: mm
  note: rolled length inferred from the A4 pattern and the 80 mm test span
references:
- doi: 10.1109/lra.2024.3376972
  arxiv: null
  title: Paper-Based Bistable Origami Gripper to Make Quadcopters Multi-Functional
  year: 2024
  resolved: true
- doi: 10.1541/ieejsmas.146.223
  arxiv: null
  title: A Perspective of Self-Folding Paper Technologies for Origami-Based Functional
    Devices
  year: 2026
  resolved: true
tags:
- stiffen
- grasp
- wrap
- conform
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'Reported measured content is the analytical second-area-moment model (eq.
  8-9, r = (D-h)/2, h = t x m) validated against three-point bending at 80 mm span,
  20 mm/min, 20 um sampling, 500 N cell, E = 10.1 GPa, plus the gripper result that
  a 5 g body holds 130 g (about 1.28 N, my conversion). Individual k and I values
  are in figures and tables beyond the extract, so none are quoted numerically. No
  filament print for this mechanism in any hit, hence empty fdm_evidence; confidence
  stays high because a spiral-wound or nested-ring printed ribbon is routine FDM geometry.
  Overlap: functionally different from library flexure and return_strip (hinge/antagonist
  strips, not load-path stiffening) and from pad_core (soft internal lattice); it
  competes with wrist_waterbomb (constant-force tapered waterbomb panel) for the same
  stiffness-per-mass job but needs no crease pattern. print_scale_mm 30-80 mm chosen
  as a fingertip-to-phalanx wall that a printed strip can wrap in 2-6 turns.'
provenance:
  query: bistable origami gripper printed
  seed: s018
  source: openalex
  worker: s018
  batch: 4
---

# Rolled multilayer strip finger wall

Organism: none; the finger wall of a paper origami gripper, a sheet rolled into a multilayer cylinder.

Structure. The finger is not a solid link but a strip rolled into a multi-turn cylinder, so the wall is built up from m layers of sheet of thickness t, total wall h = t x m, around an outside diameter D. In the gripper the two rolled fingers meet each other when closed.

Function. For the device: finger rigidity dominates how heavy an object the grip can carry, and rolling a limp sheet into a tube is what lets a 5 g gripper hold a 130 g object. The same geometry stays compliant in-plane while carrying bending load, so a wrapped finger can still conform to a curved surface.

Mechanism. Circularising the strip moves material off the neutral axis: the second area moment of the wall is I = pi h^3 r / 12 + pi h r^3 (eq. 8), which with h = t x m and r = (D - h)/2 becomes eq. 9, so extra turns and larger diameter both raise stiffness, the h^3 term favouring layers and the r^3 term favouring diameter. Stiffness k was measured from the initial slope of three-point bend curves over an 80 mm span (delta = P l^3 / 48 E I) and matched the analytical solution, and the authors report a correlation between finger stiffness and gripping performance.

Scale: organism 30 to 120 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Multilayer cylindrical fingers formed by inkjet-printing folding solution over the full sheet of plotter-cut paper, no filament (Okamoto 2024)
- Three-point bending fixture and load platform 3D printed, process and material unstated (Okamoto 2024)

References:
- Paper-Based Bistable Origami Gripper to Make Quadcopters Multi-Functional (2024), doi:10.1109/lra.2024.3376972
- A Perspective of Self-Folding Paper Technologies for Origami-Based Functional Devices (2026), doi:10.1541/ieejsmas.146.223

Notes. Reported measured content is the analytical second-area-moment model (eq. 8-9, r = (D-h)/2, h = t x m) validated against three-point bending at 80 mm span, 20 mm/min, 20 um sampling, 500 N cell, E = 10.1 GPa, plus the gripper result that a 5 g body holds 130 g (about 1.28 N, my conversion). Individual k and I values are in figures and tables beyond the extract, so none are quoted numerically. No filament print for this mechanism in any hit, hence empty fdm_evidence; confidence stays high because a spiral-wound or nested-ring printed ribbon is routine FDM geometry. Overlap: functionally different from library flexure and return_strip (hinge/antagonist strips, not load-path stiffening) and from pad_core (soft internal lattice); it competes with wrist_waterbomb (constant-force tapered waterbomb panel) for the same stiffness-per-mass job but needs no crease pattern. print_scale_mm 30-80 mm chosen as a fingertip-to-phalanx wall that a printed strip can wrap in 2-6 turns.
