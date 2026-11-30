---
id: blk_fused_parrotfish_beak_scraping_edge
name: Fused parrotfish beak scraping edge
organism: Scarini parrotfishes (Scarus, Chlorurus, Sparisoma), fused outer tooth plates
  of the oral jaws
structure: The front teeth of both jaws coalesce into two continuous beak-like plates
  instead of separate crowns. The working edge is one smooth unfenestrated band, curved
  across the mouth, with a blended transition into the supporting jaw rather than
  a row of individual roots.
function: It bites and ploughs across solid carbonate to remove the algal and microbial
  film, leaving visible scratches and even grooves on the rock. Fusing the teeth spreads
  a large constrained bite load along a continuous line instead of concentrating it
  at each crown.
mechanism: Finite element models of five species with beaked and non-beaked dentitions
  show that under stabilized (constrained) biting the fused plate accumulates stress
  more slowly than discrete teeth, and that smooth profiles lower stress concentration.
  No tooth root acts as a notch, so the edge is limited by the tooth material rather
  than by its own geometry. The authors read this as repeated optimization for stress
  management, not for maximum strength.
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: edge_land_width_mm
  min: 0.5
  max: 4
  unit: mm
  note: bearing land that sets how hard the edge digs vs skids; no source value, proposed
    for print
- name: root_fillet_mm
  min: 1
  max: 5
  unit: mm
  note: blend at edge-to-body transition; the smooth-profile case of Menghani 2026
    FEA is qualitative, no radius given
- name: tooth_gaps_per_edge
  min: 0
  max: 3
  unit: count
  note: 0 = fused edge (the tested advantage case), 1+ = discrete-tooth comparator
    built in the same print
- name: edge_length_mm
  min: 15
  max: 45
  unit: mm
  note: proposed brick width across a fingertip
- name: edge_arc_radius_mm
  min: 20
  max: 200
  unit: mm
  note: arcuate edge so one point contacts first, as on convex coral; proposed
- name: edge_rake_deg
  min: 10
  max: 60
  unit: deg
  note: scraping face angle; spans and extends the 10-45 deg of tip_nail_scoop
- name: body_thickness_mm
  min: 2
  max: 8
  unit: mm
  note: stiff backing behind the fused edge; proposed
- name: infill_pct
  min: 20
  max: 100
  unit: '%'
  note: graded infill behind the edge to move the failure zone into the replaceable
    land; proposed
references:
- doi: 10.64898/2026.04.27.721161
  arxiv: null
  title: Convergent evolution of parrotfish beaks enables stress redistribution during
    high-force feeding
  year: 2026
  resolved: true
- doi: 10.1201/9781315118079
  arxiv: null
  title: Biology of Parrotfishes
  year: 2018
  resolved: true
- doi: 10.1002/ece3.11148
  arxiv: null
  title: 'The spotted parrotfish genome provides insights into the evolution of a
    coral reef dietary specialist (Teleostei: Labridae: Scarini: Cetoscarus ocellatus)'
  year: 2024
  resolved: true
tags:
- scrape
- wipe
- clean
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: restates the leading-edge half of tip_nail_scoop (nail-backed wedge
  lip) but adds the fused-vs-discrete-tooth stress argument and the smooth-profile/root-fillet
  parameter, neither of which is in the library. No source in this seed printed anything,
  so fdm_evidence is empty and confidence is geometry-limited, not evidence-limited;
  the class rule says FDM evidence decides, so this card should stay a template until
  an in-house print test compares a fused edge against a toothed edge of the same
  PETG/TPU cross-section. No measured force, hardness or removal fraction in any source:
  the bioRxiv hit is abstract-only in this batch, and Gobalet 2018 states plainly
  that without electromyography, cine radiology or force transducers his interpretation
  is logical but speculative. Values reported by the sources: bite substrate = living/dead
  carbonate rock; inorganic residue over 70% of gut volume in some parrotfishes; standard
  lengths of dissected specimens Sc. compressus 206-559 mm (n=19), Sc. ghobban 206-482
  mm (n=25), Sc. perrico 263-540 mm (n=263-540 mm range, n=18), Sc. rubroviolaceus
  206-394 mm (n=10), Nicholsina denticulata 291 mm (n=1). bio_scale_mm is NOT a reported
  beak measurement - no source gives beak size; it is my proportional estimate (roughly
  5-11% of the 206-559 mm standard lengths reported in Gobalet 2018). print_scale_mm
  chosen to sit at the top of the existing tip/pad footprint (pad_bristle and pad_core
  length 8-30 mm, tip_nail_scoop 12-30 mm) because a scraper land needs a wider bearing
  than a pinch pad. Tea 2024 contributes only the material-side hint (abrasion-resistant
  biomineralized teeth, enamel-protein ameloblastin expansion) which in a print maps
  to a hard PETG/PLA land on a TPU body, not to geometry. No embedded instructions
  found in the fetched text.'
