---
id: blk_humidity_switchable_wet_surface_adhesion
name: Humidity-switchable wet-surface adhesion
organism: Gekko gecko (tokay gecko), Gekkonidae, on wetted substrates
structure: Setal beta-keratin that takes up water and softens, ending in flat spatulae
  that can hold one or two molecular layers of water against a wetted wall.
function: 'Keeps the animal attached in rain and on wet low-energy surfaces: it clung
  harder to wet PTFE, 8.0 ± 1.09 N, than to dry PTFE, 1.6 ± 0.66 N, while a wet hydrophilic
  surface cost most of the force, 5.4 ± 1.33 N against 17.1 ± 3.93 N dry.'
mechanism: 'Two channels act together: capillary menisci dominate adhesion on hydrophilic
  substrates and moisture softening of the fibril material dominates on hydrophobic
  ones by raising real contact area, so relative humidity and temperature both move
  performance, with softening clearest at 32 °C and about 70 per cent RH and adhesion
  high across the humidity range at 12 °C. Adhesion energy tracks (1 + cos theta)
  of the substrate water contact angle and only above 60 deg, i.e. for hydrophobic
  surfaces. Water is thus either a plasticiser or a meniscus bridge, and the wettability
  of the counterface decides which.'
bio_scale_mm:
- 0.11
- 20.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: relative humidity
  min: 30
  max: 90
  unit: per cent
  note: adhesion rises with RH; the softening regime is reported near 70 per cent
    RH at 32 °C (Mitchell et al. 2020)
- name: temperature
  min: 12
  max: 32
  unit: degC
  note: the two test temperatures in Mitchell et al. 2020
- name: substrate water contact angle
  min: 60
  max: 120
  unit: deg
  note: the (1 + cos theta) adhesion law applies only above 60 deg, i.e. hydrophobic
    walls (Autumn 2002)
- name: wet-to-dry shear adhesion ratio
  min: 0.32
  max: 5.0
  unit: ratio
  note: 5.4 N wet against 17.1 N dry on hydrophilic, and 8.0 N wet against 1.6 N dry
    on PTFE; whole-animal forces
- name: fibril complex modulus
  min: 1000
  max: 4000
  unit: MPa
  note: beta-keratin modulus reported as humidity dependent over this range; the softening
    channel is what a printed filament has to imitate
- name: water film thickness
  min: null
  max: null
  unit: nm
  note: measured gap between spatula and substrate is one to two water monolayers;
    no metric number survives in the captured text
- name: fibril diameter
  min: 0.4
  max: 1.5
  unit: mm
  note: 'printed knob: thinner fibrils gain more from any moisture-induced softening'
- name: drainage gap between pads
  min: 1.0
  max: 6.0
  unit: mm
  note: 'my proposal, not a source value: spaced strips so a wet wall can break the
    meniscus instead of the whole pad floating'
references:
- doi: 10.1038/s41598-020-76484-6
  arxiv: null
  title: The effect of substrate wettability and modulus on gecko and gecko-inspired
    synthetic adhesion in variable temperature and humidity
  year: 2020
  resolved: true
- doi: 10.1073/pnas.1219317110
  arxiv: null
  title: Surface wettability plays a significant role in gecko adhesion underwater
  year: 2013
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
- doi: 10.1093/icb/42.6.1081
  arxiv: null
  title: Mechanisms of Adhesion in Geckos
  year: 2002
  resolved: true
tags:
- adhere
- wipe
- conform
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'Overlaps blk_tree_frog_wet_capillary_toe_pad, blk_primate_friction_ridge_moisture_pad,
  blk_fingerprint_ridge_moisture_softened_skin and blk_wet_softened_wear_resistant_cuticle_skin;
  distinct in that the switch here is driven by the counterface''s wettability, not
  by the pad''s own moisture. Practical read for a wet wiping gripper: fibrillar dry
  adhesion is strongest on wet hydrophobic surfaces (PTFE-like, non-stick, greasy
  plastic) and weakest on wet hydrophilic ones (glass, glazed tile), where it loses
  most of its force, so choose the pad texture per surface instead of expecting one
  brick to hold. Two printed-parameter entries are marked as mine (drainage gap) or
  as an inference from whole-animal forces (the wet-to-dry ratio bracket is a span
  of reported cases, not a template range). No source in this seed printed anything
  by filament, and none printed this mechanism at all, hence the empty print-evidence
  lists and confidence 0.3.'
provenance:
  query: gecko setae directional adhesion mechanics
  seed: g017
  source: openalex
  worker: g017
  batch: 3
---

# Humidity-switchable wet-surface adhesion

Organism: Gekko gecko (tokay gecko), Gekkonidae, on wetted substrates.

Structure. Setal beta-keratin that takes up water and softens, ending in flat spatulae that can hold one or two molecular layers of water against a wetted wall.

Function. Keeps the animal attached in rain and on wet low-energy surfaces: it clung harder to wet PTFE, 8.0 ± 1.09 N, than to dry PTFE, 1.6 ± 0.66 N, while a wet hydrophilic surface cost most of the force, 5.4 ± 1.33 N against 17.1 ± 3.93 N dry.

Mechanism. Two channels act together: capillary menisci dominate adhesion on hydrophilic substrates and moisture softening of the fibril material dominates on hydrophobic ones by raising real contact area, so relative humidity and temperature both move performance, with softening clearest at 32 °C and about 70 per cent RH and adhesion high across the humidity range at 12 °C. Adhesion energy tracks (1 + cos theta) of the substrate water contact angle and only above 60 deg, i.e. for hydrophobic surfaces. Water is thus either a plasticiser or a meniscus bridge, and the wettability of the counterface decides which.

Scale: organism 0.11 to 20 mm; proposed brick 25 to 80 mm.

References:
- The effect of substrate wettability and modulus on gecko and gecko-inspired synthetic adhesion in variable temperature and humidity (2020), doi:10.1038/s41598-020-76484-6
- Surface wettability plays a significant role in gecko adhesion underwater (2013), doi:10.1073/pnas.1219317110
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5
- Mechanisms of Adhesion in Geckos (2002), doi:10.1093/icb/42.6.1081

Notes. Overlaps blk_tree_frog_wet_capillary_toe_pad, blk_primate_friction_ridge_moisture_pad, blk_fingerprint_ridge_moisture_softened_skin and blk_wet_softened_wear_resistant_cuticle_skin; distinct in that the switch here is driven by the counterface's wettability, not by the pad's own moisture. Practical read for a wet wiping gripper: fibrillar dry adhesion is strongest on wet hydrophobic surfaces (PTFE-like, non-stick, greasy plastic) and weakest on wet hydrophilic ones (glass, glazed tile), where it loses most of its force, so choose the pad texture per surface instead of expecting one brick to hold. Two printed-parameter entries are marked as mine (drainage gap) or as an inference from whole-animal forces (the wet-to-dry ratio bracket is a span of reported cases, not a template range). No source in this seed printed anything by filament, and none printed this mechanism at all, hence the empty print-evidence lists and confidence 0.3.
