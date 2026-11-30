---
id: blk_slender_probing_shaft_reach_equals
name: Slender probing shaft, reach equals length
organism: Limosa lapponica (bar-tailed godwit) and probing Scolopacidae generally
  (Calidris canutus, Scolopax rusticola)
structure: A long, narrow, laterally compressed bill shaft that tapers to a rounded
  tip and is driven deep into soft sediment, with the sensory bill-tip organ sitting
  at the end of that shaft. The upper bill projects well past the lower one, so the
  leading jaw does the insertion.
function: 'It turns reach into the axis of resource partitioning: the bird takes prey
  buried below the depth that shorter bills, visual feeders and pecking birds can
  access, and in godwits the longer-billed females eat deep lugworms while the shorter-billed
  males take shallow prey. Populations and sexes distribute themselves by prey burying
  depth relative to bill length, and short-billed birds leave a site when prey bury
  too deep.'
mechanism: 'Insertion depth scales directly with shaft length, and the switch between
  the two search gaits is a fraction of that length: Duijns records males pecking
  with less than one third of the bill in the sediment and females probing with more
  than one third. The slender cross-section parts grains with low axial force and
  leaves a small crater, so the same hole can be re-entered in a coarse sampling grid
  whose spacing is set by the detection footprint, which Piersma found exceeds the
  area actually touched. Two counter-moves limit the design: profitable prey (Arenicola
  marina) retract down their burrows out of reach of even the longest probe, and flats
  rich in gravel and shell fragments deter probing altogether, acting as a physical
  refuge.'
bio_scale_mm:
- 14.0
- 100.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: gait threshold, inserted fraction of shaft length
  min: 0.33
  max: 0.33
  unit: fraction
  note: 'source value (Duijns 2014, thesis text): peck below one third of the bill
    in sediment, probe above one third; a printed probe could carry a collar at this
    station'
- name: probe shaft length
  min: 60
  max: 150
  unit: mm
  note: PROPOSED for a cobot gap probe; set by the reach the gripper needs, with the
    1/3 rule giving a 20-50 mm peck band and 50-150 mm probe band
- name: tip width
  min: 2
  max: 8
  unit: mm
  note: PROPOSED; the sources say only that the probing bill is long and narrow, no
    width is reported in the texts read
- name: length to width aspect ratio
  min: 15
  max: 40
  unit: ratio
  note: PROPOSED, derived from the two values above; the risk to watch is Euler buckling
    of a TPU shaft under axial load in wet sand
- name: taper half-angle
  min: 3
  max: 15
  unit: deg
  note: PROPOSED; a shallow taper parts grains instead of ploughing, but too sharp
    and the tip deflects off coarse inclusions
- name: re-insertion pitch
  min: 10
  max: 40
  unit: mm
  note: PROPOSED; Piersma's instantaneous area of discovery was larger than the area
    touched by probing knots, so probe positions may be spaced wider than the tip
- name: coarse-inclusion clearance
  min: 2
  max: 6
  unit: mm
  note: PROPOSED from VanDusen 2019, where gravel and shell in sand deterred probing
    shorebirds and sheltered polychaete prey despite higher prey density
references:
- doi: 10.1101/2025.08.24.671984
  arxiv: null
  title: Beak elongation as key innovation in shorebird adaptive radiation
  year: 2025
  resolved: true
- doi: 10.1371/journal.pone.0080036
  arxiv: null
  title: 'The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions
    of the Brain: Comparisons with Shorebirds'
  year: 2013
  resolved: true
- doi: 10.2307/5652
  arxiv: null
  title: Holling's Functional Response Model as a Tool to Link the Food-Finding Mechanism
    of a Probing Shorebird with its Spatial Distribution
  year: 1995
  resolved: true
- doi: 10.17615/n6dx-bh57
  arxiv: null
  title: 'Habitat complexity and patch choice: spatiotemporal distribution of foraging
    shorebirds on intertidal sand flats'
  year: 2019
  resolved: true
