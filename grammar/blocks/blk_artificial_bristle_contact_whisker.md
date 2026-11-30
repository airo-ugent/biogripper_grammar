---
id: blk_artificial_bristle_contact_whisker
name: Artificial bristle contact whisker
organism: Lepidoptera larva (caterpillar) sensory setae, abstracted as an artificial
  bristle
structure: A single 53 mm plastic filament standing off the tip of a tendon-driven
  compressible body made from a compression spring (21 mm outer diameter, 18 mm inner
  diameter, 70 mm effective bending length), bonded through a soft Ecoflex 00-30 silicone
  layer onto a small piezoresistive pressure sensor.
function: It tells the robot the instant the tip touches an object or a duct wall,
  so a compliant arm can probe and reconstruct surfaces inside a confined space without
  having to press its body against them.
mechanism: Contact bends the slender filament, and the bend loads the silicone patch
  over the sensor; an absolute pressure change of 15 hPa separates a contact event
  from noise. On a flag the body shortens axially to break contact and then re-extends
  to probe again, so every touch is a normal-direction event rather than a lateral
  drag, which is what stops the filament from slipping along the surface; the extension
  at the flag is the measured height of the surface.
bio_scale_mm:
- 53.0
- 53.0
print_scale_mm:
- 15.0
- 55.0
fdm_evidence: []
other_print_evidence:
- holding-base and actuator housing parts and the 70 mm tendon pulleys, process unstated,
  Hu, She & Wachs 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: bristle length
  min: 53
  max: 53
  unit: mm
  note: 5.3 cm plastic filament used as the artificial bristle (Hu et al. 2026)
- name: contact detection threshold
  min: 15
  max: 15
  unit: hPa
  note: absolute pressure change picked from pilot data to separate contact from non-contact
    fluctuation
- name: backbone spring outer diameter
  min: 21
  max: 21
  unit: mm
  note: with 18 mm inner diameter (Hu et al. 2026)
- name: effective bending length
  min: 70
  max: 70
  unit: mm
  note: of 75 mm total spring length, 5 mm is embedded in the two holders
- name: axial stiffness of backbone
  min: 220
  max: 220
  unit: N/m
  note: chosen to match the motor torque budget; the column compresses to 20 mm under
    that budget
- name: tendon count
  min: 4
  max: 4
  unit: count
  note: four micro-filament braided inextensible tendons on MG996R servos, 0-120 deg
    travel, 70 mm pulleys
- name: potting layer durometer
  min: null
  max: null
  unit: Shore 00
  note: Ecoflex 00-30 was named but its thickness in the source was not extracted
    as a number; this layer is what converts bristle bend into sensor pressure
- name: positional accuracy of the probe
  min: 2.06
  max: 4.32
  unit: mm
  note: mean error, pure compression and coupled bend-compress over 145 target positions;
    sets how fine a surface map the bristle can build
references:
- doi: null
  arxiv: '2603.09745'
  title: Caterpillar-Inspired Spring-Based Compressive Continuum Robot for Bristle-based
    Exploration
  year: 2026
  resolved: true
tags:
- reach
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: the bristle sits on top of pad_pocket (Hall taxel pocket with Halberd
  header) - this card contributes the compliant filament above the taxel plus the
  axial probe-and-retract strategy that keeps contact events normal instead of tangential,
  which pad_pocket has no source for. The spring backbone overlaps log_spiral and
  taper and needs no new brick. A 3-7 bristle version on a fingertip would let the
  gripper find the wall of a concave bowl or the bottom of a gap while wiping. SCALE
  CHOICE: print_scale_mm follows the one dimension the source gives for the bristle
  (53 mm) down to a 15 mm pad that a printed fingertip can carry; the whole reported
  apparatus is 21 mm OD by 70-75 mm, i.e. inside the 5-150 mm brick window. CAVEATS:
  bio_scale_mm is not a biological measurement - the source reports no caterpillar
  seta dimension, so both bounds are its 53 mm artificial bristle. Printing is only
  claimed for housing parts and pulleys and the process is unstated, so there is no
  FDM evidence; the bristle itself is a bought plastic filament. Reproducing the mechanism
  in print means potting a sensor into a printed socket, so the print reproduces the
  bristle and its mount, not the sensing.'
provenance:
  query: bristle robot
  seed: s085
  source: arxiv
  worker: s085
  batch: 1
---

# Artificial bristle contact whisker

Organism: Lepidoptera larva (caterpillar) sensory setae, abstracted as an artificial bristle.

Structure. A single 53 mm plastic filament standing off the tip of a tendon-driven compressible body made from a compression spring (21 mm outer diameter, 18 mm inner diameter, 70 mm effective bending length), bonded through a soft Ecoflex 00-30 silicone layer onto a small piezoresistive pressure sensor.

Function. It tells the robot the instant the tip touches an object or a duct wall, so a compliant arm can probe and reconstruct surfaces inside a confined space without having to press its body against them.

Mechanism. Contact bends the slender filament, and the bend loads the silicone patch over the sensor; an absolute pressure change of 15 hPa separates a contact event from noise. On a flag the body shortens axially to break contact and then re-extends to probe again, so every touch is a normal-direction event rather than a lateral drag, which is what stops the filament from slipping along the surface; the extension at the flag is the measured height of the surface.

Scale: organism 53 to 53 mm; proposed brick 15 to 55 mm.

Other print evidence (not FDM):
- holding-base and actuator housing parts and the 70 mm tendon pulleys, process unstated, Hu, She & Wachs 2026

References:
- Caterpillar-Inspired Spring-Based Compressive Continuum Robot for Bristle-based Exploration (2026), arXiv:2603.09745

Notes. OVERLAP: the bristle sits on top of pad_pocket (Hall taxel pocket with Halberd header) - this card contributes the compliant filament above the taxel plus the axial probe-and-retract strategy that keeps contact events normal instead of tangential, which pad_pocket has no source for. The spring backbone overlaps log_spiral and taper and needs no new brick. A 3-7 bristle version on a fingertip would let the gripper find the wall of a concave bowl or the bottom of a gap while wiping. SCALE CHOICE: print_scale_mm follows the one dimension the source gives for the bristle (53 mm) down to a 15 mm pad that a printed fingertip can carry; the whole reported apparatus is 21 mm OD by 70-75 mm, i.e. inside the 5-150 mm brick window. CAVEATS: bio_scale_mm is not a biological measurement - the source reports no caterpillar seta dimension, so both bounds are its 53 mm artificial bristle. Printing is only claimed for housing parts and pulleys and the process is unstated, so there is no FDM evidence; the bristle itself is a bought plastic filament. Reproducing the mechanism in print means potting a sensor into a printed socket, so the print reproduces the bristle and its mount, not the sensing.
