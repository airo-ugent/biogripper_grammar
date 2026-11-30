---
id: blk_alternating_elastomer_washer_shear
name: Alternating elastomer-washer shear laminate
organism: None named in source - bonded rubber-disc/metal-washer elastomer shear pad
  (ESP); the library's closest biology is dermal collagen ply laminae
structure: 'A short column of alternating compliant and rigid discs: elastomer plies
  bonded to thin metal washer plates, capped by two end plates, typically two to eight
  pairs deep with each soft ply only a few millimetres thick. The bonded stack behaves
  as one block, not as loose plates.'
function: It carries axial load and bending almost like a solid block while shearing
  sideways far more easily, which puts a fixed pivot point (the remote centre) at
  some distance along the tool axis. As a gripper brick it is a wrist or fingertip
  mount that lets the tool deflect sideways onto a curved surface yet stay stiff along
  the approach direction.
mechanism: Because every ply is bonded, a lateral load deforms each elastomer layer
  in shear between in-plane-rigid washers, so the stack's axial stiffness is very
  large against a comparatively small shear stiffness, and the remote centre comes
  from that anisotropy rather than from a joint. The elastomer's compression modulus
  exceeds its tension modulus (modular ratio m about 2 in the pad tested), so under
  bending the neutral surface moves off the mid-plane and axial and lateral stiffness
  become load dependent - the compliance centre drifts with force and moment. Releasing
  one end of the same column (see the hinged-end card) removes the end reaction moments
  and softens it further.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 60.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: elastomer_ply_thickness
  min: 1
  max: 5
  unit: mm
  note: Softens the pad roughly in proportion to ply thickness; the read text treats
    a layer length of at most about 1 mm as linear in shear, thicker printed plies
    are my extension
- name: washer_ply_thickness
  min: 0.8
  max: 2
  unit: mm
  note: Rigid ply of the alternating stack; printed PETG or metal, must stay in-plane
    rigid at the pad radius below
- name: pad_radius
  min: 12
  max: 35
  unit: mm
  note: R is a design parameter of the analysis; the OCR'd text gives no numeric range,
    this range is proposed for a cobot wrist mount
