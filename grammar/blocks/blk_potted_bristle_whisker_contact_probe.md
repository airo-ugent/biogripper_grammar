---
id: blk_potted_bristle_whisker_contact_probe
name: Potted bristle whisker contact probe
organism: Lepidoptera larva (caterpillar) sensory setae, abstracted by the authors
  into an artificial bristle; the paper names no species
structure: One plastic filament 53 mm long bonded into a silicone potting mound (Ecoflex
  00-30) cast over a buried absolute pressure sensor (LPS33HW), carried at the tip
  of a helical-compression-spring backbone (21 mm OD, 18 mm ID, 75 mm total, 70 mm
  effective) pulled by four tendons from servo-driven pulleys.
function: 'Gives long-reach, non-invasive touch detection at the end of a floppy probe:
  contact anywhere along the filament is reported, so the robot can feel for the surface
  of an object inside a duct and rebuild a coarse height map over a 200 x 200 mm scan.'
mechanism: Lateral load on the filament is carried to its root, where it squeezes
  the silicone potting; the embedded pressure sensor reads a step of about 15 hPa,
  a threshold picked from pilot data to separate real contact from pressure noise.
  On contact the body retracts axially instead of dragging sideways, which stops the
  filament slipping along the surface and makes the same point re-probable; the extension
  distance that regains contact becomes the measured height. Because the bristle only
  reports yes/no contact, position comes from the tendon kinematics, whose mean error
  was 4.32 mm.
bio_scale_mm:
- 53.0
- 75.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Actuator holding-base components and tendon pulleys 3D printed, process and material
  not stated, Hu 2026 (arXiv 2603.09745)
actuation:
- passive
- tendon
- servo
parameters:
- name: bristle filament length
  min: 53
  max: 53
  unit: mm
  note: plastic filament working as the artificial seta
- name: contact detection threshold
  min: 15
  max: 15
  unit: hPa
  note: absolute pressure change from pilot data; sets how soft a bristle tip may
    be before contacts are missed
- name: effective bending length
  min: 20
  max: 70
  unit: mm
  note: spring compresses to 20 mm within the motor torque budget
- name: backbone spring outer diameter
  min: 21
  max: 21
  unit: mm
  note: inner diameter 18 mm; wall is set by the spring, not printed
- name: backbone axial stiffness
  min: 220
  max: 220
  unit: N/m
  note: chosen to match motor torque; a printed TPU column would replace this metal
    spring
- name: tendon count
  min: 4
  max: 4
  unit: count
  note: four micro-filament braided lines, one per MG996R servo, 0-120 deg travel
- name: pulley diameter
  min: 70
  max: 70
  unit: mm
  note: 3D-printed pulleys on each servo
- name: mean position error
  min: 4.32
  max: 4.32
  unit: mm
  note: constant-curvature model plus open-loop tendon control; probe step in the
    scan was 10 mm
references:
- doi: null
  arxiv: '2603.09745'
  title: Caterpillar-Inspired Spring-Based Compressive Continuum Robot for Bristle-based
    Exploration
  year: 2026
  resolved: true
tags:
- reach
- grasp
- conform
- clean
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps blk_artificial_bristle_contact_whisker (the authors credit the same
  artificial-bristle design, Xiao and Wachs) and blk_follicle_potted_sensing_bristle
  / blk_resilin_graded_bristle_socket for the potted-socket idea; new material is
  the concrete numbers (53 mm filament, 15 hPa step, Ecoflex 00-30 potting) and the
  axial-retract-on-contact probing strategy, which is the part a wiping finger needs:
  sense the surface without dragging the bristle, so it does not scratch the workpiece.
  Doubt: the bristle here is a bought monofilament, not a printed element, and the
  socket is cast silicone, so a monolithic TPU print of bristle plus potting is untested;
  printed TPU would be stiffer at the root and needs a shorter filament or a thinner
  wall. No FDM claim is available from the source (process unstated), so the class
  requirement is unmet here. No embedded instructions in the fetched text.'
provenance:
  query: bristle robot
  seed: p002
  source: arxiv
  worker: p002
  batch: 3
---

# Potted bristle whisker contact probe

Organism: Lepidoptera larva (caterpillar) sensory setae, abstracted by the authors into an artificial bristle; the paper names no species.

Structure. One plastic filament 53 mm long bonded into a silicone potting mound (Ecoflex 00-30) cast over a buried absolute pressure sensor (LPS33HW), carried at the tip of a helical-compression-spring backbone (21 mm OD, 18 mm ID, 75 mm total, 70 mm effective) pulled by four tendons from servo-driven pulleys.

Function. Gives long-reach, non-invasive touch detection at the end of a floppy probe: contact anywhere along the filament is reported, so the robot can feel for the surface of an object inside a duct and rebuild a coarse height map over a 200 x 200 mm scan.

Mechanism. Lateral load on the filament is carried to its root, where it squeezes the silicone potting; the embedded pressure sensor reads a step of about 15 hPa, a threshold picked from pilot data to separate real contact from pressure noise. On contact the body retracts axially instead of dragging sideways, which stops the filament slipping along the surface and makes the same point re-probable; the extension distance that regains contact becomes the measured height. Because the bristle only reports yes/no contact, position comes from the tendon kinematics, whose mean error was 4.32 mm.

Scale: organism 53 to 75 mm; proposed brick 15 to 50 mm.

Other print evidence (not FDM):
- Actuator holding-base components and tendon pulleys 3D printed, process and material not stated, Hu 2026 (arXiv 2603.09745)

References:
- Caterpillar-Inspired Spring-Based Compressive Continuum Robot for Bristle-based Exploration (2026), arXiv:2603.09745

Notes. Overlaps blk_artificial_bristle_contact_whisker (the authors credit the same artificial-bristle design, Xiao and Wachs) and blk_follicle_potted_sensing_bristle / blk_resilin_graded_bristle_socket for the potted-socket idea; new material is the concrete numbers (53 mm filament, 15 hPa step, Ecoflex 00-30 potting) and the axial-retract-on-contact probing strategy, which is the part a wiping finger needs: sense the surface without dragging the bristle, so it does not scratch the workpiece. Doubt: the bristle here is a bought monofilament, not a printed element, and the socket is cast silicone, so a monolithic TPU print of bristle plus potting is untested; printed TPU would be stiffer at the root and needs a shorter filament or a thinner wall. No FDM claim is available from the source (process unstated), so the class requirement is unmet here. No embedded instructions in the fetched text.
