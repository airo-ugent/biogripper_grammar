---
id: blk_switchable_stiffness_adhesive_backing
name: Switchable-stiffness adhesive backing
organism: Gekkonidae footpad area scaling; engineered pressure-equalised and thermally
  switchable backings (Song and Sitti; Hoang and Phan)
structure: A fibrillar dry-adhesive membrane laminated onto a closed thin-walled chamber
  filled with pillar spacers, bracketed by a casing that spreads the preload evenly;
  the alternate version buries a thermally switchable filament in a sheet-shaped bending
  actuator.
function: 'Resolves the conflict that keeps adhesive grippers weak: the interface
  must be soft to hug a non-planar object yet stiff to carry its weight. The switch
  is made by pumping air or by heating, with no extra sensing hardware, and it is
  what gives a small unit a load that scales with its area like a gecko footpad.'
mechanism: 'Dropping the chamber pressure makes the atmosphere push the backing down
  onto the membrane; the internal spacers stop the collapsed chamber from sealing
  so the pressure keeps acting over the whole area, and the pull-off load spreads
  across all the fibres instead of tearing from the contact edge. Passive deformation
  helps rather than hurts, because lifting the spacers exposes more membrane to the
  pressure differential. Reported gain: about 26% of the membrane''s maximum adhesion,
  roughly 14x the same membrane with no load sharing, against 2 kPa for the plain
  soft membrane and 55 kPa rigid-backed. The thermal cousin hardens its backing in
  place (about 31 s to cool) and, with a gecko adhesive added, lifts holding force
  by up to 655% in gripping and 507% in pull-out.'
bio_scale_mm:
- 10.0
- 18.0
print_scale_mm:
- 18.0
- 60.0
fdm_evidence: []
other_print_evidence:
- soft gripper chamber bracketed by a 3D-printed plastic outer case, plus the earlier
  fibrillar-adhesive-on-membrane body, process unstated, Song 2017
- mushroom-shaped PDMS microfibres on a 250 um PDMS backing, moulded elastomer, not
  printed, Song 2017
- hydraulic sheet-shaped fabric bending actuators made by apparel engineering (sewn
  textile, not printing), Hoang 2021
actuation:
- pneumatic
- vacuum
- passive
- other
parameters:
- name: chamber diameter
  min: 18
  max: 18
  unit: mm
  note: source value (Song 2017)
- name: chamber wall thickness
  min: 0.6
  max: 1.0
  unit: mm
  note: 'source: 600 um soft chamber; rigid analysis version used 1 mm'
- name: internal spacer diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: 'source: pillar spacers that keep the collapsed chamber open to the pressure'
- name: adhesive backing thickness
  min: 0.25
  max: 0.25
  unit: mm
  note: 'source: PDMS backing under the fibres'
- name: fibre tip diameter
  min: 0.069
  max: 0.069
  unit: mm
  note: 'source: mushroom fibres; moulded, far below FDM capability'
- name: fibre height
  min: 0.042
  max: 0.042
  unit: mm
  note: 'source: 42 um; modelled at 50 um'
- name: preload for intimate contact
  min: 0.5
  max: 1.0
  unit: N
  note: 'source: depends on substrate radius of curvature'
- name: working pressure differential
  min: -47
  max: 0
  unit: kPa
  note: 'source: initial differential in a representative test'
references:
- doi: 10.1073/pnas.1620344114
  arxiv: null
  title: Controllable load sharing for soft adhesive interfaces on three-dimensional
    surfaces
  year: 2017
  resolved: true
- doi: 10.1016/j.sna.2021.112673
  arxiv: null
  title: Soft robotic fabric gripper with gecko adhesion and variable stiffness
  year: 2021
  resolved: true
