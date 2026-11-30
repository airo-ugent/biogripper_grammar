---
id: blk_grain_jammed_abalone_conforming_sucker
name: Grain-jammed abalone conforming sucker
organism: Abalone (Haliotidae, marine snail) foot; replicated as an artificial sucker
structure: A 19-20 mm elastomeric dome about 1 mm thick, bonded to a 0.5 mm viscoelastic
  contact membrane, with a hollow stem of 3.2 mm inner diameter and a leak valve closing
  an inner chamber loosely filled with about 0.8 g of 200-mesh (0.074 mm) quartz grains.
  The membrane face may carry 25 um columns, either 60 um cylinders at 80 um pitch
  or 30 um hexagonal prisms at 72 um pitch. The biological model is an abalone foot
  that spreads to drain bubbles and water, forms a pressure difference, and independently
  adjusts its own stiffness while pulling.
function: One element that sticks to flat, cracked, curved and porous targets in air
  and underwater, and can lift objects both smaller and larger than itself - which
  defeats both conventional suction cups and friction-only grippers - then releases
  by putting air back into the chamber.
mechanism: Preload flows the grains and deforms the body so the thin membrane conforms
  and seals. Withdrawing air through the stem jams the grains, so the backing goes
  hard and stops feeding the pull back into the contact. On a smooth surface the same
  pressure difference also draws the membrane centre in and a negative-pressure cavity
  carries part of the load; on cracked, rough or porous ground no cavity forms and
  the load is carried entirely by the jammed backing pressing the membrane into the
  asperities - that is the friction-and-adhesion mode, and it is the one a wet wiping
  brick cares about. Switching the backing soft to hard changes adhesive strength
  by more than 30 times.
bio_scale_mm:
- 19.0
- 20.0
print_scale_mm:
- 19.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Negative mould for the elastic body designed in SolidWorks and made from photosensitive
  resin on a 3D printer, with PDMS (10:1) cast in it; the 25:1 PDMS membrane was cured
  on patterned and unpatterned wafers - Li 2022
actuation:
- pneumatic
- vacuum
parameters:
- name: base diameter
  min: 19
  max: 40
  unit: mm
  note: built surrogate is 19 mm basal plane and about 20 mm membrane; lower bound
    is the published size, upper my scaling for a gripper pad
- name: contact membrane thickness
  min: 0.3
  max: 1.0
  unit: mm
  note: built at 0.5 mm; the paper's own warning is that grains approaching this thickness
    degrade performance
- name: backing body thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: built at 1 mm
- name: grain diameter
  min: 0.074
  max: 0.25
  unit: mm
  note: 200-mesh beat 60-mesh on smooth and cracked glass; 60-mesh was too close to
    the 0.5 mm membrane thickness
- name: grain fill mass
  min: 0.5
  max: 1.2
  unit: g
  note: built with about 0.8 g in a 20 mm chamber; scale with chamber volume
- name: internal pressure differential
  min: 20
  max: 85
  unit: kPa
  note: measured at -80 kPa; also the jamming command signal
- name: preload force
  min: 1
  max: 6
  unit: N
  note: 3.5 N applied before pumping; peak pull-off 4.3 N at 1 mm/s on smooth glass
- name: stem inner diameter
  min: 3.2
  max: 8
  unit: mm
  note: the vent that both pressurises the cavity and re-fluidises the grains for
    release
references:
- doi: 10.1007/s42235-022-00238-5
  arxiv: null
  title: A Bioinspired Adhesive Sucker with Both Suction and Adhesion Mechanisms for
    Three-Dimensional Surfaces
  year: 2022
  resolved: true
