---
id: blk_printed_ferromagnetic_hair_with_touch
name: Printed ferromagnetic hair with touch sensing
organism: Mammalia (hair shafts and fur; Kamata 2023 cites no species, only the printed
  hair structure)
structure: High-aspect-ratio filaments standing off a base, printed as hair on a filament
  machine, then planted into a soft resin body so each shaft is held compliantly at
  its root rather than clamped rigid.
function: 'Gives a bendable hairy skin for a printed object: the field registers being
  touched, follows an external magnet array, and can be attached to soft bodies. In
  the animal, hair does the same jobs - tactile sensing and directional contact at
  a distance from the body.'
mechanism: Each hair is a cantilever, so contact deflects it instead of transmitting
  a point load to the base. With a conductive or iron-loaded filament the deflection
  changes the shaft's electrical state, making the bristle field its own touch sensor;
  with the ferromagnetic filament an external magnet array pulls selected hairs, so
  the brush can be steered without wiring through the contact zone. Potting the roots
  in soft resin adds a hinge, which keeps slender hairs from snapping at the clamp.
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence:
- hair structures printed on an FDM printer in PLA (conventional baseline), conductive
  filament and magnetic iron filament, with printability of each filament validated
  - Kamata 2023
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: hair filament material
  min: null
  max: null
  unit: null
  note: PLA, conductive filament, or iron-loaded ferromagnetic filament, all FDM-printable
    (Kamata 2023); no diameters reported
- name: bristle diameter
  min: 0.6
  max: 1.5
  unit: mm
  note: not given by Kamata 2023; borrowed from the bristle sizes in the same seed
    (Kim 2022) as a printable starting band
- name: root potting compliance
  min: null
  max: null
  unit: null
  note: printed hair planted into soft craft resin so the root hinges (Kamata 2023);
    resin hardness not stated
- name: magnetic steering
  min: null
  max: null
  unit: null
  note: brushes attracted by magnet arrays (Kamata 2023); array pitch, field strength
    and filament loading are not in the abstract
- name: touch sensing output
  min: null
  max: null
  unit: null
  note: conductive hair detects when a human touches it (Kamata 2023); no resistance,
    threshold or wiring numbers given
references:
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects
  year: 2023
  resolved: true
- doi: 10.1186/s12903-022-02451-4
  arxiv: null
  title: Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed
    model base
  year: 2022
  resolved: true
tags:
- brush
- wipe
- clean
- reach
confidence: 0.7
status: parked
restricted: false
notes: 'This is the only hit in the seed with explicit FDM bristle/hair printing,
  which is why it is quoted as the printability anchor on the other cards. Overlaps
  blk_bristled_magnetic_fibre_probe_tip (magnetic bristled fibre end effector) and
  blk_follicle_potted_sensing_bristle (sensing bristle in a compliant follicle) closely;
  the new contribution is that both routes were actually printed on a filament machine,
  in conductive and ferromagnetic filament, with magnet-array actuation and touch
  detection demonstrated. Doubts: only the abstract was available, so no hair diameter,
  density or magnet layout is reported, and the soft-resin body is a cast craft resin,
  not a print, so other_print_evidence is empty. bio_scale_mm is my assumption for
  a hair tuft (the source reports no biological dimensions); print_scale_mm is a brush-patch
  size for a cobot fingertip chosen by me. Tagged brush/wipe, not adhere: nothing
  in the source claims adhesion.'
provenance:
  query: 3D printed brush bristles
  seed: p017
  source: openalex
  worker: p017
  batch: 3
---

# Printed ferromagnetic hair with touch sensing

Organism: Mammalia (hair shafts and fur; Kamata 2023 cites no species, only the printed hair structure).

Structure. High-aspect-ratio filaments standing off a base, printed as hair on a filament machine, then planted into a soft resin body so each shaft is held compliantly at its root rather than clamped rigid.

Function. Gives a bendable hairy skin for a printed object: the field registers being touched, follows an external magnet array, and can be attached to soft bodies. In the animal, hair does the same jobs - tactile sensing and directional contact at a distance from the body.

Mechanism. Each hair is a cantilever, so contact deflects it instead of transmitting a point load to the base. With a conductive or iron-loaded filament the deflection changes the shaft's electrical state, making the bristle field its own touch sensor; with the ferromagnetic filament an external magnet array pulls selected hairs, so the brush can be steered without wiring through the contact zone. Potting the roots in soft resin adds a hinge, which keeps slender hairs from snapping at the clamp.

Scale: organism 1 to 30 mm; proposed brick 10 to 60 mm.

FDM evidence:
- hair structures printed on an FDM printer in PLA (conventional baseline), conductive filament and magnetic iron filament, with printability of each filament validated - Kamata 2023

References:
- Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects (2023), doi:10.1145/3586182.3615823
- Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed model base (2022), doi:10.1186/s12903-022-02451-4

Notes. This is the only hit in the seed with explicit FDM bristle/hair printing, which is why it is quoted as the printability anchor on the other cards. Overlaps blk_bristled_magnetic_fibre_probe_tip (magnetic bristled fibre end effector) and blk_follicle_potted_sensing_bristle (sensing bristle in a compliant follicle) closely; the new contribution is that both routes were actually printed on a filament machine, in conductive and ferromagnetic filament, with magnet-array actuation and touch detection demonstrated. Doubts: only the abstract was available, so no hair diameter, density or magnet layout is reported, and the soft-resin body is a cast craft resin, not a print, so other_print_evidence is empty. bio_scale_mm is my assumption for a hair tuft (the source reports no biological dimensions); print_scale_mm is a brush-patch size for a cobot fingertip chosen by me. Tagged brush/wipe, not adhere: nothing in the source claims adhesion.
