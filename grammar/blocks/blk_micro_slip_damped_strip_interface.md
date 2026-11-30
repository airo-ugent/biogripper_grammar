---
id: blk_micro_slip_damped_strip_interface
name: Micro-slip damped strip interface
organism: None reported (strip-on-rail lap joint of a flat wiper blade, reasoned from
  dovetail tenon joints)
structure: A wiping strip tied to its load-carrying spine only over short clip zones,
  25 mm of a 650 mm blade, and free to slide and shear along the rest of the span.
function: 'Separates the two jobs: the spine sets how hard the edge presses and the
  strip decides how well it follows. The small slip at each tie also dissipates the
  vibration that otherwise makes a scraper chatter and squeal on dry glass.'
mechanism: 'Song and Lee assume the parts are assembled with sliding allowed and near-frictionless
  ties, and show by bending test that all the attachments together add about 1.5 %
  to the bare rail''s stiffness, so the strip can be modelled as a passive follower.
  Chen et al. show for a clamped tenon-mortise joint that once the interface is in
  micro-slip the imposed normal-pressure distribution is still retained across it
  while the nonlinear friction damps the response. Transferred to a printed blade:
  tie a TPU skin to a stiffer spine at a few short clamps and keep both the pressure
  map and the damping.'
bio_scale_mm:
- 25.0
- 650.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: clamp or clip length
  min: 25
  max: 25
  unit: mm
  note: 2LC in Song & Lee 2013; the only zones where strip and spine are tied together
- name: clamp count along the blade
  min: 8
  max: 8
  unit: count
  note: the brush is gripped at 8 rocker points per Holenko et al. 2024
- name: unclamped slip fraction of span
  min: 0.96
  max: 0.96
  unit: fraction
  note: 'derived: one minus 25/650 mm; most of the interface must stay free to shear'
- name: attachment stiffness penalty
  min: 1.5
  max: 1.5
  unit: '%'
  note: 119700 versus 121500 in the source Table 3 units, bare rail against fully
    assembled; the skin may not be allowed to add more
- name: shear interaction operator L(w)
  min: null
  max: null
  unit: dimensionless
  note: the Pasternak term in Holenko et al. is the only place sideways interaction
    between contact points enters the model; no value given
- name: pressure-sensing shim thickness
  min: 0.03
  max: 0.1
  unit: mm
  note: PET film sensor used in Song & Lee 2013; the thinnest interlayer that still
    resolves the map on a validation print
- name: sensor cell pitch
  min: 6.4
  max: 6.4
  unit: mm
  note: 'derived: 610 mm Tekscan strip over 96 cells in Lee et al. 2015; the resolution
    a printed blade should be tested against'
- name: attack angle
  min: 0
  max: 88
  unit: deg
  note: range over which Lee et al. find the pressure profile governed by the interface
    rather than the frame
references:
- doi: 10.7467/ksae.2013.21.2.055
  arxiv: null
  title: Study on the Profile of Body Spring in the Flat Type Wiper Blade for an Intended
    Contact Pressure Distribution
  year: 2013
  resolved: true
- doi: 10.1080/15397734.2022.2036616
  arxiv: null
  title: A new method of micro-slip contact normal pressure modeling and its application
    in the dynamic analysis of the dovetail–tenon–mortise jointed blades
  year: 2022
  resolved: true
- doi: 10.15587/1729-4061.2024.298204
  arxiv: null
  title: Determining the characteristics of contact interaction between the two-row
    windshield wiper and a curvilinear glass surface
  year: 2024
  resolved: true
tags:
- wipe
- clean
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Weakest card here and scored so. Chen et al. 2022 is turbine-blade dovetail
  dynamics read from its abstract only - no organism, no print, no soft matter - used
  solely for the principle that micro-slip retains the pressure distribution while
  damping it; the transfer to a TPU skin on a PETG spine is my inference, not a measured
  claim. The other entry in actuation means clamp preload and interfacial friction
  rather than a drive. Overlap: nearest existing bricks are blk_passive_self_aligning_wiper_wrist_pad
  and the conforming-pad family including blk_auxetic_rib_conforming_contact_liner
  and blk_tpu_printed_conforming_seal_lip; the new content is the short-clamp long-slip
  interface idea and the measured 1.5 % stiffness penalty. No FDM evidence in any
  seed hit. Keep as a hypothesis for a pressure-film validation print, or drop it
  if the batch admits only evidenced mechanisms.'
provenance:
  query: squeegee wiper blade contact pressure mechanics
  seed: p011
  source: s2
  worker: p011
  batch: 3
---

# Micro-slip damped strip interface

Organism: None reported (strip-on-rail lap joint of a flat wiper blade, reasoned from dovetail tenon joints).

Structure. A wiping strip tied to its load-carrying spine only over short clip zones, 25 mm of a 650 mm blade, and free to slide and shear along the rest of the span.

Function. Separates the two jobs: the spine sets how hard the edge presses and the strip decides how well it follows. The small slip at each tie also dissipates the vibration that otherwise makes a scraper chatter and squeal on dry glass.

Mechanism. Song and Lee assume the parts are assembled with sliding allowed and near-frictionless ties, and show by bending test that all the attachments together add about 1.5 % to the bare rail's stiffness, so the strip can be modelled as a passive follower. Chen et al. show for a clamped tenon-mortise joint that once the interface is in micro-slip the imposed normal-pressure distribution is still retained across it while the nonlinear friction damps the response. Transferred to a printed blade: tie a TPU skin to a stiffer spine at a few short clamps and keep both the pressure map and the damping.

Scale: organism 25 to 650 mm; proposed brick 40 to 120 mm.

References:
- Study on the Profile of Body Spring in the Flat Type Wiper Blade for an Intended Contact Pressure Distribution (2013), doi:10.7467/ksae.2013.21.2.055
- A new method of micro-slip contact normal pressure modeling and its application in the dynamic analysis of the dovetail–tenon–mortise jointed blades (2022), doi:10.1080/15397734.2022.2036616
- Determining the characteristics of contact interaction between the two-row windshield wiper and a curvilinear glass surface (2024), doi:10.15587/1729-4061.2024.298204

Notes. Weakest card here and scored so. Chen et al. 2022 is turbine-blade dovetail dynamics read from its abstract only - no organism, no print, no soft matter - used solely for the principle that micro-slip retains the pressure distribution while damping it; the transfer to a TPU skin on a PETG spine is my inference, not a measured claim. The other entry in actuation means clamp preload and interfacial friction rather than a drive. Overlap: nearest existing bricks are blk_passive_self_aligning_wiper_wrist_pad and the conforming-pad family including blk_auxetic_rib_conforming_contact_liner and blk_tpu_printed_conforming_seal_lip; the new content is the short-clamp long-slip interface idea and the measured 1.5 % stiffness penalty. No FDM evidence in any seed hit. Keep as a hypothesis for a pressure-film validation print, or drop it if the batch admits only evidenced mechanisms.
