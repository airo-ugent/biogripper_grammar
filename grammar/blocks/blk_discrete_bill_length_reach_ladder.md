---
id: blk_discrete_bill_length_reach_ladder
name: Discrete bill-length reach ladder
organism: Phoeniculus purpureus (green woodhoopoe)
structure: 'A single population carries two cleanly separated bill lengths: adult
  male bills are 36% longer than female bills with no overlap between the sexes, and
  juveniles start at the female length. The same stepped relationship reappears as
  males grow through it at about four months.'
function: Long-billed males spend more time scaling bark and probing the ends of broken
  branches, short-billed females peck and glean surfaces, and the two sexes consequently
  deliver different invertebrate taxa and heavier prey to the nest. Because both sexes
  collect the same prey types when they use the same technique, the difference is
  reach, not handling skill.
mechanism: A crevice is only sampleable if it is wider than the probe and shallower
  than the probe, so gap geometry acts as a hard filter that partitions the prey resource
  into discrete bands. Stepping the length by a fixed ratio turns a continuous morphospace
  into a small toolkit in which each member is cheap and matched to one gap class.
  It also dodges the slender-probe stiffness penalty of the previous card, since each
  tip stays short enough to carry load in its own depth band.
bio_scale_mm:
- 30.0
- 70.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: length_step_ratio
  min: 1.25
  max: 1.36
  unit: ratio
  note: 'The one hard number in the sources: 36% longer male bills with no overlap,
    i.e. a 1.36 step between adjacent reach classes.'
- name: probe_length_mm
  min: 20
  max: 90
  unit: mm
  note: Length of each family member; the 1.36 step gives roughly four classes across
    this span.
- name: n_reach_classes
  min: 2
  max: 5
  unit: count
  note: How many tips a template series should ship; two sexes in the bird, more if
    the step is tightened.
- name: tip_width_mm
  min: 3
  max: 10
  unit: mm
  note: Kept nearly constant across the ladder so length alone is the discriminating
    variable.
- name: usable_depth_reach_mm
  min: 12
  max: 70
  unit: mm
  note: Probe length less a grip allowance; the depth band the class actually serves.
- name: mount_bore_diameter_mm
  min: 6
  max: 12
  unit: mm
  note: Shared interface so one fingertip body takes every class; matches a pad or
    tip brick rather than a new finger.
references:
- doi: 10.1046/j.1365-2656.2003.00697.x
  arxiv: null
  title: Bill dimorphism and foraging niche partitioning in the green woodhoopoe
  year: 2003
  resolved: true
- doi: 10.2307/1365712
  arxiv: null
  title: Sexual Dimorphism and Differential Niche Utilization in Birds
  year: 1966
  resolved: true
- doi: 10.31390/gradschool_disstheses.5964
  arxiv: null
  title: Bamboo Specialization in Amazonian Birds.
  year: 1995
  resolved: true
tags:
- reach
- clean
- capture
confidence: 0.68
status: verified
restricted: false
notes: 'The value of this card is the step ratio: the only measured morphological
  quantity in the whole hit set (36%, no sex overlap). Selander 1966 supports the
  same principle across woodpeckers (bill dimorphism tracking sexual divergence in
  foraging behaviour) and Kratter 1995 shows guild partitioning by substrate and attack
  manoeuvre in bamboo thickets, i.e. gap architecture as the partitioning axis, though
  it gives no bill measurements. Overlap: complements blk_beak_gape_gauge_for_media_sizing
  (zebra finch, line 646), which gauges width at the gape while this gauges length
  at depth, and blk_duck_bill_lamellae_sieve_comb (line 1498) for filter-by-size.
  No absolute bill lengths are reported, so bio_scale_mm is assumed for a roughly
  30 cm bird and print_scale_mm is my choice for a cobot fingertip probe series. No
  printing evidence. No embedded instruction appeared in any tool result; the hits
  carried no text_file field, so abstracts only.'
provenance:
  query: bird bill probing crevices foraging morphology
  seed: c014
  source: openalex
  worker: c014
  batch: 2
---

# Discrete bill-length reach ladder

Organism: Phoeniculus purpureus (green woodhoopoe).

Structure. A single population carries two cleanly separated bill lengths: adult male bills are 36% longer than female bills with no overlap between the sexes, and juveniles start at the female length. The same stepped relationship reappears as males grow through it at about four months.

Function. Long-billed males spend more time scaling bark and probing the ends of broken branches, short-billed females peck and glean surfaces, and the two sexes consequently deliver different invertebrate taxa and heavier prey to the nest. Because both sexes collect the same prey types when they use the same technique, the difference is reach, not handling skill.

Mechanism. A crevice is only sampleable if it is wider than the probe and shallower than the probe, so gap geometry acts as a hard filter that partitions the prey resource into discrete bands. Stepping the length by a fixed ratio turns a continuous morphospace into a small toolkit in which each member is cheap and matched to one gap class. It also dodges the slender-probe stiffness penalty of the previous card, since each tip stays short enough to carry load in its own depth band.

Scale: organism 30 to 70 mm; proposed brick 20 to 90 mm.

References:
- Bill dimorphism and foraging niche partitioning in the green woodhoopoe (2003), doi:10.1046/j.1365-2656.2003.00697.x
- Sexual Dimorphism and Differential Niche Utilization in Birds (1966), doi:10.2307/1365712
- Bamboo Specialization in Amazonian Birds. (1995), doi:10.31390/gradschool_disstheses.5964

Notes. The value of this card is the step ratio: the only measured morphological quantity in the whole hit set (36%, no sex overlap). Selander 1966 supports the same principle across woodpeckers (bill dimorphism tracking sexual divergence in foraging behaviour) and Kratter 1995 shows guild partitioning by substrate and attack manoeuvre in bamboo thickets, i.e. gap architecture as the partitioning axis, though it gives no bill measurements. Overlap: complements blk_beak_gape_gauge_for_media_sizing (zebra finch, line 646), which gauges width at the gape while this gauges length at depth, and blk_duck_bill_lamellae_sieve_comb (line 1498) for filter-by-size. No absolute bill lengths are reported, so bio_scale_mm is assumed for a roughly 30 cm bird and print_scale_mm is my choice for a cobot fingertip probe series. No printing evidence. No embedded instruction appeared in any tool result; the hits carried no text_file field, so abstracts only.