tags:
- adhere
- grasp
- conform
- stiffen
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: this is the adhesion-side twin of the library''s jamming bricks -
  blk_conform_then_lock_dual_layer_jamming_palm, blk_particle_fibre_jamming_self_lock,
  blk_rotational_layer_jamming_printed_finger, blk_soft_particle_bed_wraps_then_jams
  and the beaded-string jamming joint all use jamming for stiffness, so the new content
  is jamming used as the SWITCHABLE BACKING BEHIND an adhesive membrane, with the
  rough-surface mode where no suction cavity exists at all. Two findings worth carrying
  to the template, both against expectation: (1) the microstructured membranes were
  WORSE dry than the flat one (18-19 kPa versus 41 kPa) because contact area wins,
  so texture on a suction face is not automatically good; (2) underwater, all three
  membranes fell to about 3 kPa, so membrane adhesion alone does not work wet - a
  wet-wiping brick needs the cavity or the jammed backing, not a textured skin. NO
  FDM EVIDENCE: the only print is a resin mould with PDMS cast into it, which is why
  it sits in other_print_evidence. To make this a TPU/PETG brick, print the chamber
  and the membrane as one compliant shell and fill it with a printable granular medium
  or a crushable lattice; the published 0.074 mm quartz is far below FDM resolution,
  and the 25 um columns are unreachable, which is why neither microstructure is in
  the parameter list as a print target. bio_scale_mm is NOT the animal''s foot - the
  source gives no in-vivo dimension, so I used the size the source actually measured,
  the 19-20 mm surrogate, and said so here.'
provenance:
  query: octopus sucker rim friction attachment rough
  seed: g034
  source: openalex
  worker: g034
  batch: 3
---

# Grain-jammed abalone conforming sucker

Organism: Abalone (Haliotidae, marine snail) foot; replicated as an artificial sucker.

Structure. A 19-20 mm elastomeric dome about 1 mm thick, bonded to a 0.5 mm viscoelastic contact membrane, with a hollow stem of 3.2 mm inner diameter and a leak valve closing an inner chamber loosely filled with about 0.8 g of 200-mesh (0.074 mm) quartz grains. The membrane face may carry 25 um columns, either 60 um cylinders at 80 um pitch or 30 um hexagonal prisms at 72 um pitch. The biological model is an abalone foot that spreads to drain bubbles and water, forms a pressure difference, and independently adjusts its own stiffness while pulling.

Function. One element that sticks to flat, cracked, curved and porous targets in air and underwater, and can lift objects both smaller and larger than itself - which defeats both conventional suction cups and friction-only grippers - then releases by putting air back into the chamber.

Mechanism. Preload flows the grains and deforms the body so the thin membrane conforms and seals. Withdrawing air through the stem jams the grains, so the backing goes hard and stops feeding the pull back into the contact. On a smooth surface the same pressure difference also draws the membrane centre in and a negative-pressure cavity carries part of the load; on cracked, rough or porous ground no cavity forms and the load is carried entirely by the jammed backing pressing the membrane into the asperities - that is the friction-and-adhesion mode, and it is the one a wet wiping brick cares about. Switching the backing soft to hard changes adhesive strength by more than 30 times.

Scale: organism 19 to 20 mm; proposed brick 19 to 40 mm.

Other print evidence (not FDM):
- Negative mould for the elastic body designed in SolidWorks and made from photosensitive resin on a 3D printer, with PDMS (10:1) cast in it; the 25:1 PDMS membrane was cured on patterned and unpatterned wafers - Li 2022

References:
- A Bioinspired Adhesive Sucker with Both Suction and Adhesion Mechanisms for Three-Dimensional Surfaces (2022), doi:10.1007/s42235-022-00238-5

Notes. OVERLAP: this is the adhesion-side twin of the library's jamming bricks - blk_conform_then_lock_dual_layer_jamming_palm, blk_particle_fibre_jamming_self_lock, blk_rotational_layer_jamming_printed_finger, blk_soft_particle_bed_wraps_then_jams and the beaded-string jamming joint all use jamming for stiffness, so the new content is jamming used as the SWITCHABLE BACKING BEHIND an adhesive membrane, with the rough-surface mode where no suction cavity exists at all. Two findings worth carrying to the template, both against expectation: (1) the microstructured membranes were WORSE dry than the flat one (18-19 kPa versus 41 kPa) because contact area wins, so texture on a suction face is not automatically good; (2) underwater, all three membranes fell to about 3 kPa, so membrane adhesion alone does not work wet - a wet-wiping brick needs the cavity or the jammed backing, not a textured skin. NO FDM EVIDENCE: the only print is a resin mould with PDMS cast into it, which is why it sits in other_print_evidence. To make this a TPU/PETG brick, print the chamber and the membrane as one compliant shell and fill it with a printable granular medium or a crushable lattice; the published 0.074 mm quartz is far below FDM resolution, and the 25 um columns are unreachable, which is why neither microstructure is in the parameter list as a print target. bio_scale_mm is NOT the animal's foot - the source gives no in-vivo dimension, so I used the size the source actually measured, the 19-20 mm surrogate, and said so here.