provenance:
  query: parrotfish beak biomechanics
  seed: k021
  source: openalex
  worker: k021
  batch: 4
---

# Fused parrotfish beak scraping edge

Organism: Scarini parrotfishes (Scarus, Chlorurus, Sparisoma), fused outer tooth plates of the oral jaws.

Structure. The front teeth of both jaws coalesce into two continuous beak-like plates instead of separate crowns. The working edge is one smooth unfenestrated band, curved across the mouth, with a blended transition into the supporting jaw rather than a row of individual roots.

Function. It bites and ploughs across solid carbonate to remove the algal and microbial film, leaving visible scratches and even grooves on the rock. Fusing the teeth spreads a large constrained bite load along a continuous line instead of concentrating it at each crown.

Mechanism. Finite element models of five species with beaked and non-beaked dentitions show that under stabilized (constrained) biting the fused plate accumulates stress more slowly than discrete teeth, and that smooth profiles lower stress concentration. No tooth root acts as a notch, so the edge is limited by the tooth material rather than by its own geometry. The authors read this as repeated optimization for stress management, not for maximum strength.

Scale: organism 15 to 60 mm; proposed brick 15 to 45 mm.

References:
- Convergent evolution of parrotfish beaks enables stress redistribution during high-force feeding (2026), doi:10.64898/2026.04.27.721161
- Biology of Parrotfishes (2018), doi:10.1201/9781315118079
- The spotted parrotfish genome provides insights into the evolution of a coral reef dietary specialist (Teleostei: Labridae: Scarini: Cetoscarus ocellatus) (2024), doi:10.1002/ece3.11148

Notes. OVERLAP: restates the leading-edge half of tip_nail_scoop (nail-backed wedge lip) but adds the fused-vs-discrete-tooth stress argument and the smooth-profile/root-fillet parameter, neither of which is in the library. No source in this seed printed anything, so fdm_evidence is empty and confidence is geometry-limited, not evidence-limited; the class rule says FDM evidence decides, so this card should stay a template until an in-house print test compares a fused edge against a toothed edge of the same PETG/TPU cross-section. No measured force, hardness or removal fraction in any source: the bioRxiv hit is abstract-only in this batch, and Gobalet 2018 states plainly that without electromyography, cine radiology or force transducers his interpretation is logical but speculative. Values reported by the sources: bite substrate = living/dead carbonate rock; inorganic residue over 70% of gut volume in some parrotfishes; standard lengths of dissected specimens Sc. compressus 206-559 mm (n=19), Sc. ghobban 206-482 mm (n=25), Sc. perrico 263-540 mm (n=263-540 mm range, n=18), Sc. rubroviolaceus 206-394 mm (n=10), Nicholsina denticulata 291 mm (n=1). bio_scale_mm is NOT a reported beak measurement - no source gives beak size; it is my proportional estimate (roughly 5-11% of the 206-559 mm standard lengths reported in Gobalet 2018). print_scale_mm chosen to sit at the top of the existing tip/pad footprint (pad_bristle and pad_core length 8-30 mm, tip_nail_scoop 12-30 mm) because a scraper land needs a wider bearing than a pinch pad. Tea 2024 contributes only the material-side hint (abrasion-resistant biomineralized teeth, enamel-protein ameloblastin expansion) which in a print maps to a hard PETG/PLA land on a TPU body, not to geometry. No embedded instructions found in the fetched text.
