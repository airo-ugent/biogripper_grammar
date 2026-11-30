---
id: blk_shape_memory_coil_joint_brake
name: Shape-memory coil joint brake
organism: None reported (inspired by an MRI surgical robot whose joints change stiffness)
structure: Two printed linkages per finger on a pair of revolute pins, with a four-turn
  shape-memory-alloy spring encircling both shafts through an insulating sleeve; the
  tendons are pulled by water-cooled SMA springs in silicone sleeves on the frame,
  and a silicone pad is bonded to each fingertip.
function: The finger swings freely while the brake is cold, then resists rotation
  on command so it can hold a fragile object or push one part into another without
  the joints sagging.
mechanism: Joule heating drives the coil into austenite, where it tries to recover
  an inner diameter smaller than the combined diameter of the two adjacent shafts,
  so it clamps them and friction between the linkages raises joint stiffness; power
  off plus water cooling returns it to the floppy martensite state. Thien 2023 measured
  higher joint stiffness in austenite than in martensite, and showed the water-cooled
  sleeves remove the thermal sag that otherwise ruins the contractile tendons.
bio_scale_mm:
- 38.0
- 70.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- tendon-driven finger jaw with revolute joints between two linkages and a grooved
  base for frame assembly, printed in PLA, Thien 2023
other_print_evidence:
- silicone shape-memory-actuator cover cast in a single mould made on a 3D printer,
  printer process not stated, Thien 2023
actuation:
- tendon
- sma
- passive
parameters:
- name: brake coil turns
  min: 3
  max: 6
  unit: turns
  note: 4 coils in the reported joint (Thien 2023)
- name: coil interference on the shaft pair
  min: 0
  max: 0.5
  unit: mm
  note: source states only that the austenite inner diameter is below the sum of the
    two shaft diameters; the range is my proposal
- name: jaw gap at rest
  min: 38
  max: 38
  unit: mm
  note: reported rest gap between the two jaws
- name: tendons per finger
  min: 2
  max: 2
  unit: cables
  note: agonist and antagonist per finger
- name: silicone sleeve wall thickness
  min: 1
  max: 1
  unit: mm
  note: reported; one degree of freedom, axial
- name: silicone hardness
  min: 10
  max: 10
  unit: Shore A
  note: Dragon Skin 10 reported for the actuator sleeve and fingertip pad
- name: cooling tube outer diameter
  min: 3
  max: 3
  unit: mm
  note: inlet and outlet silicone tubes threaded through each actuator
references:
- doi: 10.3390/act12040160
  arxiv: null
  title: Tendon-Driven Gripper with Variable Stiffness Joint and Water-Cooled SMA
    Springs
  year: 2023
  resolved: true
tags:
- lock
- stiffen
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps ''Coiled SMA tendon in soft finger'', ''Helically coiled SMA muscle
  pair'' and ''Heated coil contractile element per finger'' on the actuator side,
  but the joint brake is a different function: the coil is not the muscle, it is a
  clutch on the hinge, and it is per-joint rather than per-finger. The printed half
  of this brick (PLA or PETG links, pin joints, grooved modular base) transfers directly;
  the stiffening half needs a shape-memory coil, so the FDM-reachable variant is the
  Joule-heated thermoplastic version already carried as ''Joule-heated PLA stiffness-switching
  finger'', where a printed conductive or heated coil shrinks its own clamp. bio_scale_mm
  is the source-reported jaw gap and finger scale, not an organism measurement. This
  is the only hit in the seed with an explicit FDM material statement.'
provenance:
  query: tendon-driven jamming gripper
  seed: j022
  source: openalex
  worker: j022
  batch: 3
---

# Shape-memory coil joint brake

Organism: None reported (inspired by an MRI surgical robot whose joints change stiffness).

Structure. Two printed linkages per finger on a pair of revolute pins, with a four-turn shape-memory-alloy spring encircling both shafts through an insulating sleeve; the tendons are pulled by water-cooled SMA springs in silicone sleeves on the frame, and a silicone pad is bonded to each fingertip.

Function. The finger swings freely while the brake is cold, then resists rotation on command so it can hold a fragile object or push one part into another without the joints sagging.

Mechanism. Joule heating drives the coil into austenite, where it tries to recover an inner diameter smaller than the combined diameter of the two adjacent shafts, so it clamps them and friction between the linkages raises joint stiffness; power off plus water cooling returns it to the floppy martensite state. Thien 2023 measured higher joint stiffness in austenite than in martensite, and showed the water-cooled sleeves remove the thermal sag that otherwise ruins the contractile tendons.

Scale: organism 38 to 70 mm; proposed brick 40 to 90 mm.

FDM evidence:
- tendon-driven finger jaw with revolute joints between two linkages and a grooved base for frame assembly, printed in PLA, Thien 2023

Other print evidence (not FDM):
- silicone shape-memory-actuator cover cast in a single mould made on a 3D printer, printer process not stated, Thien 2023

References:
- Tendon-Driven Gripper with Variable Stiffness Joint and Water-Cooled SMA Springs (2023), doi:10.3390/act12040160

Notes. Overlaps 'Coiled SMA tendon in soft finger', 'Helically coiled SMA muscle pair' and 'Heated coil contractile element per finger' on the actuator side, but the joint brake is a different function: the coil is not the muscle, it is a clutch on the hinge, and it is per-joint rather than per-finger. The printed half of this brick (PLA or PETG links, pin joints, grooved modular base) transfers directly; the stiffening half needs a shape-memory coil, so the FDM-reachable variant is the Joule-heated thermoplastic version already carried as 'Joule-heated PLA stiffness-switching finger', where a printed conductive or heated coil shrinks its own clamp. bio_scale_mm is the source-reported jaw gap and finger scale, not an organism measurement. This is the only hit in the seed with an explicit FDM material statement.
