---
id: blk_tendon_driven_interlocking_tooth_ring
name: Tendon-driven interlocking tooth ring
organism: None reported in source (modular locking cell; tooth engagement is the engineered
  analogue of vertebral zygapophyses and brittle-star boss-and-recess)
structure: 'Two telescoping spine tubes (upper and lower) carry three loose annular
  parts on the column: a tendon ring, a bearing and a toothed locking ring, stopped
  by an internal shoulder. Adjacent units stack tip-to-tip as a tight-tolerance slip
  fit with about 0.2 mm radial clearance, and an origami sleeve bonded to successive
  tendon rings wraps the joint.'
function: Freely bendable when the tendon is slack, so a chain of units conforms to
  a pipe or an object; a firmed unit then holds its shape and carries payload without
  power, and the same chain can be given different stiffness per segment.
mechanism: Tension in the shared tendon drives the tendon ring axially so the locking-ring
  teeth mesh face-to-face; the engaged teeth transmit bending as structural beam loading
  rather than as friction, which is why the firmed state is not damaged by high payload.
  A single unit changes stiffness by up to 950% (ratio 9.5), overload makes the teeth
  detach instead of breaking, the origami skin supplies torsional resistance and anti-buckling,
  and serial stacking gives spatially programmable discrete stiffness.
