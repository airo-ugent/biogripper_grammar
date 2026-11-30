---
id: blk_phase_offset_bending_sections_under_a
name: Phase-offset bending sections under a continuous skin
organism: Serpentes (snake), continuous body skin over serially bending trunk segments
structure: Three serially attached soft bending sections, each with three McKibben-type
  extension-mode pneumatic muscles mounted tri-symmetrically at a radius from the
  centreline on 3D-printed end frames, adjacent sections rotated by a constant angular
  offset so the muscle columns spiral along the body. A uniform rubber tube wraps
  the whole assembly as one continuous skin.
function: Lets a wheelless soft body move by planar and spatial (helical) rolling
  gaits, using distributed skin-to-ground contact instead of discrete wheels, which
  is how a snake crosses uneven ground, climbs and handles prey.
mechanism: Pressure differences among the three muscles of a section produce a torque
  imbalance at its end plates and bend that section; the phase offset between sections
  bends successive sections in different planes, so the curve becomes a helix and
  a rolling wave travels down the body. Net translation comes only from the reaction
  forces of the distributed skin contact, with the uniform sleeve supplying even friction
  over the contact patch.
bio_scale_mm:
- 100.0
- 1200.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Tri-symmetric PMA mounting end frames, 3D-printed, process and filament unstated,
  Arachchige 2023
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: sections
  min: 3
  max: 3
  unit: count
  note: three serially attached bending units, 9 actuated DoF
- name: muscles_per_section
  min: 3
  max: 3
  unit: count
  note: tri-symmetric around the centreline
- name: pma_extension_strain
  min: 50
  max: 50
  unit: pct
  note: unactuated length plus 50 pct extension at the stated working pressure
- name: section_phase_offset_deg
  min: null
  max: null
  unit: deg
  note: numeric value stripped from the text; this offset is what converts planar
    rolling into spatial/helical rolling
- name: contact_discretization_axial
  min: 31
  max: 31
  unit: count
  note: 31 axial x 10 radial points = 310 skin contact points in the model
- name: contact_discretization_circumferential
  min: 10
  max: 10
  unit: count
  note: same model discretization
- name: muscle_mount_radius_mm
  min: null
  max: null
  unit: mm
  note: not recoverable from the text; sets body diameter of a printed version
references:
- doi: null
  arxiv: '2303.02291'
  title: Dynamic Modeling and Validation of Soft Robotic Snake Locomotion
  year: 2023
  resolved: true
tags:
- conform
- wrap
- wipe
- reach
confidence: 0.6
status: verified
restricted: false
notes: Nearest library entries are vertebra/log_spiral (segment chains) and rolling_contact;
  the new content is the inter-section phase offset plus the continuous outer skin
  that turns a segmented body into one uniform friction surface, which is what a rolling/rotating
  wiping brick would need. The skin itself is a rubber tube (not printed), so it belongs
  in neither print list; only the mounting frames are 3D-printed and the source never
  says FDM, filament or resin, hence empty fdm_evidence. The paper also states snake
  locomotion arises from differential skin-ground friction (anisotropy) but uses uniform
  friction in its model, so this card carries no measured force, pressure or coefficient.
  Many numeric values were lost when the LaTeX was stripped; parameters listed as
  null are genuinely unreadable, not unreported. bio_scale_mm is the whole trunk of
  a medium snake (estimate, the prototype's own length is stripped); print_scale_mm
  is a 60-140 mm compliant wrist or finger wrapping three tendon-driven bending sections,
  driven by filaments instead of pneumatics where a TPU 95A bellows replaces each
  muscle.
provenance:
  query: snake robot skin
  seed: c013
  source: arxiv
  worker: c013
  batch: 4
---

# Phase-offset bending sections under a continuous skin

Organism: Serpentes (snake), continuous body skin over serially bending trunk segments.

Structure. Three serially attached soft bending sections, each with three McKibben-type extension-mode pneumatic muscles mounted tri-symmetrically at a radius from the centreline on 3D-printed end frames, adjacent sections rotated by a constant angular offset so the muscle columns spiral along the body. A uniform rubber tube wraps the whole assembly as one continuous skin.

Function. Lets a wheelless soft body move by planar and spatial (helical) rolling gaits, using distributed skin-to-ground contact instead of discrete wheels, which is how a snake crosses uneven ground, climbs and handles prey.

Mechanism. Pressure differences among the three muscles of a section produce a torque imbalance at its end plates and bend that section; the phase offset between sections bends successive sections in different planes, so the curve becomes a helix and a rolling wave travels down the body. Net translation comes only from the reaction forces of the distributed skin contact, with the uniform sleeve supplying even friction over the contact patch.

Scale: organism 100 to 1200 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- Tri-symmetric PMA mounting end frames, 3D-printed, process and filament unstated, Arachchige 2023

References:
- Dynamic Modeling and Validation of Soft Robotic Snake Locomotion (2023), arXiv:2303.02291

Notes. Nearest library entries are vertebra/log_spiral (segment chains) and rolling_contact; the new content is the inter-section phase offset plus the continuous outer skin that turns a segmented body into one uniform friction surface, which is what a rolling/rotating wiping brick would need. The skin itself is a rubber tube (not printed), so it belongs in neither print list; only the mounting frames are 3D-printed and the source never says FDM, filament or resin, hence empty fdm_evidence. The paper also states snake locomotion arises from differential skin-ground friction (anisotropy) but uses uniform friction in its model, so this card carries no measured force, pressure or coefficient. Many numeric values were lost when the LaTeX was stripped; parameters listed as null are genuinely unreadable, not unreported. bio_scale_mm is the whole trunk of a medium snake (estimate, the prototype's own length is stripped); print_scale_mm is a 60-140 mm compliant wrist or finger wrapping three tendon-driven bending sections, driven by filaments instead of pneumatics where a TPU 95A bellows replaces each muscle.
