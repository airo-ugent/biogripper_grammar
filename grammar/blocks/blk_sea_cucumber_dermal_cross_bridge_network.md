---
id: blk_sea_cucumber_dermal_cross_bridge_network
name: Sea cucumber dermal cross-bridge network
organism: Holothuria leucospilota and Stichopus chloronotus (sea cucumbers)
structure: 'Body-wall dermis: collagen fibrils 8-146 nm wide (mode 20-40 nm, mean
  49.8 nm) whose irregular perimeters carry electron-dense arms, embedded at about
  26% of tissue area in a proteoglycan hydrogel. Those arms reach across the ~77 nm
  gap to neighbouring fibrils, up to four per fibril, the longest bridge seen being
  67 nm.'
function: It sets body-wall stiffness over a wide reversible range and then holds
  the chosen state with no muscle work, letting the animal go limp, brace itself,
  or wedge into a crevice and stay. The stiff state is also the low-loss one, so a
  locked wall does not creep under sustained load.
mechanism: Tensilin raises cohesion between fibrils and laterally fuses subfibrils
  (soft to standard); in both transitions the arms cross-bridge fibrils into one continuous
  load-bearing bundle network; standard to stiff additionally bonds the embedding
  matrix as water exudes from it. On the same isolated strip that sequence measured
  39 to 773 to 6194 kPa stiffness while fractional energy dissipation fell 67.5 to
  43 to 6.4%. Repetitive strain aligns the fibrils with the strain axis, so the direction
  in which the network locks is set by how it was loaded.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: rod (fibril analogue) area fraction
  min: 19
  max: 34
  unit: '%'
  note: 'source: fibril cross-sections occupy 26.5 +/- 7.1% of the dermal field; sets
    how open the printed lattice can be'
- name: rod spacing / rod diameter
  min: 0.5
  max: 2.6
  unit: ratio
  note: 'source: 76.8 +/- 54.9 nm spacing on 49.8 +/- 24.9 nm fibrils; below ~1 the
    rods touch and the bridge mechanism is lost'
- name: cross-bridges per rod
  min: 0.5
  max: 4
  unit: count
  note: 'source: mean 0.46 +/- 0.19 bridges per fibril, maximum observed 4; the main
    stiffness knob for the print'
- name: bridge length / rod diameter
  min: 0.5
  max: 1.4
  unit: ratio
  note: 'source: longest bridge 67 nm against mean fibril 49.8 nm'
- name: stiffness span within one part
  min: 1
  max: 160
  unit: x
  note: 'source: 39/773/6194 kPa in animal 1 (20x down, 8x up vs standard); animal
    2 gave only 4x up, so 4-8x is the realistic target for a printed brick'
- name: fractional energy dissipation target
  min: 6.4
  max: 67.5
  unit: '%'
  note: 'source: soft 67.5%, standard 43%, stiff 6.4%; a locked brick should sit near
    the low end'
- name: strain that wrecks the soft state
  min: 10
  max: 10
  unit: '%'
  note: 'source: the soft state shows stress softening above 10% strain; treat as
    a template ceiling for the unlocked skin'
- name: brick wall thickness
  min: 1
  max: 5
  unit: mm
  note: scaled from the 0.5 x 1 x 5 mm dermal strip that was mechanically tested;
    chosen as fingertip-pad skin thickness
references:
- doi: 10.1371/journal.pone.0155673
  arxiv: null
  title: Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective
    Tissue of Sea Cucumbers
  year: 2016
  resolved: true
- doi: 10.3390/md21030140
  arxiv: null
  title: Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners
    in Catch Connective Tissue of Echinoderms
  year: 2023
  resolved: true
- doi: 10.3390/encyclopedia5040185
  arxiv: null
  title: 'Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms'
  year: 2025
  resolved: true
