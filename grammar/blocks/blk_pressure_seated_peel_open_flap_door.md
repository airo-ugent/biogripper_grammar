---
id: blk_pressure_seated_peel_open_flap_door
name: Pressure-seated peel-open flap door
organism: U. uniflora trapdoor type terrestrial bladderworts (U. uniflora, U. dichotoma,
  U. menziesii, U. rostrata, U. welwitschii, U. cornuta, U. prehensilis, U. livida),
  trapdoor on threshold
structure: A flat to slightly curved door plate held at an acute 19-38 deg angle against
  the threshold, without a distinct velum or threshold cavity, sealed with mucilage
  and carrying sessile glands or kriss-trichomes instead of classic trigger hairs.
function: Seals a charged trap in habitats where water, and therefore a reliable pressure
  load, is only intermittent, and opens by detaching slowly along its length and swinging
  rather than by a violent curvature snap.
mechanism: Pressure holds the plate onto its seat; firing peels the edge up progressively
  instead of inverting the whole plate, so the initial movement is slow while the
  subsequent swing is quick and the door re-seats by itself. It is the low-pressure,
  hinge-like end of the trapdoor design space.
bio_scale_mm:
- 0.2
- 1.3
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- vacuum
- pneumatic
parameters:
- name: door_to_threshold_set_angle
  min: 19
  max: 38
  unit: deg
  note: 'UUTT rows of Westermeier 2017 Table 1: U. menziesii 19, U. rostrata 22, U.
    uniflora and U. dichotoma 24, U. cornuta 33, U. prehensilis 35, U. welwitschii
    36, U. livida 38'
- name: peel_detach_time
  min: 1
  max: 29
  unit: ms
  note: initial trapdoor movement after triggering, Table 2 (U. cornuta 4.7 +/- 0.5
    ms; U. prehensilis 11.4 +/- 7.2 ms)
- name: door_swing_open_time
  min: 3
  max: 8
  unit: ms
  note: Table 2 (U. cornuta 4 +/- 2.5 ms; U. prehensilis 4.1 +/- 1.0 ms)
- name: reseat_closure_time
  min: 9
  max: 27
  unit: ms
  note: Table 2 (U. cornuta 18.3 +/- 7.9 ms; U. prehensilis 13.4 +/- 4.0 ms)
- name: curvature_inversion
  min: 0
  max: 0
  unit: absent flag
  note: absent in all UUTT subtypes, the feature separating it from the aquatic snap
    type
- name: velum_and_threshold_cavity
  min: 0
  max: 0
  unit: absent flag
  note: scored none in UUTT species, so the seal relies on mucilage alone
- name: spontaneous_firing_mode
  min: null
  max: null
  unit: mode random/metronomic/burst
  note: per species (Table 1); U. prehensilis shows all three
references:
- doi: 10.1038/s41598-017-12324-4
  arxiv: null
  title: Trap diversity and character evolution in carnivorous bladderworts (Utricularia,
    Lentibulariaceae)
  year: 2017
  resolved: true
tags:
- capture
- conform
- clean
- lock
confidence: 0.66
status: verified
restricted: false
notes: 'The gentle twin of the snap card: a pressure-seated one-way flap that opens
  by peeling, printable in one piece as a TPU 95A flap against a PETG seat at 15-35
  mm. Useful as a check valve inside a printed debris or extraction channel (back-pressure
  closes it harder, forward flow peels it open) and as a low-force one-way scraper
  lip that does not dig in. Highest confidence in the set because a peel flap needs
  no tuned buckling threshold. Doubt: no opening force, seat pressure or leakage measurement
  is reported for the UUTT species, and the 19-38 deg seat angle is the only number
  the sources give for its posture; no source printed any Utricularia door by any
  process. Overlap: no existing brick is a one-way flap; tip_nail_scoop (nail-backed
  wedge tip) is the nearest hard-backed soft leading edge if a template is wanted
  at the fingertip.'
provenance:
  query: Utricularia suction trap door mechanics
  seed: rb018a
  source: openalex
  worker: rb018a
  batch: 4
---

# Pressure-seated peel-open flap door

Organism: U. uniflora trapdoor type terrestrial bladderworts (U. uniflora, U. dichotoma, U. menziesii, U. rostrata, U. welwitschii, U. cornuta, U. prehensilis, U. livida), trapdoor on threshold.

Structure. A flat to slightly curved door plate held at an acute 19-38 deg angle against the threshold, without a distinct velum or threshold cavity, sealed with mucilage and carrying sessile glands or kriss-trichomes instead of classic trigger hairs.

Function. Seals a charged trap in habitats where water, and therefore a reliable pressure load, is only intermittent, and opens by detaching slowly along its length and swinging rather than by a violent curvature snap.

Mechanism. Pressure holds the plate onto its seat; firing peels the edge up progressively instead of inverting the whole plate, so the initial movement is slow while the subsequent swing is quick and the door re-seats by itself. It is the low-pressure, hinge-like end of the trapdoor design space.

Scale: organism 0.2 to 1.3 mm; proposed brick 15 to 35 mm.

References:
- Trap diversity and character evolution in carnivorous bladderworts (Utricularia, Lentibulariaceae) (2017), doi:10.1038/s41598-017-12324-4

Notes. The gentle twin of the snap card: a pressure-seated one-way flap that opens by peeling, printable in one piece as a TPU 95A flap against a PETG seat at 15-35 mm. Useful as a check valve inside a printed debris or extraction channel (back-pressure closes it harder, forward flow peels it open) and as a low-force one-way scraper lip that does not dig in. Highest confidence in the set because a peel flap needs no tuned buckling threshold. Doubt: no opening force, seat pressure or leakage measurement is reported for the UUTT species, and the 19-38 deg seat angle is the only number the sources give for its posture; no source printed any Utricularia door by any process. Overlap: no existing brick is a one-way flap; tip_nail_scoop (nail-backed wedge tip) is the nearest hard-backed soft leading edge if a template is wanted at the fingertip.