tags:
- adhere
- conform
- stiffen
- grasp
confidence: 0.35
status: verified
restricted: false
notes: 'Class caveat worth flagging: the suction is internal to the backing, and the
  fibre array deliberately leaves a gap so no suction develops at the grasped face
  - the attachment itself stays dry - but the unit still needs a pump, so it is not
  a passive brick. Overlap: the backing idea meets blk_septate_per_segment_hydrostatic_chambers,
  blk_lateral_confinement_ring_for_soft_pad and the pad_plain spring/lattice bricks;
  the stiffness-switch half overlaps the batch''s tendon/servo stiffness-switching
  class and blk_conform_then_lock_dual_layer_jamming_palm. New: quantified load-sharing
  gains and a spacer-and-chamber geometry a printed pad could copy at coarse scale.
  FDM feasibility is the weak point: 0.4-0.6 mm chambers in TPU are near the print
  limit and the mushroom fibres need a mould, so confidence is 0.35 and a printed
  brick should use a taped or bonded adhesive laminate (cf. blk_printed_foam_tpu_pad_with_taped_friction)
  instead. Source states 3D-printed plastic parts without naming the process, so those
  go to other_print_evidence, not fdm_evidence. bio_scale_mm uses the 18 mm reported
  chamber as a proxy for the footpad-level unit; the gecko''s own footpad size is
  not given in these texts.'
provenance:
  query: gecko adhesive tendon-driven gripper load sharing
  seed: g032
  source: s2
  worker: g032
  batch: 3
---

# Switchable-stiffness adhesive backing

Organism: Gekkonidae footpad area scaling; engineered pressure-equalised and thermally switchable backings (Song and Sitti; Hoang and Phan).

Structure. A fibrillar dry-adhesive membrane laminated onto a closed thin-walled chamber filled with pillar spacers, bracketed by a casing that spreads the preload evenly; the alternate version buries a thermally switchable filament in a sheet-shaped bending actuator.

Function. Resolves the conflict that keeps adhesive grippers weak: the interface must be soft to hug a non-planar object yet stiff to carry its weight. The switch is made by pumping air or by heating, with no extra sensing hardware, and it is what gives a small unit a load that scales with its area like a gecko footpad.

Mechanism. Dropping the chamber pressure makes the atmosphere push the backing down onto the membrane; the internal spacers stop the collapsed chamber from sealing so the pressure keeps acting over the whole area, and the pull-off load spreads across all the fibres instead of tearing from the contact edge. Passive deformation helps rather than hurts, because lifting the spacers exposes more membrane to the pressure differential. Reported gain: about 26% of the membrane's maximum adhesion, roughly 14x the same membrane with no load sharing, against 2 kPa for the plain soft membrane and 55 kPa rigid-backed. The thermal cousin hardens its backing in place (about 31 s to cool) and, with a gecko adhesive added, lifts holding force by up to 655% in gripping and 507% in pull-out.

Scale: organism 10 to 18 mm; proposed brick 18 to 60 mm.

Other print evidence (not FDM):
- soft gripper chamber bracketed by a 3D-printed plastic outer case, plus the earlier fibrillar-adhesive-on-membrane body, process unstated, Song 2017
- mushroom-shaped PDMS microfibres on a 250 um PDMS backing, moulded elastomer, not printed, Song 2017
- hydraulic sheet-shaped fabric bending actuators made by apparel engineering (sewn textile, not printing), Hoang 2021

References:
- Controllable load sharing for soft adhesive interfaces on three-dimensional surfaces (2017), doi:10.1073/pnas.1620344114
- Soft robotic fabric gripper with gecko adhesion and variable stiffness (2021), doi:10.1016/j.sna.2021.112673

Notes. Class caveat worth flagging: the suction is internal to the backing, and the fibre array deliberately leaves a gap so no suction develops at the grasped face - the attachment itself stays dry - but the unit still needs a pump, so it is not a passive brick. Overlap: the backing idea meets blk_septate_per_segment_hydrostatic_chambers, blk_lateral_confinement_ring_for_soft_pad and the pad_plain spring/lattice bricks; the stiffness-switch half overlaps the batch's tendon/servo stiffness-switching class and blk_conform_then_lock_dual_layer_jamming_palm. New: quantified load-sharing gains and a spacer-and-chamber geometry a printed pad could copy at coarse scale. FDM feasibility is the weak point: 0.4-0.6 mm chambers in TPU are near the print limit and the mushroom fibres need a mould, so confidence is 0.35 and a printed brick should use a taped or bonded adhesive laminate (cf. blk_printed_foam_tpu_pad_with_taped_friction) instead. Source states 3D-printed plastic parts without naming the process, so those go to other_print_evidence, not fdm_evidence. bio_scale_mm uses the 18 mm reported chamber as a proxy for the footpad-level unit; the gecko's own footpad size is not given in these texts.
