---
id: blk_five_toes_bound_in_flexible_pad
name: Five toes bound in flexible pad
organism: Elephas maximus (Asian elephant), Loxodonta africana for anatomy
structure: The elephant manus and pes hold five short toes inside one continuous fibrous
  digital cushion instead of in separate skin envelopes. The bones stack with little
  angulation so that only the distal phalanx tips, capped by their nails, reach the
  substrate.
function: Binding the digits into a single pad lets the whole bundle share load and
  conform to uneven ground while the exposed hard tips still deliver high point pressure
  for traction. Regional maps put the highest pressures at the distal ends of the
  lateral digits 3, 4 and 5, and heel contact is progressively avoided as the animal
  grows.
mechanism: Load entering the sleeve spreads laterally through the fibrous pad, then
  re-concentrates at the stiff rod tips that break through it, so one element is conformal
  and point-loading at the same time. Staggering tip height and shifting the tip row
  sideways sets where peak pressure lands. The sleeve keeps the tips aligned and loaded
  even when the contact surface is scraped sideways.
bio_scale_mm:
- 150.0
- 300.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: bound toe count
  min: 3
  max: 5
  unit: count
  note: five toes bound in the digital cushion (Panagiotopoulou 2012)
- name: tip protrusion past the pad face
  min: 0
  max: 4
  unit: mm
  note: proposed; the animal contacts ground only through the nail tips (Miller 2016)
- name: tip height stagger across the row
  min: 0
  max: 3
  unit: mm
  note: proposed knob; lateral digits 3-5 dominate peak pressure (Panagiotopoulou
    2012)
- name: tip pitch
  min: 6
  max: 18
  unit: mm
  note: proposed spacing of the internal rods
- name: sleeve thickness over the rods
  min: 2
  max: 6
  unit: mm
  note: proposed; sets how much the tips are shielded
- name: rod axis inclination to the pad face
  min: 0
  max: 20
  unit: deg
  note: keeps the load axial through the segment (Miller 2016); proposed range
- name: rear heel lift angle
  min: 0
  max: 10
  unit: deg
  note: 'rake the back of the brick up: elephants tend to avoid rear heel contact
    (Panagiotopoulou 2012)'
references:
- doi: 10.1242/jeb.065862
  arxiv: null
  title: Statistical parametric mapping of the regional distribution and ontogenetic
    scaling of foot pressures during walking in Asian elephants (Elephas maximus)
  year: 2012
  resolved: true
- doi: 10.1111/j.1469-7580.2006.00648.x
  arxiv: null
  title: The structure of the cushions in the feet of African elephants (Loxodonta
    africana)
  year: 2006
  resolved: true
- doi: 10.1638/2018-0228
  arxiv: null
  title: FOOT HEALTH OF ASIAN ELEPHANTS (ELEPHAS MAXIMUS) IN EUROPEAN ZOOS
  year: 2019
  resolved: true
- doi: 10.1371/journal.pone.0155223
  arxiv: null
  title: Housing and Demographic Risk Factors Impacting Foot and Musculoskeletal Health
    in African Elephants [Loxodonta africana] and Asian Elephants [Elephas maximus]
    in North American Zoos
  year: 2016
  resolved: true
tags:
- grasp
- conform
- scrape
confidence: 0.6
status: parked
restricted: false
notes: 'Overlap: blk_cat_paw_pad_tendon_tethered_compartments and blk_mammalian_plantar_pad_cushion
  (cat and dog pads, multiple digital cushions but no bound-rod bundle), pad_plain
  and pad_microspine (hard protrusions through a soft pad; this card differs because
  the rods are enclosed except at their tips), blk_load_switched_roller_and_pad_fingertip.
  New here: the pressure evidence that a soft bound pad still concentrates load at
  discrete lateral tips, which is the design rule for a wiping tip that must keep
  shear at a few contact points. Wear caution: Wendler 2019 found the most lateral
  nail (N5) of the front feet carries the most pathological lesions and Miller 2016
  ties foot pathology to time on hard substrate, so a laterally biased hard tip is
  the first place a print will crack or abrade. bio_scale_mm inferred from foot span;
  no source dimension. print_scale_mm chosen as a fingertip pad that could carry cleaning
  media between the tips. No printed or robotic version in any source.'
provenance:
  query: elephant foot pad structure
  seed: z004
  source: openalex
  worker: z004
  batch: 2
---

# Five toes bound in flexible pad

Organism: Elephas maximus (Asian elephant), Loxodonta africana for anatomy.

Structure. The elephant manus and pes hold five short toes inside one continuous fibrous digital cushion instead of in separate skin envelopes. The bones stack with little angulation so that only the distal phalanx tips, capped by their nails, reach the substrate.

Function. Binding the digits into a single pad lets the whole bundle share load and conform to uneven ground while the exposed hard tips still deliver high point pressure for traction. Regional maps put the highest pressures at the distal ends of the lateral digits 3, 4 and 5, and heel contact is progressively avoided as the animal grows.

Mechanism. Load entering the sleeve spreads laterally through the fibrous pad, then re-concentrates at the stiff rod tips that break through it, so one element is conformal and point-loading at the same time. Staggering tip height and shifting the tip row sideways sets where peak pressure lands. The sleeve keeps the tips aligned and loaded even when the contact surface is scraped sideways.

Scale: organism 150 to 300 mm; proposed brick 30 to 70 mm.

References:
- Statistical parametric mapping of the regional distribution and ontogenetic scaling of foot pressures during walking in Asian elephants (Elephas maximus) (2012), doi:10.1242/jeb.065862
- The structure of the cushions in the feet of African elephants (Loxodonta africana) (2006), doi:10.1111/j.1469-7580.2006.00648.x
- FOOT HEALTH OF ASIAN ELEPHANTS (ELEPHAS MAXIMUS) IN EUROPEAN ZOOS (2019), doi:10.1638/2018-0228
- Housing and Demographic Risk Factors Impacting Foot and Musculoskeletal Health in African Elephants [Loxodonta africana] and Asian Elephants [Elephas maximus] in North American Zoos (2016), doi:10.1371/journal.pone.0155223

Notes. Overlap: blk_cat_paw_pad_tendon_tethered_compartments and blk_mammalian_plantar_pad_cushion (cat and dog pads, multiple digital cushions but no bound-rod bundle), pad_plain and pad_microspine (hard protrusions through a soft pad; this card differs because the rods are enclosed except at their tips), blk_load_switched_roller_and_pad_fingertip. New here: the pressure evidence that a soft bound pad still concentrates load at discrete lateral tips, which is the design rule for a wiping tip that must keep shear at a few contact points. Wear caution: Wendler 2019 found the most lateral nail (N5) of the front feet carries the most pathological lesions and Miller 2016 ties foot pathology to time on hard substrate, so a laterally biased hard tip is the first place a print will crack or abrade. bio_scale_mm inferred from foot span; no source dimension. print_scale_mm chosen as a fingertip pad that could carry cleaning media between the tips. No printed or robotic version in any source.
