---
id: blk_eel_subcutaneous_flap_layer_jamming
name: Eel subcutaneous flap layer jamming
organism: Freshwater eels (Anguilliformes, subcutaneous body-wall scales)
structure: Discrete and continuous flap sheets sandwiched in the annular gap between
  the two layers of a tip-growing (eversion) arm, with a deliberately left clear interspace
  near the tip so the steering region stays unconstrained.
function: In the eel, subcutaneous scales stiffen the body wall so that muscle pressure
  can be transmitted as thrust without the wall bulking uselessly. In the robot, the
  flaps let a flexible-film growing tip bend and steer in a tight 3-D space yet stop
  it buckling under its own carrying load.
mechanism: The flaps are drawn into the gap between the two body layers and jammed
  there, which raises global stiffness without blocking eversion. The pressure that
  everts the tip doubles as the confining load on the jammed layer, so there is no
  separate vacuum line and its lag; a tip interspace keeps the hardening section steerable
  and leaves the shape locked after the deformation. Measured gains were 4.6x in bending,
  7.8x in torsion and 8.7x at the joint.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 25.0
- 200.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: bending stiffness gain when jammed
  min: 4.6
  max: 4.6
  unit: x
  note: source test result
- name: torsional stiffness gain when jammed
  min: 7.8
  max: 7.8
  unit: x
  note: source test result; torsion is what a scraping wrist needs
- name: joint stiffness gain when jammed
  min: 8.7
  max: 8.7
  unit: x
  note: source test result
- name: number of body layers
  min: 2
  max: 2
  unit: count
  note: double-layered body that traps the flaps
- name: flap tile size
  min: 8
  max: 25
  unit: mm
  note: our proposal for printed TPU/PETG flaps; the abstract gives no flap dimension
- name: tip interspace length
  min: 5
  max: 40
  unit: mm
  note: the clear gap that keeps steering free and locks shape afterwards; not quantified
    in the abstract
references:
- doi: 10.1089/soro.2024.0147
  arxiv: null
  title: Enhanced Deformation Resistance and Load-Bearing Capacity in Tip-Growing
    Robots Through Scale-Inspired Layer Jamming Mechanism
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- reach
- conform
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'Best practical idea in the seed for a tendon/servo library: the driving fluid
  does the jamming too, so one input both steers and hardens, and the highest stiffness
  ratios after SAILS. Overlaps blk_granular_jamming_growing_spine (same tip-growing
  + jamming family, granular rather than scale-flap), blk_overlapping_laminate_layer_jamming,
  blk_cross_layer_jamming_finger_body, blk_twist_collapse_layered_continuum_finger
  and blk_layer_jammed_printed_lamina_finger; the new content is positive-pressure
  self-confinement of a discrete-flap layer between two printed shells, plus the torsion
  and joint numbers, which the granular and lamina bricks do not report. Confidence
  is low because the source arm is film/nylon and abstract-only: nothing states printing,
  so both evidence lists are empty, and reproducing the two-layer film envelope in
  FDM is the hard part (a printed rigid inner shell plus a printed outer sleeve with
  TPU flaps between them is the plausible route, but untested here). bio_scale_mm
  is not from the source; 10-60 mm is the eel body cross-section the subcutaneous
  scale layer spans, used only as a size anchor. print_scale_mm 25-200 mm is a probe/finger
  for reaching into a gap. No tendon entry: the source drives by fluid pressure only,
  and we should not claim a cord equivalent that no source in this seed demonstrates.'
provenance:
  query: pangolin scale inspired flexible armour stiffness
  seed: j019
  source: s2
  worker: j019
  batch: 3
---

# Eel subcutaneous flap layer jamming

Organism: Freshwater eels (Anguilliformes, subcutaneous body-wall scales).

Structure. Discrete and continuous flap sheets sandwiched in the annular gap between the two layers of a tip-growing (eversion) arm, with a deliberately left clear interspace near the tip so the steering region stays unconstrained.

Function. In the eel, subcutaneous scales stiffen the body wall so that muscle pressure can be transmitted as thrust without the wall bulking uselessly. In the robot, the flaps let a flexible-film growing tip bend and steer in a tight 3-D space yet stop it buckling under its own carrying load.

Mechanism. The flaps are drawn into the gap between the two body layers and jammed there, which raises global stiffness without blocking eversion. The pressure that everts the tip doubles as the confining load on the jammed layer, so there is no separate vacuum line and its lag; a tip interspace keeps the hardening section steerable and leaves the shape locked after the deformation. Measured gains were 4.6x in bending, 7.8x in torsion and 8.7x at the joint.

Scale: organism 10 to 60 mm; proposed brick 25 to 200 mm.

References:
- Enhanced Deformation Resistance and Load-Bearing Capacity in Tip-Growing Robots Through Scale-Inspired Layer Jamming Mechanism (2025), doi:10.1089/soro.2024.0147

Notes. Best practical idea in the seed for a tendon/servo library: the driving fluid does the jamming too, so one input both steers and hardens, and the highest stiffness ratios after SAILS. Overlaps blk_granular_jamming_growing_spine (same tip-growing + jamming family, granular rather than scale-flap), blk_overlapping_laminate_layer_jamming, blk_cross_layer_jamming_finger_body, blk_twist_collapse_layered_continuum_finger and blk_layer_jammed_printed_lamina_finger; the new content is positive-pressure self-confinement of a discrete-flap layer between two printed shells, plus the torsion and joint numbers, which the granular and lamina bricks do not report. Confidence is low because the source arm is film/nylon and abstract-only: nothing states printing, so both evidence lists are empty, and reproducing the two-layer film envelope in FDM is the hard part (a printed rigid inner shell plus a printed outer sleeve with TPU flaps between them is the plausible route, but untested here). bio_scale_mm is not from the source; 10-60 mm is the eel body cross-section the subcutaneous scale layer spans, used only as a size anchor. print_scale_mm 25-200 mm is a probe/finger for reaching into a gap. No tendon entry: the source drives by fluid pressure only, and we should not claim a cord equivalent that no source in this seed demonstrates.
