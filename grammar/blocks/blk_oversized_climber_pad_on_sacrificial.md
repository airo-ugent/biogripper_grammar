---
id: blk_oversized_climber_pad_on_sacrificial
name: Oversized climber pad on sacrificial axis
organism: Passiflora discophora (climbing passion flower) tendril tip, with Parthenocissus
  tricuspidata (Boston ivy) adhesive disc as comparison
structure: Branched tendrils end in several small flattened adhesive pads or discs,
  each carried on a long, thin, pre-coiled main axis. The pad's contact area is noticeably
  larger than the load it has to carry, and the coil in the axis is a spring of two
  opposite-handed helices.
function: Anchors the shoot to large-diameter supports and to flat surfaces, holding
  the whole weight of stem, leaf and branchlet for a season and on after the tissue
  dies, at no further physiological cost to the plant.
mechanism: 'Tensile and pull-off tests show failure always starts in the tendril''s
  main axis and the pad-substrate interface never fails, so the pad is deliberately
  oversized to cope with unpredictable substrates and the tether is the calibrated
  weak link. The spring-like axis dissipates a large amount of energy as it straightens,
  and after senescence the same attachment still bears 24% (epoxy), 64% (plywood)
  and 100% (beech bark) of its fresh pull-off force, i.e. substrate roughness dominates
  the durable hold. Printed as a brick: a compliant dome pad on a necked-in, deliberately
  weaker stalk backed by a coil that yields at a set load, so a snagged wiping finger
  releases the surface instead of peeling the pad or tearing the cloth.'
bio_scale_mm:
- 1.2
- 5.0
print_scale_mm:
- 8.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad contact area
  min: 1.2
  max: 100
  unit: mm^2
  note: one mature ivy disc measured ~1.22 mm^2 of attached area; a gripper pad has
    to be an order of magnitude larger or an array to reach tens of newtons
- name: pull-off force per tendril
  min: 0.2
  max: 2
  unit: N
  note: up to 2 N reported for P. discophora; force scales with tendril cross-sectional
    area and with pad area
- name: pad oversizing factor
  min: 1
  max: null
  unit: '-'
  note: the pads are slightly oversized relative to the load path so that the axis,
    not the interface, is the limiting element; the paper gives the rule, not a number
- name: retention after senescence
  min: 24
  max: 100
  unit: '%'
  note: 24% on epoxy, 64% on plywood, 100% on beech bark - roughness-dependent durable
    hold
- name: pads per branched tendril
  min: 1
  max: 6
  unit: '-'
  note: branched tendrils carry multiple pads at their tips, which is the redundancy
    route to a large-diameter or flat support
- name: axis coil turns
  min: 2
  max: 10
  unit: '-'
  note: the spring-like main axis straightens under load and dissipates energy; turn
    count rises with axis length in the printed analogue (Meder 2022)
references:
- doi: 10.1093/jxb/erab456
  arxiv: null
  title: Biomechanics of tendrils and adhesive pads of the climbing passion flower
    Passiflora discophora
  year: 2021
  resolved: true
- doi: 10.1016/j.actbio.2024.10.002
  arxiv: null
  title: 'Natural coil springs: Biomechanics and morphology of the coiled tendrils
    of the climbing passion flower Passiflora discophora'
  year: 2024
  resolved: true
- doi: 10.1038/npre.2008.1513.1
  arxiv: null
  title: Tendril, adhesive disc and super adhesive effect of climbing plant
  year: 2008
  resolved: true
tags:
- adhere
- capture
- conform
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_ivy_adhesive_disc_tendril_pad (pad morphology, same ivy organism)
  and the sacrificial-failure pair blk_autotomy_plane_sacrificial_breakage_zones /
  blk_sacrificial_printed_finger_link. What this card adds is the peer-reviewed load
  data and the design rule from Klimm et al.: pads oversized, axis as the calibrated
  weak link, interface never failing, plus the substrate ranking of durable hold.
  No source in this seed printed a climber pad by FDM or by any other process, so
  both evidence lists are empty and the confidence is for the load-path rule, not
  for a reproduced pad. Doubt: the Deng 2008 Nature Precedings record is non-peer-reviewed
  and appears twice in the hits (.1 and .2) with an identical abstract; its 13.7 N
  for a 1.22 mm^2 disc (~11 MPa) and its 2.8 million x own-weight figure are not credible
  as a stress, so I used only the contact area from it and all force claims come from
  the two Klimm papers. print_scale_mm 8-25 mm is my proposal for a pad on a cobot
  fingertip, not a source figure.'
provenance:
  query: plant tendril coiling mechanics
  seed: b014
  source: openalex
  worker: b014
  batch: 3
---

# Oversized climber pad on sacrificial axis

Organism: Passiflora discophora (climbing passion flower) tendril tip, with Parthenocissus tricuspidata (Boston ivy) adhesive disc as comparison.

Structure. Branched tendrils end in several small flattened adhesive pads or discs, each carried on a long, thin, pre-coiled main axis. The pad's contact area is noticeably larger than the load it has to carry, and the coil in the axis is a spring of two opposite-handed helices.

Function. Anchors the shoot to large-diameter supports and to flat surfaces, holding the whole weight of stem, leaf and branchlet for a season and on after the tissue dies, at no further physiological cost to the plant.

Mechanism. Tensile and pull-off tests show failure always starts in the tendril's main axis and the pad-substrate interface never fails, so the pad is deliberately oversized to cope with unpredictable substrates and the tether is the calibrated weak link. The spring-like axis dissipates a large amount of energy as it straightens, and after senescence the same attachment still bears 24% (epoxy), 64% (plywood) and 100% (beech bark) of its fresh pull-off force, i.e. substrate roughness dominates the durable hold. Printed as a brick: a compliant dome pad on a necked-in, deliberately weaker stalk backed by a coil that yields at a set load, so a snagged wiping finger releases the surface instead of peeling the pad or tearing the cloth.

Scale: organism 1.2 to 5 mm; proposed brick 8 to 25 mm.

References:
- Biomechanics of tendrils and adhesive pads of the climbing passion flower Passiflora discophora (2021), doi:10.1093/jxb/erab456
- Natural coil springs: Biomechanics and morphology of the coiled tendrils of the climbing passion flower Passiflora discophora (2024), doi:10.1016/j.actbio.2024.10.002
- Tendril, adhesive disc and super adhesive effect of climbing plant (2008), doi:10.1038/npre.2008.1513.1

Notes. Overlaps blk_ivy_adhesive_disc_tendril_pad (pad morphology, same ivy organism) and the sacrificial-failure pair blk_autotomy_plane_sacrificial_breakage_zones / blk_sacrificial_printed_finger_link. What this card adds is the peer-reviewed load data and the design rule from Klimm et al.: pads oversized, axis as the calibrated weak link, interface never failing, plus the substrate ranking of durable hold. No source in this seed printed a climber pad by FDM or by any other process, so both evidence lists are empty and the confidence is for the load-path rule, not for a reproduced pad. Doubt: the Deng 2008 Nature Precedings record is non-peer-reviewed and appears twice in the hits (.1 and .2) with an identical abstract; its 13.7 N for a 1.22 mm^2 disc (~11 MPa) and its 2.8 million x own-weight figure are not credible as a stress, so I used only the contact area from it and all force claims come from the two Klimm papers. print_scale_mm 8-25 mm is my proposal for a pad on a cobot fingertip, not a source figure.
