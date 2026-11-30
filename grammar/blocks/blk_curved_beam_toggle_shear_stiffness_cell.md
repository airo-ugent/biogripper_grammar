---
id: blk_curved_beam_toggle_shear_stiffness_cell
name: Curved-beam toggle shear stiffness cell
organism: 'none (engineered multistable metamaterial unit: curved beam on two support
  beams)'
structure: A curved bistable beam carried by two support beams, tiled into a monolithic
  metamaterial; localized hinges in the supports are an optional design variant.
function: 'Engineered: the cell''s shear stiffness switches between two discrete values
  when it snaps between its stable states, used in the source as a monolithic soft
  clutch with stepwise stiffness.'
mechanism: The support beams transmit rotation to the curved beam, and how much they
  transmit decides whether the curved beam carries load by bending or by axial stretch.
  The two stable states change that balance, so the shear stiffness toggles. Support
  slenderness or added hinges tune the stiffness ratio between states.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 3D-printed prototypes of several geometries and a monolithic soft clutch, process
  and material not stated in the abstract, Toggling stiffness via multistability 2025
  (arXiv 2510.09511)
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: support_beam_slenderness
  min: null
  max: null
  unit: ratio
  note: main knob of the shear stiffness ratio per the abstract; no values cached
- name: support_hinge
  min: 0
  max: 1
  unit: bool
  note: localized hinge in the support beams on or off
- name: curved_beam_rise_mm
  min: 2
  max: 8
  unit: mm
  note: my proposal for a 20 to 60 mm cell
- name: curved_beam_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: my proposal for TPU 95A or PETG
- name: cells_in_series
  min: 1
  max: 4
  unit: count
  note: stepwise stiffness of the clutch; my proposal
references:
- doi: null
  arxiv: '2510.09511'
  title: Toggling stiffness via multistability
  year: 2025
  resolved: true
tags:
- stiffen
- lock
confidence: 0.5
status: verified
restricted: false
notes: Opus escalation card for seed s003, abstract only (no full text cached). A
  finger segment whose shear stiffness toggles when a tendon pulls it through a snap
  is the use; compare jamming_string and ratchet for stepwise stiffness. Print process
  unknown, so no FDM evidence. Hits 0 and 1 of this seed (arXiv 2503.23389, the TPU
  95A bistable sensor lattice on a Prusa MK4, and arXiv 2207.05826) are already carded
  in batch 3 (seed j007) and were not carded again. No embedded instructions found.
provenance:
  query: multistable metamaterial printed
  seed: s003
  source: arxiv
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Curved-beam toggle shear stiffness cell

Organism: none (engineered multistable metamaterial unit: curved beam on two support beams).

Structure. A curved bistable beam carried by two support beams, tiled into a monolithic metamaterial; localized hinges in the supports are an optional design variant.

Function. Engineered: the cell's shear stiffness switches between two discrete values when it snaps between its stable states, used in the source as a monolithic soft clutch with stepwise stiffness.

Mechanism. The support beams transmit rotation to the curved beam, and how much they transmit decides whether the curved beam carries load by bending or by axial stretch. The two stable states change that balance, so the shear stiffness toggles. Support slenderness or added hinges tune the stiffness ratio between states.

Scale: organism 20 to 60 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- 3D-printed prototypes of several geometries and a monolithic soft clutch, process and material not stated in the abstract, Toggling stiffness via multistability 2025 (arXiv 2510.09511)

References:
- Toggling stiffness via multistability (2025), arXiv:2510.09511

Notes. Opus escalation card for seed s003, abstract only (no full text cached). A finger segment whose shear stiffness toggles when a tendon pulls it through a snap is the use; compare jamming_string and ratchet for stepwise stiffness. Print process unknown, so no FDM evidence. Hits 0 and 1 of this seed (arXiv 2503.23389, the TPU 95A bistable sensor lattice on a Prusa MK4, and arXiv 2207.05826) are already carded in batch 3 (seed j007) and were not carded again. No embedded instructions found.
