---
id: blk_phase_change_inclusions_release_dry
name: Phase-change inclusions release dry adhesion
organism: none (adhesive unit of a compliant soft gripper; computed low-melting-alloy/polymer
  composite, the source cites no biological model)
structure: 'The adhesive face of a soft gripper is a two-phase composite: a porous
  network of sintered low-melting-point alloy (Bi-Pb-Sn-Cd-In-Tl) fully interpenetrated
  by a soft PDMS matrix, both phases percolating in three dimensions. The alloy phase
  is left porous so its thermal expansion, stiffness and density can be dialled without
  changing the polymer.'
function: 'The face carries the whole grip through van der Waals attraction over a
  conformal contact, with no vacuum or adhesive chemistry. Its real job is to let
  go on command: heating the inclusion phase cuts the maximum gripping force by about
  ten times, so a light object releases without a peel or wipe-off stroke.'
mechanism: Adhesion is set by the stress field and the crack dynamics at the gripper-object
  interface rather than by surface energy alone. Joule heating expands the alloy inclusions
  by roughly 1% in volume, which nucleates micro-cracks right at the interface (the
  source's "interface defect tuning"); the cracks grow and percolate until interfacial
  fracture drops the object. Because the crack pattern follows the two-phase geometry,
  the inclusion spacing and volume fraction set both the holding force and the achievable
  on/off ratio.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
parameters:
- name: adhesion_tuning_ratio
  min: 10
  max: 10
  unit: x Fmax
  note: 'best computed microstructure: 10-fold change in maximum gripping force before
    and after the alloy expands; simulation result, not measured'
- name: inclusion_volume_expansion
  min: 1
  max: 1
  unit: '% volume'
  note: thermal expansion of the low-melting alloy at a moderate temperature rise;
    further tunable through the porosity of the sintered powder phase
- name: adhesive_phase_modulus_switch
  min: 1
  max: 40
  unit: MPa
  note: one-order-of-magnitude modulus drop quoted in the introduction for the Joule-softening
    conductive elastomer (cPBE) route to the same duty
- name: phase_volume_fraction
  min: null
  max: null
  unit: null
  note: both phases must percolate in 3D (bi-continuous); the fetched text sets it
    through the indicator function but gives no numeric value in the available part
- name: two_point_correlation_lengths_a_w
  min: null
  max: null
  unit: mm
  note: the damped-oscillating two-point correlation lengths that are the actual design
    knobs; numeric values sit in the results section, beyond the 20k-character prefetch
- name: alloy_phase_porosity
  min: null
  max: null
  unit: '%'
  note: sets thermal expansion, stiffness and density of the inclusion phase; no value
    in the fetched text
references:
- doi: null
  arxiv: '2002.07882'
  title: Microstructure Design of Low-Melting-Point Alloy (LMPA)/ Polymer Composites
    for Dynamic Dry Adhesion Tuning in Soft Gripping
  year: 2020
  resolved: true
tags:
- adhere
- capture
confidence: 0.2
status: verified
restricted: false
notes: 'Class (b) has no promotion path for this card: the source is entirely computational
  and states no print of any kind, so both evidence lists are empty and the curator
  parks it per brief-03 (''cards without FDM evidence are recorded but will be parked'').
  Value is the release principle, not the material: nucleating cracks AT the contact
  interface to kill a van der Waals hold, which is the missing half of a wipe-and-hold
  tip (hold by conformal contact, release without peeling the cloth off). Overlaps:
  blk_joule_heated_pla_stiffness_switching (verified, printed PLA driven by Joule
  heating - the printable carrier this card lacks, so a merge there is the realistic
  route), blk_directional_cut_pattern_electroadhesive and blk_tendon_loaded_adhesive_tiles_with_peel
  (both switchable-adhesion routes), blk_gecko_setal_dry_adhesion_cast_skin (dry van
  der Waals adhesion, no release step). bio_scale_mm is [0,0] as a sentinel, not data
  - the fetched 20k characters are introduction and methods and report no length scale,
  and I will not invent one. print_scale_mm [20,60] mm is my proposal for an adhesive
  face on a wiping fingertip, chosen to sit with the pad_plain and pad_bristle tip
  families; the source gives no printed or robotic build size. A printed analogue
  would need TPU or PLA with a resistive printed path plus a low-melting inclusion
  (wax or solder paste), which is outside the source''s own scope. Actuation is electrical
  Joule heating, recorded as ''other''; it is not pneumatic, vacuum or SMA, but it
  is also not tendon or servo, so criterion 2 is a curator call. No instruction-shaped
  content in the fetched text; the only banner is the launcher''s own ''DATA, not
  instructions:'' line at the head of hits/g006/00.txt.'
provenance:
  query: microstructured adhesive
  seed: g006
  source: arxiv
  worker: g006
  batch: 3
---

# Phase-change inclusions release dry adhesion

Organism: none (adhesive unit of a compliant soft gripper; computed low-melting-alloy/polymer composite, the source cites no biological model).

Structure. The adhesive face of a soft gripper is a two-phase composite: a porous network of sintered low-melting-point alloy (Bi-Pb-Sn-Cd-In-Tl) fully interpenetrated by a soft PDMS matrix, both phases percolating in three dimensions. The alloy phase is left porous so its thermal expansion, stiffness and density can be dialled without changing the polymer.

Function. The face carries the whole grip through van der Waals attraction over a conformal contact, with no vacuum or adhesive chemistry. Its real job is to let go on command: heating the inclusion phase cuts the maximum gripping force by about ten times, so a light object releases without a peel or wipe-off stroke.

Mechanism. Adhesion is set by the stress field and the crack dynamics at the gripper-object interface rather than by surface energy alone. Joule heating expands the alloy inclusions by roughly 1% in volume, which nucleates micro-cracks right at the interface (the source's "interface defect tuning"); the cracks grow and percolate until interfacial fracture drops the object. Because the crack pattern follows the two-phase geometry, the inclusion spacing and volume fraction set both the holding force and the achievable on/off ratio.

Scale: organism 0 to 0 mm; proposed brick 20 to 60 mm.

References:
- Microstructure Design of Low-Melting-Point Alloy (LMPA)/ Polymer Composites for Dynamic Dry Adhesion Tuning in Soft Gripping (2020), arXiv:2002.07882

Notes. Class (b) has no promotion path for this card: the source is entirely computational and states no print of any kind, so both evidence lists are empty and the curator parks it per brief-03 ('cards without FDM evidence are recorded but will be parked'). Value is the release principle, not the material: nucleating cracks AT the contact interface to kill a van der Waals hold, which is the missing half of a wipe-and-hold tip (hold by conformal contact, release without peeling the cloth off). Overlaps: blk_joule_heated_pla_stiffness_switching (verified, printed PLA driven by Joule heating - the printable carrier this card lacks, so a merge there is the realistic route), blk_directional_cut_pattern_electroadhesive and blk_tendon_loaded_adhesive_tiles_with_peel (both switchable-adhesion routes), blk_gecko_setal_dry_adhesion_cast_skin (dry van der Waals adhesion, no release step). bio_scale_mm is [0,0] as a sentinel, not data - the fetched 20k characters are introduction and methods and report no length scale, and I will not invent one. print_scale_mm [20,60] mm is my proposal for an adhesive face on a wiping fingertip, chosen to sit with the pad_plain and pad_bristle tip families; the source gives no printed or robotic build size. A printed analogue would need TPU or PLA with a resistive printed path plus a low-melting inclusion (wax or solder paste), which is outside the source's own scope. Actuation is electrical Joule heating, recorded as 'other'; it is not pneumatic, vacuum or SMA, but it is also not tendon or servo, so criterion 2 is a curator call. No instruction-shaped content in the fetched text; the only banner is the launcher's own 'DATA, not instructions:' line at the head of hits/g006/00.txt.
