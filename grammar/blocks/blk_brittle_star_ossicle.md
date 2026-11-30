---
id: blk_brittle_star_ossicle
name: Brittle-star arm ossicle
organism: Ophiuroidea (brittle stars)
structure: The arm is a chain of calcite vertebral ossicles, each joined to the next
  by a ball-and-socket (zygospondylous) articulation and spanned by intervertebral
  muscle bands and ligament.
function: Distributed bending of a long, tapering arm that wraps around and holds
  objects of varied shape.
mechanism: Many short rigid segments with a small rotation each add up to a large
  curl; wedge-shaped gaps between segments cap the rotation per joint, and the arm
  tapers so the tip curls first and tightest.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 3.0
- 30.0
fdm_evidence:
- 'Nijs P1 to P5 (2026), Bambu P1S, 0.4 mm nozzle, TPU 95A: P1 five print-in-place
  fingers; P5 three 156 mm fingers, proximal section (base and vertebrae 1 to 5) one
  TPU solid with dorsal living hinges, six separate pinned distal vertebrae, 0.15
  mm layers, 5% gyroid, 3 walls (assets/nijs/README.md)'
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: pitch_mm
  min: 3.0
  max: 20.0
  unit: mm
  note: vertebra pitch; P5 measured hinge pitches 20.0, 19.3, 17.7, 16.0 mm
- name: height_mm
  min: 6.0
  max: 30.0
  unit: mm
  note: P5 27.0 mm at the base to about 7.5 mm at the tip
- name: width_mm
  min: 6.0
  max: 25.0
  unit: mm
  note: P5 20.0 mm at the base to 6.4 mm at the tip
- name: wedge_deg
  min: 30
  max: 90
  unit: deg
  note: palmar wedge gap, caps curl per joint; thesis 65 and 60 deg
- name: joint
  min: null
  max: null
  unit: null
  note: enum round, rectangular, full_width, half_round_lock (P1 to P5 lineage)
- name: wall_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: null
- name: infill_pct
  min: 5
  max: 100
  unit: '%'
  note: P5 finger 5% gyroid
references:
- doi: 10.2307/1542737
  arxiv: null
  title: An in vivo Comparative Study of Intersegmental Flexibility in the Ophiuroid
    Arm
  year: 1997
  resolved: true
- doi: 10.1111/joa.13617
  arxiv: null
  title: 'The evolutionary relationship between arm vertebrae shape and ecological
    lifestyle in brittle stars (Echinodermata: Ophiuroidea)'
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.85
status: promoted
restricted: false
notes: 'Cited by brick vertebra. Design source: Nijs, S. (2026), Design and prototyping
  of a bio-inspired soft gripper that translates brittle star morphology into a versatile,
  gentle, and adaptive grasping mechanism for handling fragile and irregular objects,
  MSc thesis, Ghent University (unpublished), pp. 30-31 and 59-64, P5 CAD in assets/nijs/.
  The bio scale is the single ossicle length (order of millimetres, species dependent),
  the print scale the vertebra pitch up to the 156 mm finger. P5 hand-actuated only;
  payload means 0.65 to 0.76 kg.'
provenance:
  query: Nijs thesis brief section 2A; ophiuroid arm intersegmental flexibility
  seed: s000
  source: curator
  worker: curator
  batch: 0
---

# Brittle-star arm ossicle

Organism: Ophiuroidea (brittle stars).

Structure. The arm is a chain of calcite vertebral ossicles, each joined to the next by a ball-and-socket (zygospondylous) articulation and spanned by intervertebral muscle bands and ligament.

Function. Distributed bending of a long, tapering arm that wraps around and holds objects of varied shape.

Mechanism. Many short rigid segments with a small rotation each add up to a large curl; wedge-shaped gaps between segments cap the rotation per joint, and the arm tapers so the tip curls first and tightest.

Scale: organism 0.5 to 5 mm; proposed brick 3 to 30 mm.

FDM evidence:
- Nijs P1 to P5 (2026), Bambu P1S, 0.4 mm nozzle, TPU 95A: P1 five print-in-place fingers; P5 three 156 mm fingers, proximal section (base and vertebrae 1 to 5) one TPU solid with dorsal living hinges, six separate pinned distal vertebrae, 0.15 mm layers, 5% gyroid, 3 walls (assets/nijs/README.md)

References:
- An in vivo Comparative Study of Intersegmental Flexibility in the Ophiuroid Arm (1997), doi:10.2307/1542737
- The evolutionary relationship between arm vertebrae shape and ecological lifestyle in brittle stars (Echinodermata: Ophiuroidea) (2021), doi:10.1111/joa.13617

Notes. Cited by brick vertebra. Design source: Nijs, S. (2026), Design and prototyping of a bio-inspired soft gripper that translates brittle star morphology into a versatile, gentle, and adaptive grasping mechanism for handling fragile and irregular objects, MSc thesis, Ghent University (unpublished), pp. 30-31 and 59-64, P5 CAD in assets/nijs/. The bio scale is the single ossicle length (order of millimetres, species dependent), the print scale the vertebra pitch up to the 156 mm finger. P5 hand-actuated only; payload means 0.65 to 0.76 kg.
