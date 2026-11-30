---
id: blk_helically_coiled_sma_muscle_pair
name: Helically coiled SMA muscle pair
organism: Vertebrata (antagonistic skeletal-muscle pair abstracted; the coil itself
  is nitinol, not a biological part)
structure: A short open helix wound from 0.2-0.5 mm nickel-titanium wire, 1.0-1.5
  mm helix diameter, 12-20 turns, 6.3-20 mm free length, used as a linear muscle.
  In the printed TPU hand eight of them are laid out as parallel antagonistic flexor/extensor
  pairs, one pair per digit joint chain, anchored at both ends in the printed structure.
function: The heated coil shortens and pulls the flexor side to bend the finger while
  its antagonist stretches; driving the antagonist pulls the finger open, so the same
  pair supplies both grasp force and active release with no spring, silent and with
  a high force-to-weight ratio.
mechanism: 'Resistive heating drives the martensite-to-austenite transformation and
  the helix unwinds slightly, shortening overall. Coiling converts the roughly 5%
  stroke of a straight wire into a much larger stroke at reduced force, which is exactly
  what removes the displacement-amplifying routing that straight-SMA hands need. Speed
  is set by cooling: 0.125 Hz in still air without active cooling, while bundles of
  coils water-heated at 40-93 C and cooled at 28 C reach 1 Hz at 50-58% strain lifting
  10 kg (28.7% strain at 1.67 Hz).'
bio_scale_mm:
- 6.3
- 20.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Coiled SMA muscles mounted in a hand printed in flexible TPU, print process named
  only as 3D printing / additive manufacturing, Deng & Tadesse 2021
actuation:
- sma
- hydraulic
parameters:
- name: wire_diameter
  min: 0.2
  max: 0.5
  unit: mm
  note: 0.2 mm in the reported hand and in the 4-finger 22-muscle hand, 0.45 mm and
    0.5 mm in the earlier fingers
- name: helix_diameter
  min: 1.0
  max: 1.5
  unit: mm
  note: spring diameter of the wound coil
- name: turns
  min: 12
  max: 20
  unit: count
  note: coil count
- name: coil_free_length
  min: 6.3
  max: 20
  unit: mm
  note: as reported for the four builds compared in the review
- name: coils_per_hand
  min: 8
  max: 22
  unit: count
  note: 8 for 14 DOF with paired digits, 22 for 11 DOF with individual phalangeal
    control
- name: contractile_strain
  min: 5
  max: 58
  unit: '%'
  note: about 5% for a straight wire, 50-58% for water-driven coil bundles, 28.7%
    when the frequency is pushed to 1.67 Hz
- name: single_coil_lift
  min: 3.5
  max: 3.5
  unit: N
  note: 0.45 mm wire coil lifting 10 mm at 0.11 Hz, the smallest reported antagonistic
    finger muscle
- name: printed_anchor_cartridge_length
  min: 30
  max: 80
  unit: mm
  note: 'PROPOSED: a TPU cartridge that grips both coil ends and the anchor eyelets;
    the 6-20 mm coil itself is wound, not printed, so the printable part of this brick
    is its anchor, pretension and routing'
references:
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2021
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: closest existing brick is blk_nylon_sma_fibre_array_muscle (nylon
  plies plus SMA fibres) and, for the pairing idea, blk_antagonistic_flexor_extensor_tendon_finger
  and blk_muscle_tendon_series_elastic_joint; this card adds published helix geometry
  (wire diameter, helix diameter, turns, length) and duty data (0.11-1 Hz, 5-58% strain,
  3.5 N, 7.82 W) that a template can be scaled from. Confidence is low because the
  active element is a wound nitinol helix that FDM cannot reproduce; a 5-150 mm print
  reproduces the anchor cartridge, pretension and the antagonistic layout only. The
  bio-scale field carries the reported coil envelope because no organism dimension
  is given by the source. The host hand is TPU-printed but the process is not named,
  hence other_print_evidence. Park et al. and Farias et al. are described only inside
  this review, so they are not listed as separate references.'
provenance:
  query: servo actuated 3D printed prosthetic hand underactuated
  seed: v035
  source: crossref
  worker: v035
  batch: 2
---

# Helically coiled SMA muscle pair

Organism: Vertebrata (antagonistic skeletal-muscle pair abstracted; the coil itself is nitinol, not a biological part).

Structure. A short open helix wound from 0.2-0.5 mm nickel-titanium wire, 1.0-1.5 mm helix diameter, 12-20 turns, 6.3-20 mm free length, used as a linear muscle. In the printed TPU hand eight of them are laid out as parallel antagonistic flexor/extensor pairs, one pair per digit joint chain, anchored at both ends in the printed structure.

Function. The heated coil shortens and pulls the flexor side to bend the finger while its antagonist stretches; driving the antagonist pulls the finger open, so the same pair supplies both grasp force and active release with no spring, silent and with a high force-to-weight ratio.

Mechanism. Resistive heating drives the martensite-to-austenite transformation and the helix unwinds slightly, shortening overall. Coiling converts the roughly 5% stroke of a straight wire into a much larger stroke at reduced force, which is exactly what removes the displacement-amplifying routing that straight-SMA hands need. Speed is set by cooling: 0.125 Hz in still air without active cooling, while bundles of coils water-heated at 40-93 C and cooled at 28 C reach 1 Hz at 50-58% strain lifting 10 kg (28.7% strain at 1.67 Hz).

Scale: organism 6.3 to 20 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Coiled SMA muscles mounted in a hand printed in flexible TPU, print process named only as 3D printing / additive manufacturing, Deng & Tadesse 2021

References:
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2021), doi:10.3390/act10010006

Notes. OVERLAP: closest existing brick is blk_nylon_sma_fibre_array_muscle (nylon plies plus SMA fibres) and, for the pairing idea, blk_antagonistic_flexor_extensor_tendon_finger and blk_muscle_tendon_series_elastic_joint; this card adds published helix geometry (wire diameter, helix diameter, turns, length) and duty data (0.11-1 Hz, 5-58% strain, 3.5 N, 7.82 W) that a template can be scaled from. Confidence is low because the active element is a wound nitinol helix that FDM cannot reproduce; a 5-150 mm print reproduces the anchor cartridge, pretension and the antagonistic layout only. The bio-scale field carries the reported coil envelope because no organism dimension is given by the source. The host hand is TPU-printed but the process is not named, hence other_print_evidence. Park et al. and Farias et al. are described only inside this review, so they are not listed as separate references.
