---
id: blk_spring_checked_over_travel_finger_link
name: Spring-checked over-travel finger link
organism: none surveyed (engineered ABS finger chain; the elastic last link plays
  the role of a ligament check-restraint at a vertebrate digit joint)
structure: The final link of each finger is hinged to the preceding link about a stainless
  steel torsion spring, and a polyacetal guide pin on that preceding link rides a
  rail that shapes the whole finger path. Joint1 turns on a 1.6 mm pin with bent ends
  for retention, joint2 on an M2.6 screw, and the finger wears a 0.9 mm silicone cap.
function: The sprung link keeps travelling after the drive has reached its stop, so
  the finger adapts to irregular and fragile objects - the device held a tomato without
  crushing it and picked up a sheet of paper - while the rail takes the side load
  that would otherwise rack the joints.
mechanism: At rest the spring holds the last link out at 30 degrees; contact torque
  rotates it back toward 0 degrees, which adds 10 mm of passive spread to the 90 mm
  servo-driven opening (100 mm maximum). The compliance is preloaded and one-sided,
  so the finger is soft normal to the grasp and still rigid along the rail. Because
  the extra motion comes from a spring and a guide rail rather than a second actuator,
  a single input per group of fingers is enough.
bio_scale_mm:
- 90.0
- 100.0
print_scale_mm:
- 45.0
- 95.0
fdm_evidence: []
other_print_evidence:
- three-finger link chain, hand body and socket frame, ABS printed on a Stratasys
  Fortus 250mc at 0.254 mm layers (paper says 3D printer and ABS resin, never FDM
  or filament), Yoshikawa et al. 2022
actuation:
- servo
- passive
parameters:
- name: over-travel angle of sprung link
  min: 0
  max: 30
  unit: deg
  note: rest pose 30 deg, folds to 0 deg under contact load
- name: passive spread added by over-travel
  min: 10
  max: 10
  unit: mm
  note: 90 mm driven opening versus 100 mm passive maximum
- name: finger span (open)
  min: 90
  max: 100
  unit: mm
  note: sized to close on a standard plastic bottle
- name: torsion spring rate
  min: 11.5
  max: 11.5
  unit: N mm/deg
  note: steel torsion spring at joint2; a printed TPU/PETG hinge web must be tuned
    to this rate
- name: joint1 pin diameter
  min: 1.6
  max: 1.6
  unit: mm
  note: stainless pin, ends bent for retention
- name: joint2 screw diameter
  min: 2.6
  max: 2.6
  unit: mm
  note: M2.6 acts as the sprung hinge axis
- name: fingertip cap thickness
  min: 0.9
  max: 0.9
  unit: mm
  note: silicone cap over the printed finger; a printed TPU skin could substitute
- name: print layer height
  min: 0.254
  max: 0.254
  unit: mm
  note: resolution the ABS links were extruded at, useful as the tolerance floor for
    printed pivots
references:
- doi: 10.1109/tnsre.2022.3223531
  arxiv: null
  title: 'Finch: Prosthetic Arm With Three Opposing Fingers Controlled by a Muscle
    Bulge'
  year: 2022
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_tarsal_chain_with_torsion_spring_return and blk_reciprocal_finger_collateral_ligament_pair
  (both biological, none printed); this card contributes the printed, dimensioned
  version: one spring-preloaded passive end-link giving 10 mm of measured over-travel
  inside a servo-driven linkage finger. bio_scale_mm is not an organism size - the
  source reports only device dimensions, so the finger span it gives (90 mm driven,
  100 mm with the sprung link) is entered and flagged. print_scale_mm 45-95 mm is
  the finger alone, so the brick carries joint1, joint2 and the rail. Risks: the durability
  test broke a joint1 steel pin after repeated cycling (the extracted number reads
  80100 and is ambiguous, quoted as-is rather than inferred), so a printed pin or
  integral hinge is the weak element; replacing the 11.5 N mm/deg steel torsion spring
  with a printed flexure is the part of this mechanism that is not yet demonstrated
  by any source here.'
provenance:
  query: linkage-driven prosthetic finger 3D printed servo
  seed: k015
  source: openalex
  worker: k015
  batch: 2
---

# Spring-checked over-travel finger link

Organism: none surveyed (engineered ABS finger chain; the elastic last link plays the role of a ligament check-restraint at a vertebrate digit joint).

Structure. The final link of each finger is hinged to the preceding link about a stainless steel torsion spring, and a polyacetal guide pin on that preceding link rides a rail that shapes the whole finger path. Joint1 turns on a 1.6 mm pin with bent ends for retention, joint2 on an M2.6 screw, and the finger wears a 0.9 mm silicone cap.

Function. The sprung link keeps travelling after the drive has reached its stop, so the finger adapts to irregular and fragile objects - the device held a tomato without crushing it and picked up a sheet of paper - while the rail takes the side load that would otherwise rack the joints.

Mechanism. At rest the spring holds the last link out at 30 degrees; contact torque rotates it back toward 0 degrees, which adds 10 mm of passive spread to the 90 mm servo-driven opening (100 mm maximum). The compliance is preloaded and one-sided, so the finger is soft normal to the grasp and still rigid along the rail. Because the extra motion comes from a spring and a guide rail rather than a second actuator, a single input per group of fingers is enough.

Scale: organism 90 to 100 mm; proposed brick 45 to 95 mm.

Other print evidence (not FDM):
- three-finger link chain, hand body and socket frame, ABS printed on a Stratasys Fortus 250mc at 0.254 mm layers (paper says 3D printer and ABS resin, never FDM or filament), Yoshikawa et al. 2022

References:
- Finch: Prosthetic Arm With Three Opposing Fingers Controlled by a Muscle Bulge (2022), doi:10.1109/tnsre.2022.3223531

Notes. Overlaps blk_tarsal_chain_with_torsion_spring_return and blk_reciprocal_finger_collateral_ligament_pair (both biological, none printed); this card contributes the printed, dimensioned version: one spring-preloaded passive end-link giving 10 mm of measured over-travel inside a servo-driven linkage finger. bio_scale_mm is not an organism size - the source reports only device dimensions, so the finger span it gives (90 mm driven, 100 mm with the sprung link) is entered and flagged. print_scale_mm 45-95 mm is the finger alone, so the brick carries joint1, joint2 and the rail. Risks: the durability test broke a joint1 steel pin after repeated cycling (the extracted number reads 80100 and is ambiguous, quoted as-is rather than inferred), so a printed pin or integral hinge is the weak element; replacing the 11.5 N mm/deg steel torsion spring with a printed flexure is the part of this mechanism that is not yet demonstrated by any source here.
