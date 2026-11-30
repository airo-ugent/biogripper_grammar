---
id: blk_nonlinear_elastic_series_muscle_unit
name: Nonlinear elastic series muscle unit
organism: Vertebrata skeletal muscle (mammalian limb muscle-tendon unit with a series
  elastic component); ANLES is the robotic mimic
structure: An elastic body with a deliberately non-linear force-extension curve sits
  in series between the motor and the tendon, replacing the linear spring of a conventional
  series-elastic drive. Each degree of freedom is spanned by two such units acting
  against each other across the joint, six or eight of them driving a three-DOF joint
  in the simulated version.
function: Gives the joint a load-dependent natural stiffness that rises with force
  the way muscle does, so the same actuator filters impacts, stores and returns energy,
  and can be made soft or hard on command.
mechanism: Because the series element is nonlinear, its tangent stiffness depends
  on where the operating point sits, so commanding both members of an antagonistic
  pair sets joint angle and joint stiffness independently through a basic allocation
  formula. Koganezawa's simulation of a 3-DOF joint with six or eight individually
  controlled units and Amemiya and Koganezawa's 1-DOF experiments both demonstrate
  posture and stiffness being controlled separately this way.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: series elastic element free length
  min: 15
  max: 60
  unit: mm
  note: 'my proposal: a printable TPU spring block inline with the cable at a finger
    root or wrist'
- name: tangent-stiffness rise across working travel
  min: 2
  max: 10
  unit: ratio
  note: the nonlinearity that makes the scheme work; neither source gives a number,
    so this is a design target spanned by infill or wall grading
- name: series elements per joint
  min: 2
  max: 2
  unit: count
  note: antagonistic; 6 or 8 for a 3-DOF joint in the simulation
- name: DOF driven per cluster
  min: 1
  max: 3
  unit: count
  note: 1-DOF joint built and 3-DOF joint simulated
- name: working deflection of the elastic element
  min: 2
  max: 15
  unit: mm
  note: my proposal, bounded by TPU yield at the strains needed for a pretension knob
references:
- doi: 10.1109/iros.2005.1545354
  arxiv: null
  title: Mechanical stiffness control for antagonistically driven joints
  year: 2005
  resolved: true
- doi: 10.1299/jsmermd.2007._1a2-c02_1
  arxiv: null
  title: 1A2-C02 Stiffness Control of Antagonistically Driven joints mechanism
  year: 2007
  resolved: true
tags:
- stiffen
- conform
- grasp
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: same family as blk_series_elastic_tendon_tension_block, blk_muscle_tendon_series_elastic_joint
  (merged), blk_strain_stiffening_series_elastic_tendon (stick-insect leg) and blk_golgi_tendon_organ_series_elastic_force.
  New contribution: neither of those bricks cites Koganezawa, and the point these
  two papers make hard is that the series elasticity must be NONLINEAR for angle and
  stiffness to be independently assignable - a linear spring leaves the two coupled.
  That maps directly onto a printed brick: a graded-infill or variable-wall TPU spring
  whose rate rises with deflection. Doubt: both sources stop at simulation (2005)
  and a laboratory 1-DOF apparatus (2007) with no material, size or print disclosure;
  the reported force/stiffness numbers are not given in the abstracts, so the parameters
  above are design targets and are labelled as such. bio_scale_mm is my estimate for
  a motor unit / short muscle-tendon span, no size reported by the sources.'
provenance:
  query: antagonistic stiffness control tendon-driven joint
  seed: j024
  source: openalex
  worker: j024
  batch: 3
---

# Nonlinear elastic series muscle unit

Organism: Vertebrata skeletal muscle (mammalian limb muscle-tendon unit with a series elastic component); ANLES is the robotic mimic.

Structure. An elastic body with a deliberately non-linear force-extension curve sits in series between the motor and the tendon, replacing the linear spring of a conventional series-elastic drive. Each degree of freedom is spanned by two such units acting against each other across the joint, six or eight of them driving a three-DOF joint in the simulated version.

Function. Gives the joint a load-dependent natural stiffness that rises with force the way muscle does, so the same actuator filters impacts, stores and returns energy, and can be made soft or hard on command.

Mechanism. Because the series element is nonlinear, its tangent stiffness depends on where the operating point sits, so commanding both members of an antagonistic pair sets joint angle and joint stiffness independently through a basic allocation formula. Koganezawa's simulation of a 3-DOF joint with six or eight individually controlled units and Amemiya and Koganezawa's 1-DOF experiments both demonstrate posture and stiffness being controlled separately this way.

Scale: organism 5 to 60 mm; proposed brick 15 to 60 mm.

References:
- Mechanical stiffness control for antagonistically driven joints (2005), doi:10.1109/iros.2005.1545354
- 1A2-C02 Stiffness Control of Antagonistically Driven joints mechanism (2007), doi:10.1299/jsmermd.2007._1a2-c02_1

Notes. Overlap: same family as blk_series_elastic_tendon_tension_block, blk_muscle_tendon_series_elastic_joint (merged), blk_strain_stiffening_series_elastic_tendon (stick-insect leg) and blk_golgi_tendon_organ_series_elastic_force. New contribution: neither of those bricks cites Koganezawa, and the point these two papers make hard is that the series elasticity must be NONLINEAR for angle and stiffness to be independently assignable - a linear spring leaves the two coupled. That maps directly onto a printed brick: a graded-infill or variable-wall TPU spring whose rate rises with deflection. Doubt: both sources stop at simulation (2005) and a laboratory 1-DOF apparatus (2007) with no material, size or print disclosure; the reported force/stiffness numbers are not given in the abstracts, so the parameters above are design targets and are labelled as such. bio_scale_mm is my estimate for a motor unit / short muscle-tendon span, no size reported by the sources.
