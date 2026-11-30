---
id: blk_locust_scissor_like_self_sharpening
name: Locust scissor-like self-sharpening mandible pair
organism: Schistocerca gregaria (desert locust), paired mandibles
structure: Digger-shovel-shaped mouthparts of purely polymeric cuticle, each carrying
  well-defined zinc-enriched bands along the cutting edge, imaged and quantified by
  dual-energy X-ray tomography. The Zn-enriched regions on the two mandibles occupy
  complementary positions rather than facing each other.
function: The locust feeds on softer, sheet-like food. Because the two mandibles shear
  past one another as they close, each edge trims the other the way scissor blades
  do, so the mouthparts sharpen themselves during feeding rather than only wearing
  down.
mechanism: 'Scissor action instead of carving-knife action: zinc raises stiffness,
  hardness and wear resistance locally at each keel, so the harder band rides against
  the softer region behind the opposing keel and material comes off the wrong side
  of the angle, restoring the edge. Comparison with mineralised rodent incisors shows
  fundamental design differences tied to the substrate - shearing scissors for sheet-like
  material, a single hard blade for hard bulk - so the paired geometry is chosen by
  what is being cut, not by a search for the sharpest possible edge.'
bio_scale_mm:
- 2.0
- 6.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: hard_band_zn_wt_pct
  min: 1
  max: 10
  unit: '% wt/wt'
  note: 'From the companion survey (Quicke 1998): up to 10% wt/wt zinc or manganese
    in hymenopteran drilling cuticle. The locust study quantified Zn in its edge regions
    by dual-energy tomography but the abstract gives no concentration.'
- name: blade_pass_gap_mm
  min: 0.1
  max: 0.4
  unit: mm
  note: 'PROPOSED: clearance that lets two printed blades slide past each other without
    jamming on layer lines; FDM tolerance is what sets this, the biology does not
    report it.'
- name: shear_overlap_length_mm
  min: 5
  max: 20
  unit: mm
  note: 'PROPOSED: length over which the two counter-edges actually rub, i.e. the
    self-sharpening stroke.'
- name: counter_edge_radius_mm
  min: 0.2
  max: 0.6
  unit: mm
  note: 'PROPOSED: the anvil edge, deliberately softer/sacrificial so it wears and
    the keel does not.'
- name: blade_offset_deg
  min: 5
  max: 25
  unit: deg
  note: 'PROPOSED: misalignment between the two flanks that makes the pair shear rather
    than pinch.'
references:
- doi: 10.1098/rsfs.2023.0069
  arxiv: null
  title: Desert locusts ( Schistocerca gregaria ) feed with self-sharpening, scissor-like
    mandibles
  year: 2024
  resolved: true
- doi: 10.1006/zjls.1997.0146
  arxiv: null
  title: Manganese and zinc in the ovipositors and mandibles of hymenopterous insects
  year: 1998
  resolved: true
tags:
- scrape
- clean
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: no existing brick is a two-blade self-trimming pair; nearest relatives
  are tip_nail_scoop (hard-backed soft lip against a counter-finger, incl. blk_sheet_insert_edge_with_flattening_counter_finger)
  and tip_bistable for the paired-jaw driving. This card contributes the layout rule
  (put the hard material on complementary bands, not on both keels) and a substrate
  rule: scissor pair for films, cloth and plastic wrap; single wedge for crust and
  bulk deposit. Printed brick idea: two wedge tips mounted on the two jaws of the
  same host gripper, one in PETG/PLA, one in TPU, so each closing stroke re-trims
  the other; capture/grasp tag because the same pair nips a limp film edge. ABSTRACT
  ONLY - this source has no text_file in my hits, so no Zn concentration, mandible
  length, or cutting angle is available; bio_scale_mm 2-6 mm is my inference for an
  adult locust mandible and is NOT reported. FDM EVIDENCE: none. Confidence capped
  at 0.45 because the trim rate depends on a print-to-print hardness difference small
  enough that printed layer anisotropy may dominate, and because a 0.2-0.6 mm edge
  radius means the pair stays well away from the biological cutting regime; the durable
  value is the paired-maintenance idea, not the sharpness.'
provenance:
  query: insect mandible cutting edge wear
  seed: k020
  source: openalex
  worker: k020
  batch: 4
---

# Locust scissor-like self-sharpening mandible pair

Organism: Schistocerca gregaria (desert locust), paired mandibles.

Structure. Digger-shovel-shaped mouthparts of purely polymeric cuticle, each carrying well-defined zinc-enriched bands along the cutting edge, imaged and quantified by dual-energy X-ray tomography. The Zn-enriched regions on the two mandibles occupy complementary positions rather than facing each other.

Function. The locust feeds on softer, sheet-like food. Because the two mandibles shear past one another as they close, each edge trims the other the way scissor blades do, so the mouthparts sharpen themselves during feeding rather than only wearing down.

Mechanism. Scissor action instead of carving-knife action: zinc raises stiffness, hardness and wear resistance locally at each keel, so the harder band rides against the softer region behind the opposing keel and material comes off the wrong side of the angle, restoring the edge. Comparison with mineralised rodent incisors shows fundamental design differences tied to the substrate - shearing scissors for sheet-like material, a single hard blade for hard bulk - so the paired geometry is chosen by what is being cut, not by a search for the sharpest possible edge.

Scale: organism 2 to 6 mm; proposed brick 20 to 60 mm.

References:
- Desert locusts ( Schistocerca gregaria ) feed with self-sharpening, scissor-like mandibles (2024), doi:10.1098/rsfs.2023.0069
- Manganese and zinc in the ovipositors and mandibles of hymenopterous insects (1998), doi:10.1006/zjls.1997.0146

Notes. OVERLAP: no existing brick is a two-blade self-trimming pair; nearest relatives are tip_nail_scoop (hard-backed soft lip against a counter-finger, incl. blk_sheet_insert_edge_with_flattening_counter_finger) and tip_bistable for the paired-jaw driving. This card contributes the layout rule (put the hard material on complementary bands, not on both keels) and a substrate rule: scissor pair for films, cloth and plastic wrap; single wedge for crust and bulk deposit. Printed brick idea: two wedge tips mounted on the two jaws of the same host gripper, one in PETG/PLA, one in TPU, so each closing stroke re-trims the other; capture/grasp tag because the same pair nips a limp film edge. ABSTRACT ONLY - this source has no text_file in my hits, so no Zn concentration, mandible length, or cutting angle is available; bio_scale_mm 2-6 mm is my inference for an adult locust mandible and is NOT reported. FDM EVIDENCE: none. Confidence capped at 0.45 because the trim rate depends on a print-to-print hardness difference small enough that printed layer anisotropy may dominate, and because a 0.2-0.6 mm edge radius means the pair stays well away from the biological cutting regime; the durable value is the paired-maintenance idea, not the sharpness.
