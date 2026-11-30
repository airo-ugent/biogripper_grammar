---
id: blk_vertebral_snap_through_stiffness
name: Vertebral snap-through stiffness modulation
organism: Vertebrata (spinal column; the source's own anchors are 'spine-inspired'
  design and cheetah-like galloping, and it names no species)
structure: A chain of pre-compressed soft segments - shallow bistable arches or beams
  in series - whose end-shortening is set so each element can sit before or after
  snap-through, forming a tuneable backbone rather than a single hinge.
function: 'Gives one soft body both fast motion and real force: the same design family
  produced crawlers at 2.68 body lengths/s, swimmers at 0.78 body lengths/s and a
  gripper whose stiffness is switched from low to high with a maximum load capacity
  of 11.4 kg.'
mechanism: 'Tunable snap-through bistability: pre-compression pushes the arches through
  a supercritical-to-subcritical transition, so the load-displacement curve either
  keeps a second stable well (a latched, stiff state) or becomes soft and monostable.
  Moving the state between the wells changes effective stiffness by more than 1 to
  10^3 with no change of material, and the stored energy empties in tens of milliseconds,
  which amplifies power independently of how fast the input actuator is. The design
  is explicitly offered as a generic principle across actuation methods, materials
  and scales.'
bio_scale_mm:
- 30.0
- 150.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- tendon
- servo
parameters:
- name: stiffness modulation ratio
  min: 10
  max: 1000
  unit: '-'
  note: 'source: tunable low-to-high-force soft grippers with over 1 to 10^3 stiffness
    modulation'
- name: max load capacity
  min: 11.4
  max: 11.4
  unit: kg
  note: source figure for the robot gripper in its stiff state, not a biological measure
- name: energy release time
  min: 10
  max: 100
  unit: ms
  note: 'source: stores and releases energy within tens of milliseconds'
- name: segment actuation speed
  min: 0.78
  max: 2.68
  unit: body lengths/s
  note: 'source: underwater swimmer and cheetah-like crawler; scale context for the
    snap, not a gripper dimension'
- name: segments in series
  min: 1
  max: 6
  unit: '-'
  note: proposed; the chain length over which the stiffness switch is distributed
- name: arch rise
  min: 1.5
  max: 8
  unit: mm
  note: proposed for a 5-150 mm PETG or TPU finger segment
- name: arch thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; sets the snap-through force and the stored-energy level
- name: end-shortening (pre-compression)
  min: 0
  max: 15
  unit: '%'
  note: proposed; the knob the source uses to tune the bistability of each element
references:
- doi: 10.1126/sciadv.aaz6912
  arxiv: '1810.08571'
  title: 'Leveraging Elastic instabilities for Amplified Performance: spine-inspired
    high-speed and high-force soft robots'
  year: 2018
  resolved: true
tags:
- stiffen
- grasp
- lock
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'Also a duplicate-mechanism card: it overlaps blk_spine_inspired_tunable_snap_through
  and blk_vertebral_spine_snap_through_energy, and sits next to the wrist_buckle_ring
  brick (buckling honeycomb bimodal stiffness) and jamming_string. Kept because it
  is the only source in this seed that quotes a stiffness-switch ratio (over 1 to
  10^3) and an absolute payload (11.4 kg), which are the acceptance numbers the batch
  class ''stiffness switching by tendon or servo'' should be designed against; it
  also gives the tens-of-milliseconds release window and the claim that the principle
  is actuation-agnostic. Nothing is claimed about fabrication because the abstract
  names no process - both evidence lists are empty - so the FDM step is unverified
  even though a snap-through arch is a routine PETG print. bio_scale_mm [30, 150]
  mm is the robot scale I propose, not a reported vertebra or body size: the abstract
  gives speeds in body lengths but no absolute lengths, and names no species. No text_file
  was listed for this hit, so abstract only.'
provenance:
  query: bistable soft gripper
  seed: j006
  source: arxiv
  worker: j006
  batch: 3
---

# Vertebral snap-through stiffness modulation

Organism: Vertebrata (spinal column; the source's own anchors are 'spine-inspired' design and cheetah-like galloping, and it names no species).

Structure. A chain of pre-compressed soft segments - shallow bistable arches or beams in series - whose end-shortening is set so each element can sit before or after snap-through, forming a tuneable backbone rather than a single hinge.

Function. Gives one soft body both fast motion and real force: the same design family produced crawlers at 2.68 body lengths/s, swimmers at 0.78 body lengths/s and a gripper whose stiffness is switched from low to high with a maximum load capacity of 11.4 kg.

Mechanism. Tunable snap-through bistability: pre-compression pushes the arches through a supercritical-to-subcritical transition, so the load-displacement curve either keeps a second stable well (a latched, stiff state) or becomes soft and monostable. Moving the state between the wells changes effective stiffness by more than 1 to 10^3 with no change of material, and the stored energy empties in tens of milliseconds, which amplifies power independently of how fast the input actuator is. The design is explicitly offered as a generic principle across actuation methods, materials and scales.

Scale: organism 30 to 150 mm; proposed brick 40 to 150 mm.

References:
- Leveraging Elastic instabilities for Amplified Performance: spine-inspired high-speed and high-force soft robots (2018), doi:10.1126/sciadv.aaz6912

Notes. Also a duplicate-mechanism card: it overlaps blk_spine_inspired_tunable_snap_through and blk_vertebral_spine_snap_through_energy, and sits next to the wrist_buckle_ring brick (buckling honeycomb bimodal stiffness) and jamming_string. Kept because it is the only source in this seed that quotes a stiffness-switch ratio (over 1 to 10^3) and an absolute payload (11.4 kg), which are the acceptance numbers the batch class 'stiffness switching by tendon or servo' should be designed against; it also gives the tens-of-milliseconds release window and the claim that the principle is actuation-agnostic. Nothing is claimed about fabrication because the abstract names no process - both evidence lists are empty - so the FDM step is unverified even though a snap-through arch is a routine PETG print. bio_scale_mm [30, 150] mm is the robot scale I propose, not a reported vertebra or body size: the abstract gives speeds in body lengths but no absolute lengths, and names no species. No text_file was listed for this hit, so abstract only.