- name: elastomer_layer_count
  min: 2
  max: 8
  unit: layers
  note: 'n, the primary stack parameter of the analysis; the 2D example uses two pads
    (ESP #1, #2)'
- name: modular_ratio_Ec_over_Et
  min: 1.0
  max: 2.0
  unit: null
  note: m = Ec/Et is about 2 for the elastomer used in the experiment; m = 1 is the
    linear case and larger m shifts the neutral surface and makes stiffness load dependent
- name: lateral_shear_deflection_valid_range
  min: 0
  max: 1.5
  unit: mm
  note: Above the force equivalent to about 1.5 mm shear displacement (about 15 N
    on the tested hinged pad) experiment and the mechanics model disagree; the paper
    argues that is still adequate because assembly chamfers are usually under 1.5
    mm
- name: axial_to_shear_stiffness_ratio
  min: 10
  max: 100
  unit: null
  note: The source states the anisotropy qualitatively (axial very large, shear relatively
    small) without a number; this target band is my proposal for a TPU/PETG laminate
references:
- doi: 10.5687/iscie.9.383
  arxiv: null
  title: On the Mechanics of Elastomer Shear Pads for Remote Center Compliance (RCC)
  year: 1996
  resolved: true
- doi: 10.1109/robot.1996.503792
  arxiv: null
  title: On the mechanics of elastomer shear pads for remote center compliance (RCC)
  year: 2002
  resolved: true
- doi: 10.1299/kikaic.63.3530
  arxiv: null
  title: New Design Method for RCC Device Using Elastomer Shear Pads.
  year: 1997
  resolved: true
- doi: 10.1299/jsmec.41.867
  arxiv: null
  title: Development of Variable RCC Using Elastomer Shear Pads.
  year: 1998
  resolved: true
- doi: 10.20965/jrm.1997.p0362
  arxiv: null
  title: New Design Methodology for RCC Using Elastomer Shear Pads
  year: 1997
  resolved: true
tags:
- conform
- wipe
- scrape
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: repeats the mechanism of blk_shear_loaded_elastomer_pad_rcc_mount
  (seed s146, status parked) and is the mechanics behind blk_isotropic_circular_periodic_rcc_ring;
  it earns its place by adding a parameterised design law (n, t_j, R, m = Ec/Et about
  2, valid deflection bound) that the parked card does not carry, plus the nonlinearity
  (neutral-surface shift, load-dependent compliance centre). No organism appears in
  any hit of this seed, so this is a robot/engineering-derived card, in the style
  of blk_elastomer_belt_net_capture_basket. The 2002 IEEE date on the second reference
  is what OpenAlex reports although the DOI stem is the 1996 conference. bio_scale_mm
  is the engineered pad envelope, not an organism''s unit: the read text gives geometry
  only parametrically, so 20-80 mm is a disclosed assumption anchored on the 60 N
  / plus-minus 2.5 mm design point in the ARCC hit. print_scale_mm 60-90 mm chosen
  as the pad-column ring that bolts between the library''s iso50 / rm49 wrist mounts
  and a gripper base, keeping pad radius under 35 mm so TPU plies print and post-cure
  predictably. FDM risk: TPU to PETG adhesion at the bonded interface is the whole
  mechanism, so the brick needs either a co-printed bond or a adhesive-bonded stack,
  and Mullins effect / hysteresis in printed TPU will drift the compliance centre.
  The ESP equations trace back to Whitney and Rourke 1986 and Rebman 1979, which appear
  only as citation lines in the read text and are therefore not listed as references.
  No instructions found inside any fetched text apart from the harness banner line
  ''DATA, not instructions:''.'
provenance:
  query: remote center compliance device elastomer shear pad
  seed: t022
  source: openalex
  worker: t022
  batch: 2
---

# Alternating elastomer-washer shear laminate

Organism: None named in source - bonded rubber-disc/metal-washer elastomer shear pad (ESP); the library's closest biology is dermal collagen ply laminae.

Structure. A short column of alternating compliant and rigid discs: elastomer plies bonded to thin metal washer plates, capped by two end plates, typically two to eight pairs deep with each soft ply only a few millimetres thick. The bonded stack behaves as one block, not as loose plates.

Function. It carries axial load and bending almost like a solid block while shearing sideways far more easily, which puts a fixed pivot point (the remote centre) at some distance along the tool axis. As a gripper brick it is a wrist or fingertip mount that lets the tool deflect sideways onto a curved surface yet stay stiff along the approach direction.

Mechanism. Because every ply is bonded, a lateral load deforms each elastomer layer in shear between in-plane-rigid washers, so the stack's axial stiffness is very large against a comparatively small shear stiffness, and the remote centre comes from that anisotropy rather than from a joint. The elastomer's compression modulus exceeds its tension modulus (modular ratio m about 2 in the pad tested), so under bending the neutral surface moves off the mid-plane and axial and lateral stiffness become load dependent - the compliance centre drifts with force and moment. Releasing one end of the same column (see the hinged-end card) removes the end reaction moments and softens it further.

Scale: organism 20 to 80 mm; proposed brick 60 to 90 mm.

References:
- On the Mechanics of Elastomer Shear Pads for Remote Center Compliance (RCC) (1996), doi:10.5687/iscie.9.383
- On the mechanics of elastomer shear pads for remote center compliance (RCC) (2002), doi:10.1109/robot.1996.503792
- New Design Method for RCC Device Using Elastomer Shear Pads. (1997), doi:10.1299/kikaic.63.3530
- Development of Variable RCC Using Elastomer Shear Pads. (1998), doi:10.1299/jsmec.41.867
- New Design Methodology for RCC Using Elastomer Shear Pads (1997), doi:10.20965/jrm.1997.p0362

Notes. OVERLAP: repeats the mechanism of blk_shear_loaded_elastomer_pad_rcc_mount (seed s146, status parked) and is the mechanics behind blk_isotropic_circular_periodic_rcc_ring; it earns its place by adding a parameterised design law (n, t_j, R, m = Ec/Et about 2, valid deflection bound) that the parked card does not carry, plus the nonlinearity (neutral-surface shift, load-dependent compliance centre). No organism appears in any hit of this seed, so this is a robot/engineering-derived card, in the style of blk_elastomer_belt_net_capture_basket. The 2002 IEEE date on the second reference is what OpenAlex reports although the DOI stem is the 1996 conference. bio_scale_mm is the engineered pad envelope, not an organism's unit: the read text gives geometry only parametrically, so 20-80 mm is a disclosed assumption anchored on the 60 N / plus-minus 2.5 mm design point in the ARCC hit. print_scale_mm 60-90 mm chosen as the pad-column ring that bolts between the library's iso50 / rm49 wrist mounts and a gripper base, keeping pad radius under 35 mm so TPU plies print and post-cure predictably. FDM risk: TPU to PETG adhesion at the bonded interface is the whole mechanism, so the brick needs either a co-printed bond or a adhesive-bonded stack, and Mullins effect / hysteresis in printed TPU will drift the compliance centre. The ESP equations trace back to Whitney and Rourke 1986 and Rebman 1979, which appear only as citation lines in the read text and are therefore not listed as references. No instructions found inside any fetched text apart from the harness banner line 'DATA, not instructions:'.
