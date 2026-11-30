---
id: blk_proleg_suction_cup_grip_array
name: Proleg suction-cup grip array
organism: Pieris brassicae and other lepidopteran larvae (caterpillars)
structure: A soft, fluid-filled abdominal proleg ends in an expanded footpad that
  sits on the substrate like a cup, and a row of these cups runs along the belly,
  with the terminal segment acting as a fixed pivot. The front thoracic legs are separate,
  stiffer probing appendages.
function: The cups anchor the animal while its body stretches and shortens, holding
  on until one pair at a time lets go so the contraction wave can travel from rear
  to head. Grip works on horizontal, vertical and inverted paths as long as the surface
  can be adhered to.
mechanism: 'Grip is a tension threshold rather than a latch: the body behaves as an
  elastic chain and each proleg as a compliant spring on an elastic foundation that
  can pull against the substrate only up to a limit. When the muscle contraction redistributes
  load, the tensile force at one cup exceeds its adhesion limit and it peels off while
  its neighbours stay attached, so the detachment order is set by stiffness and load,
  not by command. The paper shows the whole cycle obeys quasi-static laws, which is
  why a purely passive printed elastic chain with cup feet can reproduce the sequence.'
bio_scale_mm:
- 0.24
- 3.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- vacuum
parameters:
- name: cup diameter
  min: 8
  max: 25
  unit: mm
  note: 'proposed: a fingertip pad able to seal on a 20-60 mm tube; no printed version
    in the source'
- name: cup pitch along the finger
  min: 10
  max: 30
  unit: mm
  note: proposed analogue of the spacing between successive proleg pairs
- name: backbone beam thickness
  min: 2
  max: 8
  unit: mm
  note: proposed; this is the body-elasticity knob that sets how load is shared between
    cups
- name: release tension threshold
  min: null
  max: null
  unit: N
  note: the central model parameter (Winkler foundation with a tensile cut-off); the
    number is in the part of the paper beyond the 20k-character extract
- name: body stretch ratio
  min: 1.0
  max: 2.0
  unit: '-'
  note: longitudinal muscle shortens below resting length and stretches almost to
    double it
- name: larval body length (scale reference)
  min: 38
  max: 38
  unit: mm
  note: 'measured larva: 0.35 g, ~1.7 mm/s over 29 s intervals'
- name: crawl cycle period
  min: 1.2
  max: 1.2
  unit: s
  note: single contraction plus sequential proleg detachment cycle on a slender birch
    stick
- name: grip substrate Young modulus
  min: 10000
  max: 12000
  unit: MPa
  note: birch stick used as the adherend, i.e. the pad is demonstrated on hard smooth
    timber
references:
- doi: 10.1098/rsif.2024.0703
  arxiv: null
  title: Competition between elasticity and adhesion in caterpillar locomotion
  year: 2025
  resolved: true
- doi: 10.26879/1591
  arxiv: null
  title: The winding trail of a prominent moth (Notodontidae) caterpillar from Miocene
    amber
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- adhere
- conform
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'New brick, no mechanism duplicate in the library; nearest neighbours are pad_plain
  (a plain fingertip pad, no load-sharing release behaviour) and pad_scales (anisotropic
  friction from geometry, not from a tension threshold). Read as a brick it is an
  array of peel-off cups on one compliant beam that self-selects which foot carries
  load. Doubt: the biological cup works with a wet secretion, so a dry TPU print will
  give much weaker normal adhesion; the transferable part is the threshold-and-load-sharing
  behaviour, not the suction. bio_scale_mm lower bound is the 240 um abdominal proleg
  measured in the 3 mm amber larva (10.26879/1591, read); upper bound is that ratio
  (about 8 percent of body length) applied to the 38 mm Pieris larva, since the RSIF
  paper reports no proleg size, so the upper bound is my extrapolation. print_scale_mm
  12-30 mm chosen to sit on a cobot fingertip (pad family) while remaining large enough
  to print a sealable rim.'
provenance:
  query: caterpillar proleg grasping
  seed: s015
  source: s2
  worker: s015
  batch: 1
---

# Proleg suction-cup grip array

Organism: Pieris brassicae and other lepidopteran larvae (caterpillars).

Structure. A soft, fluid-filled abdominal proleg ends in an expanded footpad that sits on the substrate like a cup, and a row of these cups runs along the belly, with the terminal segment acting as a fixed pivot. The front thoracic legs are separate, stiffer probing appendages.

Function. The cups anchor the animal while its body stretches and shortens, holding on until one pair at a time lets go so the contraction wave can travel from rear to head. Grip works on horizontal, vertical and inverted paths as long as the surface can be adhered to.

Mechanism. Grip is a tension threshold rather than a latch: the body behaves as an elastic chain and each proleg as a compliant spring on an elastic foundation that can pull against the substrate only up to a limit. When the muscle contraction redistributes load, the tensile force at one cup exceeds its adhesion limit and it peels off while its neighbours stay attached, so the detachment order is set by stiffness and load, not by command. The paper shows the whole cycle obeys quasi-static laws, which is why a purely passive printed elastic chain with cup feet can reproduce the sequence.

Scale: organism 0.24 to 3 mm; proposed brick 12 to 30 mm.

References:
- Competition between elasticity and adhesion in caterpillar locomotion (2025), doi:10.1098/rsif.2024.0703
- The winding trail of a prominent moth (Notodontidae) caterpillar from Miocene amber (2026), doi:10.26879/1591

Notes. New brick, no mechanism duplicate in the library; nearest neighbours are pad_plain (a plain fingertip pad, no load-sharing release behaviour) and pad_scales (anisotropic friction from geometry, not from a tension threshold). Read as a brick it is an array of peel-off cups on one compliant beam that self-selects which foot carries load. Doubt: the biological cup works with a wet secretion, so a dry TPU print will give much weaker normal adhesion; the transferable part is the threshold-and-load-sharing behaviour, not the suction. bio_scale_mm lower bound is the 240 um abdominal proleg measured in the 3 mm amber larva (10.26879/1591, read); upper bound is that ratio (about 8 percent of body length) applied to the 38 mm Pieris larva, since the RSIF paper reports no proleg size, so the upper bound is my extrapolation. print_scale_mm 12-30 mm chosen to sit on a cobot fingertip (pad family) while remaining large enough to print a sealable rim.
