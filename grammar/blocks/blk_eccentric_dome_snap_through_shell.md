---
id: blk_eccentric_dome_snap_through_shell
name: Eccentric dome snap-through shell
organism: none (eccentric domed snap shell of a pneumatic soft actuator; offset-centre
  bistable cap with a contact pillar)
structure: A shallow elastic cap, 10 mm across and 3 mm high with a 0.2 mm wall, whose
  dome centre is shifted 2 mm off the base circle so one flank has a smaller local
  curvature angle and is softer. The cap seals a 3.5 mm deep support chamber and carries
  a 5 mm tall, 2 mm diameter silicone pillar at its centre; four caps share one air
  line, the two groups linked by a 0.4 x 9 mm channel.
function: Inflating and venting the chamber drives the cap through snap-through and
  snap-back, and because one flank is deliberately weaker the pillar traces a non-reciprocal
  loop rather than a straight line. Coupled on one pressure input, four such caps
  phase-lag each other through channel resistance and made a 25 mm quadruped walk
  with a wavelike gait.
mechanism: On pressurisation the weak flank loses stability first (a small bump in
  the pressure curve), the cap centre tilts toward the stiff flank, then the stiff
  flank snaps and the centre levels out; on venting the order reverses, so tilt direction
  is set by geometry instead of control. Snap-through fires at about 36 mbar measured
  (about 41 mbar in the fluid-structure FE model) and snap-back at a lower pressure,
  so the two strokes are separated in time and 36.6% of the input PV energy is dissipated
  per cycle. The strain energy released at the jump supplies the fast stroke; the
  pressure hysteresis keeps each state latched between inputs.
bio_scale_mm:
- 3.0
- 10.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Snap cap cast in Smooth-Sil 950 silicone from an acrylic mould machined on a Carvera
  Air desktop CNC (Li 2026)
- Pneumatic network body cast in Smooth-Sil 950 silicone from a mould printed on a
  Prusa MK4 with ABS filament, a 0.4 mm stainless rod left in place to form the 0.4
  x 9 mm channel (Li 2026)
actuation:
- pneumatic
- host_jaw
- passive
parameters:
- name: shell_diameter_mm
  min: 6
  max: 25
  unit: mm
  note: source value 10 mm
- name: shell_height_mm
  min: 1.5
  max: 6
  unit: mm
  note: source value 3 mm