tags:
- reach
- capture
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: closest to the existing blk_crevice_wedging_tapered_probe_tip (earthworm)
  and blk_reciprocating_segmented_insertion_probe (parasitic wasp), and it is the
  comparative-behaviour companion to blk_beak_gauge_for_media_sizing; what it adds
  is a length-scaled reach law with a printed depth station at one third of the shaft,
  plus two documented failure modes (target retreats deeper than reach; coarse grit
  deflects the probe). Beak elongation as key innovation (Baguette 2025) is the independent
  evidence that reach itself, not tip detail, opens the niche - multiple origins of
  elongated beaks, each with its own foraging and transport syndrome. Source gap to
  flag: Duijns 2014, the origin of the one-third rule and the lugworm retraction result,
  has no DOI or arXiv id in the hit record, so it cannot be a references entry here
  (open-access PDF at vliz.be/imisdocs/publications/49/266949.pdf). The 100 mm upper
  bound of bio_scale_mm is my order-of-magnitude estimate of the inserted shaft of
  a large probing shorebird; only the 14 mm bill-tip organ figure is in the read text.'
provenance:
  query: shorebird bill tip probing sediment
  seed: c015
  source: openalex
  worker: c015
  batch: 2
---

# Slender probing shaft, reach equals length

Organism: Limosa lapponica (bar-tailed godwit) and probing Scolopacidae generally (Calidris canutus, Scolopax rusticola).

Structure. A long, narrow, laterally compressed bill shaft that tapers to a rounded tip and is driven deep into soft sediment, with the sensory bill-tip organ sitting at the end of that shaft. The upper bill projects well past the lower one, so the leading jaw does the insertion.

Function. It turns reach into the axis of resource partitioning: the bird takes prey buried below the depth that shorter bills, visual feeders and pecking birds can access, and in godwits the longer-billed females eat deep lugworms while the shorter-billed males take shallow prey. Populations and sexes distribute themselves by prey burying depth relative to bill length, and short-billed birds leave a site when prey bury too deep.

Mechanism. Insertion depth scales directly with shaft length, and the switch between the two search gaits is a fraction of that length: Duijns records males pecking with less than one third of the bill in the sediment and females probing with more than one third. The slender cross-section parts grains with low axial force and leaves a small crater, so the same hole can be re-entered in a coarse sampling grid whose spacing is set by the detection footprint, which Piersma found exceeds the area actually touched. Two counter-moves limit the design: profitable prey (Arenicola marina) retract down their burrows out of reach of even the longest probe, and flats rich in gravel and shell fragments deter probing altogether, acting as a physical refuge.

Scale: organism 14 to 100 mm; proposed brick 60 to 150 mm.

References:
- Beak elongation as key innovation in shorebird adaptive radiation (2025), doi:10.1101/2025.08.24.671984
- The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions of the Brain: Comparisons with Shorebirds (2013), doi:10.1371/journal.pone.0080036
- Holling's Functional Response Model as a Tool to Link the Food-Finding Mechanism of a Probing Shorebird with its Spatial Distribution (1995), doi:10.2307/5652
- Habitat complexity and patch choice: spatiotemporal distribution of foraging shorebirds on intertidal sand flats (2019), doi:10.17615/n6dx-bh57

Notes. Overlap: closest to the existing blk_crevice_wedging_tapered_probe_tip (earthworm) and blk_reciprocating_segmented_insertion_probe (parasitic wasp), and it is the comparative-behaviour companion to blk_beak_gauge_for_media_sizing; what it adds is a length-scaled reach law with a printed depth station at one third of the shaft, plus two documented failure modes (target retreats deeper than reach; coarse grit deflects the probe). Beak elongation as key innovation (Baguette 2025) is the independent evidence that reach itself, not tip detail, opens the niche - multiple origins of elongated beaks, each with its own foraging and transport syndrome. Source gap to flag: Duijns 2014, the origin of the one-third rule and the lugworm retraction result, has no DOI or arXiv id in the hit record, so it cannot be a references entry here (open-access PDF at vliz.be/imisdocs/publications/49/266949.pdf). The 100 mm upper bound of bio_scale_mm is my order-of-magnitude estimate of the inserted shaft of a large probing shorebird; only the 14 mm bill-tip organ figure is in the read text.