- doi: 10.1016/j.jmbbm.2016.07.035
  arxiv: null
  title: Deformation and fracture of echinoderm collagen networks
  year: 2016
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'No source printed anything, so both evidence lists are empty (the fetched
  texts never mention printing; Wilkie 2025 promises an applications/biomimetic-materials
  section but the hits file truncates it at ~20k characters, before it). What a print
  CAN copy is the geometry (rod lattice + bridges at 19-34% area fraction, bridge
  density graded zone to zone in one TPU part) and the three-state stiffness/damping
  signature; the biochemical switch itself (tensilin, NSF, softenin, K+ and Ca2+ ions,
  water exudation) is not FDM reproducible, which caps confidence at 0.5. Two honest
  stand-ins for the switch: multi-zone geometry (soft pad at the tip, bridged stiff
  wall at the base) or heat-set locking of PETG. Overlaps: ''jamming_string'' reaches
  the same zero-power held state by granular jamming and ''ratchet'' by a tendon latch;
  the nearest tip bricks ''pad_plain'' and ''pad_bristle'' carry no stiffness switch.
  Ovaska 2016 (abstract only) is the design caution: network disorder gives large
  specimen-to-specimen scatter and ends in brittle fracture, so a template must specify
  bridge density rather than rely on random placement. print_scale_mm 20-60 mm is
  my choice for a fingertip pad on the RM49/DXL tip family, not a printed precedent;
  bio_scale 0.5-5 mm is the tested strip.'
provenance:
  query: echinoderm catch connective tissue mechanics
  seed: s017
  source: openalex
  worker: s017
  batch: 1
---

# Sea cucumber dermal cross-bridge network

Organism: Holothuria leucospilota and Stichopus chloronotus (sea cucumbers).

Structure. Body-wall dermis: collagen fibrils 8-146 nm wide (mode 20-40 nm, mean 49.8 nm) whose irregular perimeters carry electron-dense arms, embedded at about 26% of tissue area in a proteoglycan hydrogel. Those arms reach across the ~77 nm gap to neighbouring fibrils, up to four per fibril, the longest bridge seen being 67 nm.

Function. It sets body-wall stiffness over a wide reversible range and then holds the chosen state with no muscle work, letting the animal go limp, brace itself, or wedge into a crevice and stay. The stiff state is also the low-loss one, so a locked wall does not creep under sustained load.

Mechanism. Tensilin raises cohesion between fibrils and laterally fuses subfibrils (soft to standard); in both transitions the arms cross-bridge fibrils into one continuous load-bearing bundle network; standard to stiff additionally bonds the embedding matrix as water exudes from it. On the same isolated strip that sequence measured 39 to 773 to 6194 kPa stiffness while fractional energy dissipation fell 67.5 to 43 to 6.4%. Repetitive strain aligns the fibrils with the strain axis, so the direction in which the network locks is set by how it was loaded.

Scale: organism 0.5 to 5 mm; proposed brick 20 to 60 mm.

References:
- Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective Tissue of Sea Cucumbers (2016), doi:10.1371/journal.pone.0155673
- Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners in Catch Connective Tissue of Echinoderms (2023), doi:10.3390/md21030140
- Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms (2025), doi:10.3390/encyclopedia5040185
- Deformation and fracture of echinoderm collagen networks (2016), doi:10.1016/j.jmbbm.2016.07.035

Notes. No source printed anything, so both evidence lists are empty (the fetched texts never mention printing; Wilkie 2025 promises an applications/biomimetic-materials section but the hits file truncates it at ~20k characters, before it). What a print CAN copy is the geometry (rod lattice + bridges at 19-34% area fraction, bridge density graded zone to zone in one TPU part) and the three-state stiffness/damping signature; the biochemical switch itself (tensilin, NSF, softenin, K+ and Ca2+ ions, water exudation) is not FDM reproducible, which caps confidence at 0.5. Two honest stand-ins for the switch: multi-zone geometry (soft pad at the tip, bridged stiff wall at the base) or heat-set locking of PETG. Overlaps: 'jamming_string' reaches the same zero-power held state by granular jamming and 'ratchet' by a tendon latch; the nearest tip bricks 'pad_plain' and 'pad_bristle' carry no stiffness switch. Ovaska 2016 (abstract only) is the design caution: network disorder gives large specimen-to-specimen scatter and ends in brittle fracture, so a template must specify bridge density rather than rely on random placement. print_scale_mm 20-60 mm is my choice for a fingertip pad on the RM49/DXL tip family, not a printed precedent; bio_scale 0.5-5 mm is the tested strip.