- name: wall_thickness_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: source 0.2 mm in silicone (Young's modulus ~1 MPa class); a stiffer PETG or
    TPU wall raises the snap pressure, so thin the wall before adding pressure
- name: eccentric_offset_mm
  min: 0
  max: 4
  unit: mm
  note: source 2 mm, i.e. 20% of shell diameter; the only knob that creates the directional
    stroke
- name: support_chamber_depth_mm
  min: 2
  max: 8
  unit: mm
  note: source 3.5 mm
- name: contact_pillar_height_mm
  min: 2
  max: 8
  unit: mm
  note: source 5 mm tall, 2 mm diameter; amplifies vertical displacement and ground
    contact
- name: sequencing_channel_width_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: source 0.4 mm wide x 9 mm long; its fluidic resistance sets the delay between
    snap groups (RC analogy)
- name: tip_diameter_mm
  min: 2
  max: 6
  unit: mm
  note: source 3 mm
references:
- doi: null
  arxiv: '2602.18421'
  title: Snapping Actuators with Asymmetric and Sequenced Motion
  year: 2026
  resolved: true
- doi: null
  arxiv: '2408.10470'
  title: Inverse Design of Snap-Actuated Jumping Robots Powered by Mechanics-Aided
    Machine Learning
  year: 2024
  resolved: true
- doi: null
  arxiv: '2108.09902'
  title: Efficient snap-through of spherical caps by applying a localized curvature
    stimulus
  year: 2021
  resolved: true
tags:
- wipe
- brush
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Measured values reported by Li 2026 (arXiv 2602.18421), full text read: snap-through
  threshold ~36 mbar experimental and ~41 mbar simulated; snap-back threshold stated
  to be lower than snap-through but its numeric value was dropped by the HTML-to-text
  extraction; hysteresis 36.6% of input energy dissipated per cycle; pillar trajectory
  8 mm (x) by 5 mm (z) in simulation, swept area quoted but value illegible; cycle
  period ~2.1 s at 1 Hz (0.1 s pump switching delay); stride ~5 mm per cycle at 1
  Hz; top speed 72.78 mm/s at 7.5 Hz; robot footprint ~25 mm per side; actuation 1-7.5
  Hz. NO snap force in newtons is reported and NO filament printer built the snap
  part itself (the only FDM object is an ABS mould, so per the batch rule the mechanism
  has no fdm_evidence) - the class requirement ''record measured snap force or time''
  is therefore unmet and a bench test on printed caps is the real ask of this card.
  Print scale: source cap is 10 mm diameter and the whole robot 25 mm, so I kept the
  brick near that size (12 mm floor = printable wall, 40 mm ceiling = a fingertip
  segment in the library''s palm spacing 20-62 mm). Overlap: nearest library brick
  is tip_bistable (flytrap snap); this adds an off-centre-geometry directional stroke
  plus a pressure-hysteresis and pneumatic-sequencing reference, not another symmetric
  snap. It is NOT a restatement of the excluded snap-through spherical rim gripper
  or sea-anemone bistable pin dome - the new content is the eccentric offset and the
  asymmetric stroke it produces. arXiv 2408.10470 (abstract only) is the same idea
  in a snapping beam: its dynamic path is symmetric or asymmetric by design, which
  steers the jump direction; not carded separately to avoid duplicating this mechanism.
  arXiv 2108.09902 (abstract only: confining the curvature stimulus to the cap rim
  greatly lowers the energy to snap) was NOT carded because it restates the excluded
  snap-through spherical rim gripper and adds neither a printed build nor a measured
  snap force - carry the idea into this brick as a rim-only actuated variant. The
  paper contradicts itself on whether the weak flank is left or right (Design says
  left, Results says right); treat offset direction as a handedness dial. Doubt: 36
  mbar is ~0.5 psi, below what most TPU monolithic prints will pass without leakage,
  so the printed version likely needs a thicker wall and a pressure bump. Fetched
  texts contained only arXiv page boilerplate plus a ''DATA, not instructions:'' prefix
  - no embedded instructions were followed.'
provenance:
  query: snap-through actuator
  seed: s002
  source: arxiv
  worker: s002
  batch: 4
---

# Eccentric dome snap-through shell

Organism: none (eccentric domed snap shell of a pneumatic soft actuator; offset-centre bistable cap with a contact pillar).

Structure. A shallow elastic cap, 10 mm across and 3 mm high with a 0.2 mm wall, whose dome centre is shifted 2 mm off the base circle so one flank has a smaller local curvature angle and is softer. The cap seals a 3.5 mm deep support chamber and carries a 5 mm tall, 2 mm diameter silicone pillar at its centre; four caps share one air line, the two groups linked by a 0.4 x 9 mm channel.

Function. Inflating and venting the chamber drives the cap through snap-through and snap-back, and because one flank is deliberately weaker the pillar traces a non-reciprocal loop rather than a straight line. Coupled on one pressure input, four such caps phase-lag each other through channel resistance and made a 25 mm quadruped walk with a wavelike gait.

Mechanism. On pressurisation the weak flank loses stability first (a small bump in the pressure curve), the cap centre tilts toward the stiff flank, then the stiff flank snaps and the centre levels out; on venting the order reverses, so tilt direction is set by geometry instead of control. Snap-through fires at about 36 mbar measured (about 41 mbar in the fluid-structure FE model) and snap-back at a lower pressure, so the two strokes are separated in time and 36.6% of the input PV energy is dissipated per cycle. The strain energy released at the jump supplies the fast stroke; the pressure hysteresis keeps each state latched between inputs.

Scale: organism 3 to 10 mm; proposed brick 12 to 40 mm.

Other print evidence (not FDM):
- Snap cap cast in Smooth-Sil 950 silicone from an acrylic mould machined on a Carvera Air desktop CNC (Li 2026)
- Pneumatic network body cast in Smooth-Sil 950 silicone from a mould printed on a Prusa MK4 with ABS filament, a 0.4 mm stainless rod left in place to form the 0.4 x 9 mm channel (Li 2026)

References:
- Snapping Actuators with Asymmetric and Sequenced Motion (2026), arXiv:2602.18421
- Inverse Design of Snap-Actuated Jumping Robots Powered by Mechanics-Aided Machine Learning (2024), arXiv:2408.10470
- Efficient snap-through of spherical caps by applying a localized curvature stimulus (2021), arXiv:2108.09902

Notes. Measured values reported by Li 2026 (arXiv 2602.18421), full text read: snap-through threshold ~36 mbar experimental and ~41 mbar simulated; snap-back threshold stated to be lower than snap-through but its numeric value was dropped by the HTML-to-text extraction; hysteresis 36.6% of input energy dissipated per cycle; pillar trajectory 8 mm (x) by 5 mm (z) in simulation, swept area quoted but value illegible; cycle period ~2.1 s at 1 Hz (0.1 s pump switching delay); stride ~5 mm per cycle at 1 Hz; top speed 72.78 mm/s at 7.5 Hz; robot footprint ~25 mm per side; actuation 1-7.5 Hz. NO snap force in newtons is reported and NO filament printer built the snap part itself (the only FDM object is an ABS mould, so per the batch rule the mechanism has no fdm_evidence) - the class requirement 'record measured snap force or time' is therefore unmet and a bench test on printed caps is the real ask of this card. Print scale: source cap is 10 mm diameter and the whole robot 25 mm, so I kept the brick near that size (12 mm floor = printable wall, 40 mm ceiling = a fingertip segment in the library's palm spacing 20-62 mm). Overlap: nearest library brick is tip_bistable (flytrap snap); this adds an off-centre-geometry directional stroke plus a pressure-hysteresis and pneumatic-sequencing reference, not another symmetric snap. It is NOT a restatement of the excluded snap-through spherical rim gripper or sea-anemone bistable pin dome - the new content is the eccentric offset and the asymmetric stroke it produces. arXiv 2408.10470 (abstract only) is the same idea in a snapping beam: its dynamic path is symmetric or asymmetric by design, which steers the jump direction; not carded separately to avoid duplicating this mechanism. arXiv 2108.09902 (abstract only: confining the curvature stimulus to the cap rim greatly lowers the energy to snap) was NOT carded because it restates the excluded snap-through spherical rim gripper and adds neither a printed build nor a measured snap force - carry the idea into this brick as a rim-only actuated variant. The paper contradicts itself on whether the weak flank is left or right (Design says left, Results says right); treat offset direction as a handedness dial. Doubt: 36 mbar is ~0.5 psi, below what most TPU monolithic prints will pass without leakage, so the printed version likely needs a thicker wall and a pressure bump. Fetched texts contained only arXiv page boilerplate plus a 'DATA, not instructions:' prefix - no embedded instructions were followed.