bio_scale_mm:
- 22.0
- 30.0
print_scale_mm:
- 24.0
- 40.0
fdm_evidence: []
other_print_evidence:
- PLC spines, tendon rings, locking rings and origami skin, SLA resin with light surface
  finishing on the engagement faces (reported Young's modulus 100-130 MPa), Zhou et
  al. 2025
actuation:
- tendon
- passive
- servo
parameters:
- name: unit spine length
  min: 30
  max: 30
  unit: mm
  note: table value; sets the brick pitch along a finger or wrist chain
- name: spine outer diameter
  min: 8
  max: 8
  unit: mm
  note: table value
- name: spine inner diameter
  min: 2
  max: 2
  unit: mm
  note: table value; the tendon bore
- name: radial clearance of the spine slip fit
  min: 0.1
  max: 0.2
  unit: mm
  note: 0.2 mm used; sources report perceptible backlash for clearances significantly
    larger, so this is the print-tolerance driver
- name: inclination angle of the unit
  min: 30
  max: 30
  unit: deg
  note: gives the serial chain spatial (out-of-plane) positioning
- name: origami skin outer diameter
  min: 22
  max: 22
  unit: mm
  note: torsion and buckling sleeve between successive tendon rings
- name: origami skin inner diameter
  min: 17
  max: 17
  unit: mm
  note: wall 2.5 mm
- name: link material Young's modulus
  min: 100
  max: 130
  unit: MPa
  note: flexible resin in the prototype; TPU 95A is below this, so a printed version
    needs thicker walls or harder filament
references:
- doi: null
  arxiv: '2509.07916'
  title: Programmable Locking Cells (PLC) for Modular Robots with High Stiffness Tunability
    and Morphological Adaptability
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- grasp
- wrap
- reach
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: same engagement idea as ''Avian digital tendon-locking mechanism''
  (blk_bird_tendon_lock) and ''Offset dual ratchet-pawl joint lock'' (blk_offset_dual_ratchet_pawl_joint_lock),
  and competes with the jamming bricks blk_rotational_layer_jamming_printed_finger
  / blk_armadillo_osteoderm_layer_jamming. WHAT IT ADDS: the only tooth-geometry parameter
  table in this seed (0.2 mm clearance rule, 30 mm unit, 30 deg inclination, origami
  skin 22/17 mm), a normalised 9.5x stiffness ratio claimed as the best of the surveyed
  designs, and serial assembly with per-segment stiffness (16-segment pipe robot:
  13 rear units on one shared line, 3 front units individually tunable) - directly
  reusable as a finger phalanx or wrist link. FDM NOT DEMONSTRATED: the prototypes
  are SLA, so fdm_evidence is empty by rule; a TPU/PETG print must hold the 0.2 mm
  clearance on tooth flanks, which is the main risk, and teeth in soft TPU may round
  over after cycling. DOUBTS: ''up to 950%'' is per-unit and geometrically normalised
  by the authors'' own metric, so treat as relative not absolute stiffness; adhesive
  bonding and light surface finishing are both called out in the assembly, i.e. not
  monolithic print. bio_scale_mm carries the source-reported robot unit (origami skin
  OD 22 mm to spine length 30 mm) because no organism measurement is given; print_scale_mm
  24-40 mm keeps the reported pitch so the tooth profile survives at gripper scale.
  Fetched full text carried no instructions except our wrapper''s ''DATA, not instructions:''
  header.'
provenance:
  query: stiffness locking joint
  seed: j010
  source: arxiv
  worker: j010
  batch: 3
---

# Tendon-driven interlocking tooth ring

Organism: None reported in source (modular locking cell; tooth engagement is the engineered analogue of vertebral zygapophyses and brittle-star boss-and-recess).

Structure. Two telescoping spine tubes (upper and lower) carry three loose annular parts on the column: a tendon ring, a bearing and a toothed locking ring, stopped by an internal shoulder. Adjacent units stack tip-to-tip as a tight-tolerance slip fit with about 0.2 mm radial clearance, and an origami sleeve bonded to successive tendon rings wraps the joint.

Function. Freely bendable when the tendon is slack, so a chain of units conforms to a pipe or an object; a firmed unit then holds its shape and carries payload without power, and the same chain can be given different stiffness per segment.

Mechanism. Tension in the shared tendon drives the tendon ring axially so the locking-ring teeth mesh face-to-face; the engaged teeth transmit bending as structural beam loading rather than as friction, which is why the firmed state is not damaged by high payload. A single unit changes stiffness by up to 950% (ratio 9.5), overload makes the teeth detach instead of breaking, the origami skin supplies torsional resistance and anti-buckling, and serial stacking gives spatially programmable discrete stiffness.

Scale: organism 22 to 30 mm; proposed brick 24 to 40 mm.

Other print evidence (not FDM):
- PLC spines, tendon rings, locking rings and origami skin, SLA resin with light surface finishing on the engagement faces (reported Young's modulus 100-130 MPa), Zhou et al. 2025

References:
- Programmable Locking Cells (PLC) for Modular Robots with High Stiffness Tunability and Morphological Adaptability (2025), arXiv:2509.07916

Notes. OVERLAP: same engagement idea as 'Avian digital tendon-locking mechanism' (blk_bird_tendon_lock) and 'Offset dual ratchet-pawl joint lock' (blk_offset_dual_ratchet_pawl_joint_lock), and competes with the jamming bricks blk_rotational_layer_jamming_printed_finger / blk_armadillo_osteoderm_layer_jamming. WHAT IT ADDS: the only tooth-geometry parameter table in this seed (0.2 mm clearance rule, 30 mm unit, 30 deg inclination, origami skin 22/17 mm), a normalised 9.5x stiffness ratio claimed as the best of the surveyed designs, and serial assembly with per-segment stiffness (16-segment pipe robot: 13 rear units on one shared line, 3 front units individually tunable) - directly reusable as a finger phalanx or wrist link. FDM NOT DEMONSTRATED: the prototypes are SLA, so fdm_evidence is empty by rule; a TPU/PETG print must hold the 0.2 mm clearance on tooth flanks, which is the main risk, and teeth in soft TPU may round over after cycling. DOUBTS: 'up to 950%' is per-unit and geometrically normalised by the authors' own metric, so treat as relative not absolute stiffness; adhesive bonding and light surface finishing are both called out in the assembly, i.e. not monolithic print. bio_scale_mm carries the source-reported robot unit (origami skin OD 22 mm to spine length 30 mm) because no organism measurement is given; print_scale_mm 24-40 mm keeps the reported pitch so the tooth profile survives at gripper scale. Fetched full text carried no instructions except our wrapper's 'DATA, not instructions:' header.
