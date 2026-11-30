---
id: blk_fish_fin_ray_crossbeam_conforming_finger
name: Fish fin ray crossbeam conforming finger
organism: Actinopterygii (ray-finned fishes, lepidotrichia)
structure: Parallel fin rays run the length of the fin and are bridged by internal
  struts set at an angle to the ray axis, bonding the rays into one bendable beam.
  The printed copy is two outer rails joined by between one and sixteen diagonal crossbeams.
function: The fin stays stiff along its length yet curls toward whatever pushes on
  its edge, letting the fish conform to flow, substrate and prey without a muscle
  at every point of the ray.
mechanism: 'A transverse load on the free end shears the beam; because the angled
  struts are bonded at both ends they rotate and shorten the loaded side, so the whole
  ray bends toward the load that is pressing it. Antunes measured this as a trade-off:
  more crossbeams lower peak contact pressure and spread it more evenly, with 14-16
  beams the optimum for a gentle grip. No actuator is needed inside the finger, the
  object and the closing jaw make the wrap.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Parametric Fin Ray effect soft robotic gripper finger with 1-16 internal crossbeams,
  TPU 60A experimentally validated hyperelastic model, additive process not named,
  Antunes 2025
- Two flexible gripper fingers for fragile objects with conductive-gel contact sensors
  and strain gauges, TPU Shore 95A, printed with 3D-printed materials but process
  not named, Garcia-Delgado 2025
actuation:
- passive
- host_jaw
- servo
parameters:
- name: n_crossbeams
  min: 1
  max: 16
  unit: count
  note: Antunes parametric sweep; 14-16 optimal for gentle grip with low pressure
    concentrations
- name: elastomer_durometer
  min: 60
  max: 95
  unit: Shore A
  note: TPU 60A (Antunes) to TPU 95A (Garcia-Delgado) span the soft-to-firm range
    used in printed fingers
- name: finger_length
  min: 40
  max: 90
  unit: mm
  note: Proposed; upper bound from a two-finger envelope of 71.5 mm opening (Habibi)
- name: wrap_radius
  min: 15
  max: 36
  unit: mm
  note: Derived as half the 71.5 mm maximum opening of Habibi's gripper, sized for
    common cylindrical objects
references:
- doi: 10.5220/0013944900003982
  arxiv: null
  title: Automated Computational Workflow for the Parametric Design and Optimization
    of a 3D-Printed Fin Ray Effect Soft Robotic Finger
  year: 2025
  resolved: true
- doi: 10.1109/robosoft63089.2025.11020821
  arxiv: null
  title: Conductive Gel-Based Contact Sensor Embedded in a Low-Cost 3D-Printed Two-Flexible-Finger
    Gripper for Grasping Fragile Objects
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Direct overlap with the existing brick blk_fin_ray / `fin_ray` (family segment,
  status available); kept because it adds two things that brick lacks: the crossbeam-count
  vs contact-pressure optimum (14-16 of a 1-16 sweep) and the 60A-to-95A durometer
  span for a template. Both sources say ''3D printed'' and name TPU but neither states
  fused filament deposition, so under the no-inference rule the prints stay in other_print_evidence.
  Fetched text 05.txt turned out to be the SciTePress landing page (abstract, affiliations,
  citation blocks, captcha and guest-download boilerplate), not the paper body, so
  the numbers above come from the abstract only. bio_scale_mm is not source-reported:
  it is the fin-ray block length a printed finger stands in for, stated as a proposal.'
provenance:
  query: rolling contact joint finger 3D printed
  seed: s007
  source: s2
  worker: s007
  batch: 1
---

# Fish fin ray crossbeam conforming finger

Organism: Actinopterygii (ray-finned fishes, lepidotrichia).

Structure. Parallel fin rays run the length of the fin and are bridged by internal struts set at an angle to the ray axis, bonding the rays into one bendable beam. The printed copy is two outer rails joined by between one and sixteen diagonal crossbeams.

Function. The fin stays stiff along its length yet curls toward whatever pushes on its edge, letting the fish conform to flow, substrate and prey without a muscle at every point of the ray.

Mechanism. A transverse load on the free end shears the beam; because the angled struts are bonded at both ends they rotate and shorten the loaded side, so the whole ray bends toward the load that is pressing it. Antunes measured this as a trade-off: more crossbeams lower peak contact pressure and spread it more evenly, with 14-16 beams the optimum for a gentle grip. No actuator is needed inside the finger, the object and the closing jaw make the wrap.

Scale: organism 10 to 60 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Parametric Fin Ray effect soft robotic gripper finger with 1-16 internal crossbeams, TPU 60A experimentally validated hyperelastic model, additive process not named, Antunes 2025
- Two flexible gripper fingers for fragile objects with conductive-gel contact sensors and strain gauges, TPU Shore 95A, printed with 3D-printed materials but process not named, Garcia-Delgado 2025

References:
- Automated Computational Workflow for the Parametric Design and Optimization of a 3D-Printed Fin Ray Effect Soft Robotic Finger (2025), doi:10.5220/0013944900003982
- Conductive Gel-Based Contact Sensor Embedded in a Low-Cost 3D-Printed Two-Flexible-Finger Gripper for Grasping Fragile Objects (2025), doi:10.1109/robosoft63089.2025.11020821

Notes. Direct overlap with the existing brick blk_fin_ray / `fin_ray` (family segment, status available); kept because it adds two things that brick lacks: the crossbeam-count vs contact-pressure optimum (14-16 of a 1-16 sweep) and the 60A-to-95A durometer span for a template. Both sources say '3D printed' and name TPU but neither states fused filament deposition, so under the no-inference rule the prints stay in other_print_evidence. Fetched text 05.txt turned out to be the SciTePress landing page (abstract, affiliations, citation blocks, captcha and guest-download boilerplate), not the paper body, so the numbers above come from the abstract only. bio_scale_mm is not source-reported: it is the fin-ray block length a printed finger stands in for, stated as a proposal.
