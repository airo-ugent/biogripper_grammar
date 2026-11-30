---
id: blk_octopus_sleeve_inflated_against_tendons
name: Octopus sleeve inflated against tendons
organism: Octopoda (octopus arm, class Cephalopoda) - muscular hydrostat with longitudinal
  and transverse muscle groups
structure: 'In the animal, axial (longitudinal) and circumferential (transverse/radial)
  muscle bands act against each other with no rigid skeleton anywhere in the arm.
  Stilli et al. copy that as a hybrid antagonistic set in which the body itself is
  the antagonist: an inflatable sleeve whose pressure opposes a bundle of tendons
  running along its axis, so the whole manipulator is one continuous actuator rather
  than a chain of joints.'
function: 'The octopus uses the two opposing muscle groups to produce bending, elongation
  and shortening while setting arm stiffness over a wide range. The robot additionally
  shrinks: pumped up it reaches full volume, deflated it collapses to just its skin
  and tendons, many times smaller than inflated, and can then be stiffened again for
  the working pass.'
mechanism: 'Pressurising the sleeve puts the wall in hoop tension while the tendons
  pull axially, so either side of the antagonism can be driven and co-activation raises
  stiffness across the whole length. Bending, elongation and stiffening are demonstrated
  as proof of concept. For a gripper the interesting consequence is the shrunken state:
  a flat, tendon-reinforced skin slips into a gap or bore, then inflates and pre-tensions
  to carry scraping load once inside.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 40.0
- 160.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
parameters:
- name: sleeve segment length
  min: 40
  max: 160
  unit: mm
  note: my proposal for a printed finger or wrist sleeve on a cobot cleaning gripper
- name: inflated outer diameter
  min: 15
  max: 40
  unit: mm
  note: my proposal; no dimension in the abstract
- name: wall thickness of the printed bladder
  min: 0.8
  max: 2.4
  unit: mm
  note: my proposal for an airtight multi-wall TPU print; source gives none
- name: axial tendon count
  min: 3
  max: 6
  unit: count
  note: my proposal for bending in any direction plus pure stiffening
- name: shrink ratio inflated to flat
  min: 3
  max: 10
  unit: ratio
  note: source says only 'many times smaller' when deflated - qualitative, this span
    is my reading
references:
- doi: 10.1109/iros.2014.6942899
  arxiv: null
  title: Shrinkable, stiffness-controllable soft manipulator based on a bio-inspired
    antagonistic actuation principle
  year: 2014
  resolved: true
- doi: 10.1109/tase.2024.3462958
  arxiv: '2306.03865'
  title: Simultaneous Position-and-Stiffness Control of Underactuated Antagonistic
    Tendon-Driven Continuum Robots
  year: 2024
  resolved: true
tags:
- stiffen
- conform
- reach
- wipe
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: the anatomy side is covered by blk_octopus_arm_muscular_hydrostat
  and blk_crossed_oblique_bands_of_octopus_arm, and the taper by blk_log_spiral; the
  tendon-stiffening side by blk_pretensioned_tension_only_spine_chain and blk_balanced_two_tendon_stiffness_control.
  New: the antagonism between an inflatable body wall and axial tendons, which buys
  a shrink-to-flat state no tendon-only brick has - useful for reaching into a gap
  or pipe and stiffening only after insertion (tags reach + stiffen). Yi 2024 is cited
  here because its model class explicitly covers the deployable/shrinkable tendon-driven
  arm and gives the control treatment for open-loop stiffening of a cable pair that
  compresses or expands the body. CAVEAT for the library: this brick needs a pressure
  source, so it sits awkwardly in a batch whose mechanism class is TPU/PETG/PLA tendon
  or servo stiffness; the FDM route is a printed TPU bladder, and neither source discloses
  a print process or material, hence empty evidence lists and the low confidence.
  bio_scale_mm is my estimate for an octopus arm segment; the source reports no sizes.'
provenance:
  query: antagonistic stiffness control tendon-driven joint
  seed: j024
  source: openalex
  worker: j024
  batch: 3
---

# Octopus sleeve inflated against tendons

Organism: Octopoda (octopus arm, class Cephalopoda) - muscular hydrostat with longitudinal and transverse muscle groups.

Structure. In the animal, axial (longitudinal) and circumferential (transverse/radial) muscle bands act against each other with no rigid skeleton anywhere in the arm. Stilli et al. copy that as a hybrid antagonistic set in which the body itself is the antagonist: an inflatable sleeve whose pressure opposes a bundle of tendons running along its axis, so the whole manipulator is one continuous actuator rather than a chain of joints.

Function. The octopus uses the two opposing muscle groups to produce bending, elongation and shortening while setting arm stiffness over a wide range. The robot additionally shrinks: pumped up it reaches full volume, deflated it collapses to just its skin and tendons, many times smaller than inflated, and can then be stiffened again for the working pass.

Mechanism. Pressurising the sleeve puts the wall in hoop tension while the tendons pull axially, so either side of the antagonism can be driven and co-activation raises stiffness across the whole length. Bending, elongation and stiffening are demonstrated as proof of concept. For a gripper the interesting consequence is the shrunken state: a flat, tendon-reinforced skin slips into a gap or bore, then inflates and pre-tensions to carry scraping load once inside.

Scale: organism 20 to 80 mm; proposed brick 40 to 160 mm.

References:
- Shrinkable, stiffness-controllable soft manipulator based on a bio-inspired antagonistic actuation principle (2014), doi:10.1109/iros.2014.6942899
- Simultaneous Position-and-Stiffness Control of Underactuated Antagonistic Tendon-Driven Continuum Robots (2024), doi:10.1109/tase.2024.3462958

Notes. Overlap: the anatomy side is covered by blk_octopus_arm_muscular_hydrostat and blk_crossed_oblique_bands_of_octopus_arm, and the taper by blk_log_spiral; the tendon-stiffening side by blk_pretensioned_tension_only_spine_chain and blk_balanced_two_tendon_stiffness_control. New: the antagonism between an inflatable body wall and axial tendons, which buys a shrink-to-flat state no tendon-only brick has - useful for reaching into a gap or pipe and stiffening only after insertion (tags reach + stiffen). Yi 2024 is cited here because its model class explicitly covers the deployable/shrinkable tendon-driven arm and gives the control treatment for open-loop stiffening of a cable pair that compresses or expands the body. CAVEAT for the library: this brick needs a pressure source, so it sits awkwardly in a batch whose mechanism class is TPU/PETG/PLA tendon or servo stiffness; the FDM route is a printed TPU bladder, and neither source discloses a print process or material, hence empty evidence lists and the low confidence. bio_scale_mm is my estimate for an octopus arm segment; the source reports no sizes.
