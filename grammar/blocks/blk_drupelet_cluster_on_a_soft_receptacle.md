---
id: blk_drupelet_cluster_on_a_soft_receptacle
name: Drupelet cluster on a soft receptacle
organism: Rubus (blackberry and raspberry) aggregate fruit, on the plant
structure: A blackberry is a cluster of fragile drupelets packed around a soft-tissue
  receptacle, carried on a pedicel, and it separates where receptacle meets pedicel.
  The berries a gripper had to handle were 17 mm to 31 mm across.
function: The plant holds the fruit firmly while unripe and releases it at a much
  lower force once ripe, which is how a pick or a drop sorts the crop. Ripe and unripe
  fruit also return different amounts of 870 nm light, 16.78 against 21.70 reflectance
  units.
mechanism: The bond at the detachment point weakens roughly threefold with ripeness,
  measured as 2.06 N retention for ripe and 6.08 N for unripe berries with a wrapping
  soft gripper in the field. Because the load path runs through the soft receptacle
  ring, pressing on a single drupelet bruises it, whereas an even circumferential
  wrap delivers the whole pull to the detachment plane. So the finger must hold uniform
  ring load and then exceed the bond strength in pull-out, and the force needed is
  itself the ripeness signal.
bio_scale_mm:
- 17.0
- 31.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: fruit_diameter
  min: 17
  max: 31
  unit: mm
  note: range the gripper must enclose without the fingertips touching at the small
    end
- name: detention_force_ripe_to_unripe
  min: 2.06
  max: 6.08
  unit: N
  note: field retention forces; the design window is to exceed the ripe value and
    stay under the unripe one
- name: cage_grasp_force_for_comparison
  min: 0.2
  max: 0.5
  unit: N
  note: closed-loop grasp force reported for a soft-cage tomato harvester (Ansari
    2025), two orders below the detachment force, so caging alone cannot detach
- name: nir_reflectance_ripe_to_unripe
  min: 16.78
  max: 21.7
  unit: reflectance units
  note: 870 nm LED at 35 degree incidence, one photodiode; corroborates the force
    read
- name: sensor_incident_angle
  min: 35
  max: 35
  unit: deg
  note: angle that maximised the ripe/unripe reflectance difference
references:
- doi: null
  arxiv: '2302.03099'
  title: Tendon-Driven Soft Robotic Gripper with Integrated Ripeness Sensing for Blackberry
    Harvesting
  year: 2023
  resolved: true
- doi: null
  arxiv: '2512.03684'
  title: A Novel Approach to Tomato Harvesting Using a Hybrid Gripper with Semantic
    Segmentation and Keypoint Detection
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- capture
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'This is a load-path plus threshold card, not a shape replica: nothing prints
  an abscission zone, so both evidence lists are empty; the prints in the measuring
  device (PLA bones and spool, process unstated) are described on the sleeve-finger
  card. OVERLAP: the idea that a force threshold gates the action overlaps blk_beak_gape_gauge_for_media_sizing
  (a size/movable threshold) and the retention-force read overlaps blk_golgi_tendon_organ_current_based_force_read
  via servo current; the uniform circumferential wrap overlaps blk_pad_plain and the
  caging family. Relevance to the cleaning gripper: a printed wrap ring that loads
  an annulus rather than a point, with a stated force window, is a template acceptance
  test (survive 0.2 N contact, deliver 2 N pull-out, do not bruise at 6 N). DOUBT:
  2.06/6.08 N are field measurements on attached fruit with unknown approach direction,
  so treat them as an order of magnitude for a detaching pull, not a material property;
  the 0.20-0.50 N comparison is from a different fruit and gripper, cited only as
  a bracket.'
provenance:
  query: servo-driven soft gripper
  seed: v016
  source: arxiv
  worker: v016
  batch: 2
---

# Drupelet cluster on a soft receptacle

Organism: Rubus (blackberry and raspberry) aggregate fruit, on the plant.

Structure. A blackberry is a cluster of fragile drupelets packed around a soft-tissue receptacle, carried on a pedicel, and it separates where receptacle meets pedicel. The berries a gripper had to handle were 17 mm to 31 mm across.

Function. The plant holds the fruit firmly while unripe and releases it at a much lower force once ripe, which is how a pick or a drop sorts the crop. Ripe and unripe fruit also return different amounts of 870 nm light, 16.78 against 21.70 reflectance units.

Mechanism. The bond at the detachment point weakens roughly threefold with ripeness, measured as 2.06 N retention for ripe and 6.08 N for unripe berries with a wrapping soft gripper in the field. Because the load path runs through the soft receptacle ring, pressing on a single drupelet bruises it, whereas an even circumferential wrap delivers the whole pull to the detachment plane. So the finger must hold uniform ring load and then exceed the bond strength in pull-out, and the force needed is itself the ripeness signal.

Scale: organism 17 to 31 mm; proposed brick 20 to 45 mm.

References:
- Tendon-Driven Soft Robotic Gripper with Integrated Ripeness Sensing for Blackberry Harvesting (2023), arXiv:2302.03099
- A Novel Approach to Tomato Harvesting Using a Hybrid Gripper with Semantic Segmentation and Keypoint Detection (2025), arXiv:2512.03684

Notes. This is a load-path plus threshold card, not a shape replica: nothing prints an abscission zone, so both evidence lists are empty; the prints in the measuring device (PLA bones and spool, process unstated) are described on the sleeve-finger card. OVERLAP: the idea that a force threshold gates the action overlaps blk_beak_gape_gauge_for_media_sizing (a size/movable threshold) and the retention-force read overlaps blk_golgi_tendon_organ_current_based_force_read via servo current; the uniform circumferential wrap overlaps blk_pad_plain and the caging family. Relevance to the cleaning gripper: a printed wrap ring that loads an annulus rather than a point, with a stated force window, is a template acceptance test (survive 0.2 N contact, deliver 2 N pull-out, do not bruise at 6 N). DOUBT: 2.06/6.08 N are field measurements on attached fruit with unknown approach direction, so treat them as an order of magnitude for a detaching pull, not a material property; the 0.20-0.50 N comparison is from a different fruit and gripper, cited only as a bracket.
