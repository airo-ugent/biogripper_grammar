---
id: blk_printed_spacer_disc_tendon_stack
name: Printed spacer-disc tendon stack
organism: None reported in the source (single-section tendon-driven continuum robot);
  closest mechanical counterpart in the library is a vertebral column with offset
  tendon nodes
structure: A 400 mm spring-steel backbone of 0.9 mm radius carries eight equally spaced
  printed discs. Four 0.45 mm braided aramid lines run parallel to the backbone at
  a 1.8 mm offset from it, threaded near each disc rim, and are pulled by bus servos
  at the base.
function: Produces a continuously curved, jointless slender arm that can be steered
  into confined spaces and follow a curved surface, with no pin axes to align and
  a small diameter-to-length ratio.
mechanism: Each line is a moment arm about the stiff neutral backbone, so shortening
  one bends the section away from it and the shape is treated as constant curvature
  from tendon displacement alone. The discs hold the lines at their design radius
  and stop them bowing inward when the section curls. The backbone's own hysteresis,
  backlash and dead zone are large enough that the authors close the loop on images
  from a camera fixed to the tip instead of on tendon position.
bio_scale_mm:
- 1.8
- 400.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence:
- Tendon spacer discs, PLA filament, Abdulhafiz et al. 2021
other_print_evidence:
- Custom eye-in-hand camera fixture at the robot tip, 3D printed, process unstated,
  Abdulhafiz et al. 2021
actuation:
- tendon
- servo
parameters:
- name: tendon count
  min: 4
  max: 4
  unit: '-'
  note: four lines around the backbone; the angular spacing is stated in the source
    but the number was stripped in extraction (four lines imply 90 deg)
- name: tendon diameter
  min: 0.45
  max: 0.45
  unit: mm
  note: braided Kevlar line
- name: tendon offset from backbone
  min: 1.8
  max: 1.8
  unit: mm
  note: the moment arm that sets curvature per unit pull
- name: backbone length
  min: 400
  max: 400
  unit: mm
  note: spring steel, Young's modulus 207 GPa, density 7800 kg/m3
- name: backbone radius
  min: 0.9
  max: 0.9
  unit: mm
  note: slender core; the printed disc gives the section its outer diameter
- name: disc count
  min: 8
  max: 8
  unit: '-'
  note: equally spaced to the tip, bonded to the backbone with steel-reinforced epoxy
- name: disc pitch
  min: 50
  max: 50
  unit: mm
  note: derived by me from 8 discs over a 400 mm backbone; the source gives count
    and equal spacing, not pitch
- name: tendon breaking strength
  min: 31.75
  max: 31.75
  unit: kg
  note: prototype specification table
references:
- doi: null
  arxiv: '2111.02580'
  title: Deep Direct Visual Servoing of Tendon-Driven Continuum Robots
  year: 2021
  resolved: true
- doi: null
  arxiv: '2604.18961'
  title: AI-Enabled Image-Based Hybrid Vision/Force Control of Tendon-Driven Aerial
    Continuum Manipulators
  year: 2026
  resolved: true
tags:
- reach
- conform
- wipe
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_spring_spaced_tendon_disc_stack (verified, Homo sapiens carpal/intervertebral
  analogue) and blk_offset_tendon_nodes_on_a_vertebra: what this adds is the only
  explicit FDM instance in the seed (PLA-filament tendon spacer discs) plus hard numbers
  for offset, tendon gauge and disc count. Print-scale 40-150 mm is my proposal, the
  source''s own section is 400 mm and far too slender to be a gripper brick; the geometry
  is scale-free if the offset-to-disc-bore ratio is preserved. The tip fixture is
  a useful sub-brick: a printed mount that stands an eye-in-hand camera off the last
  disc, which is how these papers sense a compliant arm without joint sensors. 2604.18961
  contributes control evidence only, no geometry: constant-strain tendon continuum
  models with hybrid vision/force regulation of the normal contact force during manipulation,
  which is the requirement a wiping pass on a curved surface puts on such a section.
  The organism field is honest about the source naming no animal.'
provenance:
  query: servo tendon hand
  seed: v011
  source: arxiv
  worker: v011
  batch: 2
---

# Printed spacer-disc tendon stack

Organism: None reported in the source (single-section tendon-driven continuum robot); closest mechanical counterpart in the library is a vertebral column with offset tendon nodes.

Structure. A 400 mm spring-steel backbone of 0.9 mm radius carries eight equally spaced printed discs. Four 0.45 mm braided aramid lines run parallel to the backbone at a 1.8 mm offset from it, threaded near each disc rim, and are pulled by bus servos at the base.

Function. Produces a continuously curved, jointless slender arm that can be steered into confined spaces and follow a curved surface, with no pin axes to align and a small diameter-to-length ratio.

Mechanism. Each line is a moment arm about the stiff neutral backbone, so shortening one bends the section away from it and the shape is treated as constant curvature from tendon displacement alone. The discs hold the lines at their design radius and stop them bowing inward when the section curls. The backbone's own hysteresis, backlash and dead zone are large enough that the authors close the loop on images from a camera fixed to the tip instead of on tendon position.

Scale: organism 1.8 to 400 mm; proposed brick 40 to 150 mm.

FDM evidence:
- Tendon spacer discs, PLA filament, Abdulhafiz et al. 2021

Other print evidence (not FDM):
- Custom eye-in-hand camera fixture at the robot tip, 3D printed, process unstated, Abdulhafiz et al. 2021

References:
- Deep Direct Visual Servoing of Tendon-Driven Continuum Robots (2021), arXiv:2111.02580
- AI-Enabled Image-Based Hybrid Vision/Force Control of Tendon-Driven Aerial Continuum Manipulators (2026), arXiv:2604.18961

Notes. Overlaps blk_spring_spaced_tendon_disc_stack (verified, Homo sapiens carpal/intervertebral analogue) and blk_offset_tendon_nodes_on_a_vertebra: what this adds is the only explicit FDM instance in the seed (PLA-filament tendon spacer discs) plus hard numbers for offset, tendon gauge and disc count. Print-scale 40-150 mm is my proposal, the source's own section is 400 mm and far too slender to be a gripper brick; the geometry is scale-free if the offset-to-disc-bore ratio is preserved. The tip fixture is a useful sub-brick: a printed mount that stands an eye-in-hand camera off the last disc, which is how these papers sense a compliant arm without joint sensors. 2604.18961 contributes control evidence only, no geometry: constant-strain tendon continuum models with hybrid vision/force regulation of the normal contact force during manipulation, which is the requirement a wiping pass on a curved surface puts on such a section. The organism field is honest about the source naming no animal.
