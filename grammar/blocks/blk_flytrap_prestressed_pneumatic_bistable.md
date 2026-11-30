---
id: blk_flytrap_prestressed_pneumatic_bistable
name: Flytrap prestressed pneumatic bistable actuator
organism: Dionaea muscipula (Venus flytrap), snap-trap lobes and prestressed midrib
structure: Two separated 3D-printed pneumatic chambers bonded to a central prestressed
  steel shell, so the shell's bistability is shared with the chambers rather than
  the chambers carrying their own curvature. A two-finger gripper is built from the
  same element.
function: It stores elastic energy the way the flytrap lobe does, so the actuator
  outputs more tip force and carries more load than a plain dual-chamber bellows at
  the same input pressure, and it also gains stiffness and a larger bending angle
  and faster actuation - demonstrated gripping and holding various objects.
mechanism: Pressurising the chambers loads the prestressed shell until it snaps through
  from one stable state to the other, releasing stored elastic energy as a burst of
  curvature instead of relying on pressure alone. The shell preloads the bending so
  the pressure required to trigger the transition is a derived, predictable quantity,
  and between snaps the shell makes the actuator stiffer against the load.
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- two separated actuation chambers of a bistable reinforced soft actuator, 3D-printed
  with material and process unstated, Wang 2020
actuation:
- pneumatic
- passive
- other
parameters:
- name: actuator length
  min: 60
  max: 120
  unit: mm
  note: chosen for a gripper finger; the source gives no dimensions
- name: chamber width
  min: 10
  max: 30
  unit: mm
  note: the two separated chambers flanking the shell
- name: shell thickness
  min: 0.2
  max: 1
  unit: mm
  note: the prestressed steel shell in the source; a printed PETG ribbon would need
    to be stiffer to match
- name: prestress curvature
  min: 10
  max: 60
  unit: deg
  note: how far the shell is bent in when built in; sets the stored energy and the
    trigger pressure
- name: triggering pressure
  min: null
  max: null
  unit: kPa
  note: derived and validated experimentally in the source but not quoted in the abstract
- name: bending angle
  min: 0
  max: 90
  unit: deg
  note: reported as improved over a dual-chamber actuator at the same pressure, no
    value in the abstract
references:
- doi: 10.1088/1748-3190/aba091
  arxiv: null
  title: A soft pneumatic bistable reinforced actuator bioinspired by Venus Flytrap
    with enhanced grasping capability
  year: 2020
  resolved: true
tags:
- grasp
- lock
- stiffen
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this restates tip_bistable (Venus flytrap snap). Per the brief a
  restatement needs a printed build or a measured snap force - it has a printed build
  (two 3D-printed actuation chambers) but the abstract does not say FDM or name a
  filament, so the build goes in other_print_evidence and no FDM line is claimed.
  What it adds beyond that brick is the reinforcement idea, a separate prestressed
  shell that carries the snap while the chambers only supply the trigger, and the
  measured direction of the gain (block tip force, load capacity, stiffness, actuation
  speed, bending angle all improved over a dual-chamber actuator at the same pressure).
  MEASURED VALUES: none - no snap force in N, no trigger pressure in kPa, no closure
  time, all quantities are stated only as improved or as derived and validated. No
  full text was available for this hit, so it is carded from the abstract alone. The
  brick proposal is the printed version of the reinforcement: a PETG snap ribbon bonded
  inside a TPU 95A pneumatic finger, which is how the same bistability could be had
  without steel. bio_scale_mm [15,40] is a nominal flytrap-lobelength, not reported
  by this source.'
provenance:
  query: slap bracelet bistable
  seed: s019
  source: openalex
  worker: s019
  batch: 4
---

# Flytrap prestressed pneumatic bistable actuator

Organism: Dionaea muscipula (Venus flytrap), snap-trap lobes and prestressed midrib.

Structure. Two separated 3D-printed pneumatic chambers bonded to a central prestressed steel shell, so the shell's bistability is shared with the chambers rather than the chambers carrying their own curvature. A two-finger gripper is built from the same element.

Function. It stores elastic energy the way the flytrap lobe does, so the actuator outputs more tip force and carries more load than a plain dual-chamber bellows at the same input pressure, and it also gains stiffness and a larger bending angle and faster actuation - demonstrated gripping and holding various objects.

Mechanism. Pressurising the chambers loads the prestressed shell until it snaps through from one stable state to the other, releasing stored elastic energy as a burst of curvature instead of relying on pressure alone. The shell preloads the bending so the pressure required to trigger the transition is a derived, predictable quantity, and between snaps the shell makes the actuator stiffer against the load.

Scale: organism 15 to 40 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- two separated actuation chambers of a bistable reinforced soft actuator, 3D-printed with material and process unstated, Wang 2020

References:
- A soft pneumatic bistable reinforced actuator bioinspired by Venus Flytrap with enhanced grasping capability (2020), doi:10.1088/1748-3190/aba091

Notes. Overlap: this restates tip_bistable (Venus flytrap snap). Per the brief a restatement needs a printed build or a measured snap force - it has a printed build (two 3D-printed actuation chambers) but the abstract does not say FDM or name a filament, so the build goes in other_print_evidence and no FDM line is claimed. What it adds beyond that brick is the reinforcement idea, a separate prestressed shell that carries the snap while the chambers only supply the trigger, and the measured direction of the gain (block tip force, load capacity, stiffness, actuation speed, bending angle all improved over a dual-chamber actuator at the same pressure). MEASURED VALUES: none - no snap force in N, no trigger pressure in kPa, no closure time, all quantities are stated only as improved or as derived and validated. No full text was available for this hit, so it is carded from the abstract alone. The brick proposal is the printed version of the reinforcement: a PETG snap ribbon bonded inside a TPU 95A pneumatic finger, which is how the same bistability could be had without steel. bio_scale_mm [15,40] is a nominal flytrap-lobelength, not reported by this source.
