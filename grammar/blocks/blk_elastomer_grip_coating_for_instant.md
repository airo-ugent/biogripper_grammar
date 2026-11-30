---
id: blk_elastomer_grip_coating_for_instant
name: Elastomer grip coating for instant contact
organism: Homo sapiens (fingertip stratum corneum against glass, and the pen-barrel
  elastomer it is compared with)
structure: 'A thin hard-ish layer (dry keratin of the pad ridges) carried on a compliant
  sub-layer, tested against a hard impermeable counterface, and the engineered inverse
  of it: an elastomer sleeve moulded over a rigid body, as on a pen grip.'
function: It lets the real contact area with a smooth hard object reach its steady
  value almost immediately at low force, so the grip is stable from the instant of
  contact instead of creeping in over many seconds.
mechanism: Against glass the microscopic keratin-glass junctions coalesce in two stages
  driven by sweat moistening and softening the stratum corneum, and the gross contact
  saturates only after roughly 20 s of loading, independent of normal force. If the
  counterface is soft relative to dry keratin the interface conforms instead and the
  steady-state contact area forms nearly instantly, which is why elastomers are used
  to coat grip surfaces.
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: soft skin thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; thick enough to conform, thin enough that the rigid backing still
    controls the shape
- name: counterface modulus ratio to dry keratin
  min: 0.1
  max: 1.0
  unit: ratio
  note: 'the source''s criterion is qualitative: steady contact is instant when the
    counterface is soft relative to dry keratin'
- name: contact-settle time before loading the grip
  min: 0
  max: 20
  unit: s
  note: 'source: saturation typically within 20 s on glass; a soft face removes the
    wait'
- name: normal force
  min: 1
  max: 10
  unit: N
  note: saturation time is load-independent on hard faces, so lowering force does
    not speed the contact up
- name: coefficient of friction achieved
  min: 0.3
  max: 1.1
  unit: '-'
  note: measured in-vivo range for finger skin on steel at 1-2 N; large subject-to-subject
    spread
references:
- doi: 10.1073/pnas.1706233114
  arxiv: null
  title: Why pens have rubbery grips
  year: 2017
  resolved: true
- doi: 10.32907/ro-125-1698837191
  arxiv: null
  title: Moisture regulation in finger pad ridges can ensure optimal grip
  year: 2021
  resolved: true
tags:
- adhere
- grasp
- conform
- wipe
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: blk_primate_fingertip_rubber_contact_pad (Homo sapiens digital pulp),
  blk_human_fingertip_dual_stiffness_pad, blk_printed_backplate_under_soft_fingertip,
  blk_tpu_fingertip_cap_over_rigid_link, blk_elastomeric_phalanx_friction_pad, pad_plain
  family. New contribution is a duty-cycle rule rather than a geometry: on a hard
  smooth target the grip needs ~20 s of dwell before the contact carries load, because
  the contact grows by slow junction coalescence that no amount of extra normal force
  speeds up; a soft TPU face removes the dwell. Second rule from the outreach source:
  permeable targets such as paper wick the sweat away and LOSE friction over time,
  so a wipe stroke on paper or cloth should be started immediately and not held. Both
  are directly testable with a printed dual-durometer fingertip. No print evidence
  in either source (the elastomer pen grips are commercial mouldings, not prints),
  so the class FDM requirement is unmet here too.'
provenance:
  query: fingerprint ridges friction wet grip
  seed: g023
  source: openalex
  worker: g023
  batch: 3
---

# Elastomer grip coating for instant contact

Organism: Homo sapiens (fingertip stratum corneum against glass, and the pen-barrel elastomer it is compared with).

Structure. A thin hard-ish layer (dry keratin of the pad ridges) carried on a compliant sub-layer, tested against a hard impermeable counterface, and the engineered inverse of it: an elastomer sleeve moulded over a rigid body, as on a pen grip.

Function. It lets the real contact area with a smooth hard object reach its steady value almost immediately at low force, so the grip is stable from the instant of contact instead of creeping in over many seconds.

Mechanism. Against glass the microscopic keratin-glass junctions coalesce in two stages driven by sweat moistening and softening the stratum corneum, and the gross contact saturates only after roughly 20 s of loading, independent of normal force. If the counterface is soft relative to dry keratin the interface conforms instead and the steady-state contact area forms nearly instantly, which is why elastomers are used to coat grip surfaces.

Scale: organism 8 to 20 mm; proposed brick 20 to 60 mm.

References:
- Why pens have rubbery grips (2017), doi:10.1073/pnas.1706233114
- Moisture regulation in finger pad ridges can ensure optimal grip (2021), doi:10.32907/ro-125-1698837191

Notes. OVERLAP: blk_primate_fingertip_rubber_contact_pad (Homo sapiens digital pulp), blk_human_fingertip_dual_stiffness_pad, blk_printed_backplate_under_soft_fingertip, blk_tpu_fingertip_cap_over_rigid_link, blk_elastomeric_phalanx_friction_pad, pad_plain family. New contribution is a duty-cycle rule rather than a geometry: on a hard smooth target the grip needs ~20 s of dwell before the contact carries load, because the contact grows by slow junction coalescence that no amount of extra normal force speeds up; a soft TPU face removes the dwell. Second rule from the outreach source: permeable targets such as paper wick the sweat away and LOSE friction over time, so a wipe stroke on paper or cloth should be started immediately and not held. Both are directly testable with a printed dual-durometer fingertip. No print evidence in either source (the elastomer pen grips are commercial mouldings, not prints), so the class FDM requirement is unmet here too.
