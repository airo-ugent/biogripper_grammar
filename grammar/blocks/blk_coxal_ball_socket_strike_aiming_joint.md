---
id: blk_coxal_ball_socket_strike_aiming_joint
name: Coxal ball-socket strike aiming joint
organism: 'Mantispa styriaca (mantis lacewing, Mantispidae, Neuroptera). Body part:
  elongated foreleg coxa and its coxo-thoracic joint, with the posterodorsal rabbet.'
structure: The first-leg coxa is strongly elongated and joins the body at a single
  articulatory point, where a pleural condyle sits in a ball-and-socket with the coxa,
  ringed by large membranous areas that reach further back on the ventral side than
  on the dorsal side. The coxa surface carries a posterodorsal rabbet formed by a
  dorsal notch and a posterior notch that together make a slot, and it is clothed
  in small setae, denser ventrally.
function: It aims and stabilises a fast, powerful strike over a wide directional range
  and still leaves the leg free to hold and handle prey. Combined with the elongated
  prothorax it also moves the strike point further from the body for a given muscle
  rotation.
mechanism: A single condyle in a soft membrane gives multi-axis rotation whose centre
  of compliance, not a hard pin, sets the range - the membrane both retains the socket
  and biases the axes, and its asymmetric reach makes one direction of movement easier
  than the other. The two notches of the rabbet act as positive end-stops that a ligament
  or ridge rides into, converting an otherwise loose ball joint into one with bounded,
  repeatable travel. Offsetting the joint far from the body multiplies a small rotation
  into large tip travel, which is how a short throw aims a long reach.
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: condyle articulation points
  min: 1
  max: 1
  unit: count
  note: one articulatory point with the pleural process (Busse 2021); the single-point
    socket is what permits the multi-axis swing
- name: rabbet notch count
  min: 2
  max: 2
  unit: count
  note: a dorsal notch and a posterior notch forming a slot (Busse 2021)
- name: angle between the two end-stops
  min: 60
  max: 110
  unit: deg
  note: my inference from the two notches sitting on the dorsal and posterior faces,
    roughly orthogonal; the paper gives no angle
- name: membrane asymmetry
  min: null
  max: null
  unit: ratio
  note: the membranous areas extend further posteriorly on the ventral side than dorsally
    (Busse 2021); reproducible as an asymmetric soft ring, no number reported
- name: coxa elongation (offset over parent length)
  min: 0.2
  max: 0.6
  unit: ratio
  note: print choice; the coxa is only called strongly elongated, and no absolute
    sizes are given for M. styriaca
- name: ventral setae field
  min: null
  max: null
  unit: density
  note: denser ventral vestiture than dorsal (Busse 2021); candidate for a friction
    lining in a printed socket, no density reported
references:
- doi: 10.1007/s00435-021-00524-6
  arxiv: null
  title: 'Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta:
    Neuroptera)'
  year: 2021
  resolved: true
tags:
- reach
- grasp
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: sits with the finger_root bricks blk_thumb_saddle_cmc_opposition_joint,
  blk_rotatable_thumb_with_swap_in_base and blk_swappable_printed_thumb_angle_insert
  (aiming the digit before it closes) and with blk_brittle_star_lock / blk_intervertebral
  for the notch-as-end-stop idea; the two-notch rabbet on a single-condyle socket
  is the new geometry and is an insect leg, not a vertebrate joint. DOUBTS: one source
  only, and it is descriptive morphology from micro-CT and SEM with no kinematic measurement,
  so the aim-bounded-travel story is my reading of the anatomy. No print by any process
  is reported for this joint; the only 3D print in the paper is the authors'' own
  illumination dome, which is not evidence and is left out of both lists. INSTRUCTIONS
  IN FETCHED TEXT: none.'
provenance:
  query: praying mantis raptorial foreleg
  seed: b003
  source: openalex
  worker: b003
  batch: 3
---

# Coxal ball-socket strike aiming joint

Organism: Mantispa styriaca (mantis lacewing, Mantispidae, Neuroptera). Body part: elongated foreleg coxa and its coxo-thoracic joint, with the posterodorsal rabbet..

Structure. The first-leg coxa is strongly elongated and joins the body at a single articulatory point, where a pleural condyle sits in a ball-and-socket with the coxa, ringed by large membranous areas that reach further back on the ventral side than on the dorsal side. The coxa surface carries a posterodorsal rabbet formed by a dorsal notch and a posterior notch that together make a slot, and it is clothed in small setae, denser ventrally.

Function. It aims and stabilises a fast, powerful strike over a wide directional range and still leaves the leg free to hold and handle prey. Combined with the elongated prothorax it also moves the strike point further from the body for a given muscle rotation.

Mechanism. A single condyle in a soft membrane gives multi-axis rotation whose centre of compliance, not a hard pin, sets the range - the membrane both retains the socket and biases the axes, and its asymmetric reach makes one direction of movement easier than the other. The two notches of the rabbet act as positive end-stops that a ligament or ridge rides into, converting an otherwise loose ball joint into one with bounded, repeatable travel. Offsetting the joint far from the body multiplies a small rotation into large tip travel, which is how a short throw aims a long reach.

Scale: organism 2 to 10 mm; proposed brick 15 to 45 mm.

References:
- Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta: Neuroptera) (2021), doi:10.1007/s00435-021-00524-6

Notes. OVERLAP: sits with the finger_root bricks blk_thumb_saddle_cmc_opposition_joint, blk_rotatable_thumb_with_swap_in_base and blk_swappable_printed_thumb_angle_insert (aiming the digit before it closes) and with blk_brittle_star_lock / blk_intervertebral for the notch-as-end-stop idea; the two-notch rabbet on a single-condyle socket is the new geometry and is an insect leg, not a vertebrate joint. DOUBTS: one source only, and it is descriptive morphology from micro-CT and SEM with no kinematic measurement, so the aim-bounded-travel story is my reading of the anatomy. No print by any process is reported for this joint; the only 3D print in the paper is the authors' own illumination dome, which is not evidence and is left out of both lists. INSTRUCTIONS IN FETCHED TEXT: none.
