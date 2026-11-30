---
id: blk_transition_metal_doped_insect_cutting
name: Transition-metal-doped insect cutting edge
organism: Hymenoptera (Siricidae, Stephanoidea, Chalcidoidea, Ichneumonoidea, Cynipoidea,
  Megalyroidea, Bethylidae), ovipositor valves and mandible cutting edges
structure: 'X-ray microanalysis of drilling mouthparts and stings shows up to 10%
  wt/wt of either zinc or manganese in the cuticle, concentrated on the surfaces that
  abrade: zinc in the ovipositors of most Siricidae, Stephanoidea and Chalcidoidea,
  manganese in Ichneumonoidea and Cynipoidea, and Megalyroidea unique in the Hymenoptera
  in carrying both, in different locations. The cutting edges of mandibles in species
  that chew out through hard substrate almost invariably carry high zinc, including
  in many species whose ovipositor has no metal at all.'
function: The metals are involved in cuticular hardening and so reduce abrasive wear
  while the animal drills wood, seeds or host tissue; the trade-off is visible across
  ecologies - except for Bethylidae, no metals were detected in the ovipositors or
  stings of species that penetrate soft substrates or make no hole at all.
mechanism: 'Localised hardening rather than a wholly hardened tool: metal ions bind
  into the cuticle''s hardening chemistry so only the wear-bearing band reaches the
  hardness needed against an abrasive substrate, while the rest of the appendage stays
  light, thin and compliant. The ecological contrast (doped edge on boring species,
  no metal at all on soft-substrate species) is the transferable design rule: the
  hard insert is paid for only where contact wear occurs.'
bio_scale_mm:
- 0.5
- 10.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: dopant_wt_pct
  min: 0
  max: 10
  unit: '% wt/wt'
  note: Measured range of zinc or manganese in hymenopteran drilling cuticle (Quicke
    1998, x-ray microanalysis). NOT reproducible in plain TPU/PETG/PLA - it is the
    design ceiling that motivates a localised hard band or a metal/mineral-filled
    filament.
- name: doped_band_fraction
  min: 0.05
  max: 0.4
  unit: fraction
  note: 'PROPOSED: share of the tip''s contact face given rigid material, mirroring
    ''only where the tool wears''. Set by the wear map, not the whole tip.'
- name: edge_band_thickness_mm
  min: 0.8
  max: 2.4
  unit: mm
  note: 'PROPOSED: printable rigid band (PETG or PLA) over a TPU 95A body; thin enough
    to stay inside the wedge profile.'
- name: replaceable_edge
  min: null
  max: null
  unit: '-'
  note: 'NOT REPORTED. Printed counterpart of a sacrificial doped band: a snap-in
    edge strip, so the doped part is the cheap consumable.'
- name: substrate_class_threshold
  min: null
  max: null
  unit: '-'
  note: 'The source''s ecological rule: hard/abrasive substrate -> doped edge; soft
    substrate or no hole-making -> no metal at all. For a cleaning gripper: no rigid
    edge insert for wiping-only tips.'
references:
- doi: 10.1006/zjls.1997.0146
  arxiv: null
  title: Manganese and zinc in the ovipositors and mandibles of hymenopterous insects
  year: 1998
  resolved: true
tags:
- scrape
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: same hard-edge-on-soft-body layout the library carries in tip_nail_scoop
  (nail-backed lip, and blk_replaceable_nail_lip_for_thin_card_scoop, whose replaceability
  this card independently supports from biology) and in pad_plain''s blk_infill_graded_tpu_friction_face.
  What it adds is a material-selection and a de-selection rule: put the wear-resistant
  material only on the contact band, and omit it entirely for soft-substrate duty;
  plus the only hard concentration figure in the seed (up to 10% wt/wt). ABSTRACT
  ONLY - no text_file for this hit; it reports x-ray microanalysis wt/wt survey data
  across families, no hardness numbers, no mandible lengths, so bio_scale_mm 0.5-10
  mm spans egress-chewing mandibles to wood-wasp ovipositors and is my inference,
  not a reported value. FDM EVIDENCE: none. Confidence 0.4 - the metal doping itself
  is not reachable in TPU/PETG/PLA (a metal- or mineral-filled filament is outside
  the brief''s three materials), so only the band layout and the replaceability transfer;
  keep as a design rule if the geometry cards are built, not as a standalone brick.'
provenance:
  query: insect mandible cutting edge wear
  seed: k020
  source: openalex
  worker: k020
  batch: 4
---

# Transition-metal-doped insect cutting edge

Organism: Hymenoptera (Siricidae, Stephanoidea, Chalcidoidea, Ichneumonoidea, Cynipoidea, Megalyroidea, Bethylidae), ovipositor valves and mandible cutting edges.

Structure. X-ray microanalysis of drilling mouthparts and stings shows up to 10% wt/wt of either zinc or manganese in the cuticle, concentrated on the surfaces that abrade: zinc in the ovipositors of most Siricidae, Stephanoidea and Chalcidoidea, manganese in Ichneumonoidea and Cynipoidea, and Megalyroidea unique in the Hymenoptera in carrying both, in different locations. The cutting edges of mandibles in species that chew out through hard substrate almost invariably carry high zinc, including in many species whose ovipositor has no metal at all.

Function. The metals are involved in cuticular hardening and so reduce abrasive wear while the animal drills wood, seeds or host tissue; the trade-off is visible across ecologies - except for Bethylidae, no metals were detected in the ovipositors or stings of species that penetrate soft substrates or make no hole at all.

Mechanism. Localised hardening rather than a wholly hardened tool: metal ions bind into the cuticle's hardening chemistry so only the wear-bearing band reaches the hardness needed against an abrasive substrate, while the rest of the appendage stays light, thin and compliant. The ecological contrast (doped edge on boring species, no metal at all on soft-substrate species) is the transferable design rule: the hard insert is paid for only where contact wear occurs.

Scale: organism 0.5 to 10 mm; proposed brick 10 to 30 mm.

References:
- Manganese and zinc in the ovipositors and mandibles of hymenopterous insects (1998), doi:10.1006/zjls.1997.0146

Notes. OVERLAP: same hard-edge-on-soft-body layout the library carries in tip_nail_scoop (nail-backed lip, and blk_replaceable_nail_lip_for_thin_card_scoop, whose replaceability this card independently supports from biology) and in pad_plain's blk_infill_graded_tpu_friction_face. What it adds is a material-selection and a de-selection rule: put the wear-resistant material only on the contact band, and omit it entirely for soft-substrate duty; plus the only hard concentration figure in the seed (up to 10% wt/wt). ABSTRACT ONLY - no text_file for this hit; it reports x-ray microanalysis wt/wt survey data across families, no hardness numbers, no mandible lengths, so bio_scale_mm 0.5-10 mm spans egress-chewing mandibles to wood-wasp ovipositors and is my inference, not a reported value. FDM EVIDENCE: none. Confidence 0.4 - the metal doping itself is not reachable in TPU/PETG/PLA (a metal- or mineral-filled filament is outside the brief's three materials), so only the band layout and the replaceability transfer; keep as a design rule if the geometry cards are built, not as a standalone brick.
