---
id: blk_seahorse_square_ring_spiral_tail_chain
name: Seahorse square-ring spiral tail chain
organism: Hippocampus reidi (Reid's seahorse)
structure: A tail built as a chain of square prismatic rings, each ring formed from
  four L-shaped elements meeting at an amphicoelous vertebra that carries a hemal
  spine, a neural spine and two lateral processes, with 13 joints per segment (8 gliding,
  5 ball-and-socket). Ring width W and wall thickness t shrink while the skew gamma
  increases toward the tip, where the segments crowd together.
function: 'The tail is the animal''s anchor: it coils around seagrass, mangrove and
  coral to hold the whole fish in place, and it can bend ventrally for prehension,
  ventro-laterally into a helix, and dorsally when overstretched.'
mechanism: The square ring cross-section lets the chain fold in any direction while
  the ring walls still carry axial compression, and the growing per-segment skew converts
  plain folding into helical winding, so the coiled tail traces a logarithmic spiral.
  The printed build placed 33 segments with their mid-points on such a spiral (a =
  6 mm, b = 0.18, chosen so segment edges do not collide when coiled) and joined the
  segments only along the dorsal side, letting the chain extend, curl and close around
  a member. In the prototype the skeleton is a printed TPU cage embedded in a moulded
  silicone skin whose internal channel is pressurised, giving 154.5 mm of free extension
  and 11.9 N at 1.8 bar.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 26.0
- 150.0
fdm_evidence:
- TPU skeletal reinforcement of seahorse-style square ring segments (33 segments,
  first six W = 26.75 mm, t = 2.8 mm) printed by FDM and embedded in a silicone skin,
  Antonelli 2024
other_print_evidence:
- R PRO20 silicone skin with an internal pneumatic channel cast around the FDM TPU
  skeleton; mould process not stated, Antonelli 2024
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: segment_width_W
  min: null
  max: 26.75
  unit: mm
  note: first six printed segments 26.75 mm; the remaining 27 follow a decreasing
    regression whose curve is only shown graphically in the text I read
- name: segment_thickness_t
  min: null
  max: 2.8
  unit: mm
  note: wall thickness, 2.8 mm in the constant first segments, decreasing distally
- name: scale_factor_F
  min: 5
  max: 5
  unit: ratio
  note: printed width = 5 x biological width; chosen so the chain can be FDM-printed
    and assembled
- name: spiral_a
  min: 4
  max: 8
  unit: mm
  note: log-spiral scale; 6 mm adopted, 4/6/8 compared in the paper
- name: spiral_b
  min: 0.15
  max: 0.2
  unit: dimensionless
  note: cotangent of the constant polar tangential angle; 0.18 adopted to keep coiled
    segment edges from colliding
- name: n_segments
  min: 27
  max: 33
  unit: count
  note: 33 total, 6 constant plus 27 tapering
- name: joint_type_per_segment
  min: 13
  max: 13
  unit: count
  note: 'biological: 8 gliding + 5 ball-and-socket joints per segment'
- name: segment_skew_gamma
  min: null
  max: null
  unit: deg
  note: increases distally by regression (3); the fitted values were not legible in
    the fetched text
references:
- doi: 10.3390/biomimetics9050264
  arxiv: null
  title: 'Seahorse-Tail-Inspired Soft Pneumatic Actuator: Development and Experimental
    Characterization'
  year: 2024
  resolved: true
- doi: 10.1002/rob.70183
  arxiv: null
  title: Bio‐Inspired Pneumatic Modular Soft Robots
  year: 2026
  resolved: true
tags:
- wrap
- grasp
- conform
- lock
confidence: 0.7
status: parked
restricted: false
notes: 'It directly OVERLAPS `wrist` and `taper`. Its value is that it is a reference
  that printed the square-ring skeleton by FDM in TPU and that publishes coil-geometry
  numbers: scale factor 5, spiral a = 4-8 mm, b = 0.15-0.20, 6 constant + 27 tapering
  segments. CAVEAT for the curator: the actuation in this source is pneumatic (154.5
  mm at 1.8 bar, 11.9 N), which the promotion rules exclude; only the ring geometry,
  the dorsal-only link and the spiral layout are transferable to a tendon/passive
  brick, and the same paper notes that the seahorse-derived SpiRobs and square continuum
  robots are tendon-driven. Xie 2026 is cited only for the claim that a wrapping-angle
  constraint on a flexing element switches between bending and spiral deformation
  (abstract-only, McKibben-based, no printing stated). Doerfler 2023''s Table I also
  lists a seahorse robot with 3D-printed square ring segments (Holt 2017); I could
  not resolve an id for it, so it is not cited. bio_scale_mm [5, 60] mm: 5 mm is the
  implied biological ring width from W = 26.75 mm at F = 5, and 60 mm is my estimate
  of the tail length of a 144-192 mm animal - only the animal heights are stated.'
provenance:
  query: monkey tail inspired soft gripper
  seed: s011
  source: s2
  worker: s011
  batch: 1
---

# Seahorse square-ring spiral tail chain

Organism: Hippocampus reidi (Reid's seahorse).

Structure. A tail built as a chain of square prismatic rings, each ring formed from four L-shaped elements meeting at an amphicoelous vertebra that carries a hemal spine, a neural spine and two lateral processes, with 13 joints per segment (8 gliding, 5 ball-and-socket). Ring width W and wall thickness t shrink while the skew gamma increases toward the tip, where the segments crowd together.

Function. The tail is the animal's anchor: it coils around seagrass, mangrove and coral to hold the whole fish in place, and it can bend ventrally for prehension, ventro-laterally into a helix, and dorsally when overstretched.

Mechanism. The square ring cross-section lets the chain fold in any direction while the ring walls still carry axial compression, and the growing per-segment skew converts plain folding into helical winding, so the coiled tail traces a logarithmic spiral. The printed build placed 33 segments with their mid-points on such a spiral (a = 6 mm, b = 0.18, chosen so segment edges do not collide when coiled) and joined the segments only along the dorsal side, letting the chain extend, curl and close around a member. In the prototype the skeleton is a printed TPU cage embedded in a moulded silicone skin whose internal channel is pressurised, giving 154.5 mm of free extension and 11.9 N at 1.8 bar.

Scale: organism 5 to 60 mm; proposed brick 26 to 150 mm.

FDM evidence:
- TPU skeletal reinforcement of seahorse-style square ring segments (33 segments, first six W = 26.75 mm, t = 2.8 mm) printed by FDM and embedded in a silicone skin, Antonelli 2024

Other print evidence (not FDM):
- R PRO20 silicone skin with an internal pneumatic channel cast around the FDM TPU skeleton; mould process not stated, Antonelli 2024

References:
- Seahorse-Tail-Inspired Soft Pneumatic Actuator: Development and Experimental Characterization (2024), doi:10.3390/biomimetics9050264
- Bio‐Inspired Pneumatic Modular Soft Robots (2026), doi:10.1002/rob.70183

Notes. It directly OVERLAPS `wrist` and `taper`. Its value is that it is a reference that printed the square-ring skeleton by FDM in TPU and that publishes coil-geometry numbers: scale factor 5, spiral a = 4-8 mm, b = 0.15-0.20, 6 constant + 27 tapering segments. CAVEAT for the curator: the actuation in this source is pneumatic (154.5 mm at 1.8 bar, 11.9 N), which the promotion rules exclude; only the ring geometry, the dorsal-only link and the spiral layout are transferable to a tendon/passive brick, and the same paper notes that the seahorse-derived SpiRobs and square continuum robots are tendon-driven. Xie 2026 is cited only for the claim that a wrapping-angle constraint on a flexing element switches between bending and spiral deformation (abstract-only, McKibben-based, no printing stated). Doerfler 2023's Table I also lists a seahorse robot with 3D-printed square ring segments (Holt 2017); I could not resolve an id for it, so it is not cited. bio_scale_mm [5, 60] mm: 5 mm is the implied biological ring width from W = 26.75 mm at F = 5, and 60 mm is my estimate of the tail length of a 144-192 mm animal - only the animal heights are stated.
