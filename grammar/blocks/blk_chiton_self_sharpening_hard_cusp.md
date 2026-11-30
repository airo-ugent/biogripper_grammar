---
id: blk_chiton_self_sharpening_hard_cusp
name: Chiton self-sharpening hard-cusp scraping tooth
organism: 'Polyplacophora (chitons: Lepidochitona cinerea, Chiton articulatus, Cryptochiton
  stelleri), dominant lateral tooth (lateral tooth II) cusp and stylus'
structure: 'The largest tooth of a seven-tooth docogloss row: a paw-like cusp with
  three denticles capped by an iron-mineralised shell, sitting on a tougher pale chitinous
  stylus and basis. The colour and phase change from cap to stylus is abrupt, not
  gradual, and is called the junction zone; through the cap the phases run magnetite
  at the leading edge, then magnetite lamellae, goethite, lepidocrocite and hydroxyapatite
  toward the trailing edge, around a softer phosphate- and chitin-rich core.'
function: 'Loosens hard crustose algae and biofilm from rock while grazing, and keeps
  working: it resists abrasion and impact against ridges and sand grains yet stays
  sharp over its service life.'
mechanism: The phases wear at different rates from leading to trailing edge, so the
  softer material behind the edge is removed first and the hard leading edge is continually
  re-exposed - a self-sharpening gradient rather than a coating. Bending is pushed
  into the compliant stylus below the junction zone, which protects the sharp cap
  profile; when the tooth dries out it stiffens and fails exactly at that junction.
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cusp_denticles
  min: 1
  max: 3
  unit: count
  note: L. cinerea lateral tooth II cusp is paw-like with three denticles; central
    and marginal teeth carry a spoon-like cusp
- name: leading_edge_wedge_deg
  min: 10
  max: 45
  unit: deg
  note: proposed for FDM; matches the wedge range already carried by tip_nail_scoop
- name: hard_cap_thickness_mm
  min: 0.6
  max: 1.5
  unit: mm
  note: proposed; printable as dense outer walls or a second filament, not as a mineral
    phase
- name: edge_radius_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed floor for a 0.4 mm nozzle; the biological leading edge is nanoparticle-aligned
    magnetite
- name: stylus_height_mm
  min: 3
  max: 8
  unit: mm
  note: proposed compliant backing behind the hard cap, i.e. the printed junction
    zone
- name: gradient_transition_length_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed span over which infill density or durometer should ramp; the animal's
    own ratio is only about 1.4, see notes
- name: trailing_relief_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed recess behind the edge so the softer trailing phase wears first and
    re-exposes the lip
- name: protrusion_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: proposed bite depth of the lip past the fingertip body, aligned with tip_nail_scoop
    protrusion range
references:
- doi: 10.1002/adfm.202401658
  arxiv: null
  title: The Multiphasic Teeth of Chiton Articulatus, an Abrasion‐Resistant and Self‐Sharpening
    Tool for Hard Algae Collection
  year: 2024
  resolved: true
- doi: 10.1186/s12983-022-00465-w
  arxiv: null
  title: Ontogeny of the elemental composition and the biomechanics of radular teeth
    in the chiton Lepidochitona cinerea
  year: 2022
  resolved: true
- doi: 10.21203/rs.3.rs-1299698/v1
  arxiv: null
  title: Ontogeny of the elemental composition and the biomechanics of radular teeth
    in the chiton Lepidochitona cinerea
  year: 2022
  resolved: true
- doi: 10.21203/rs.3.rs-2269042/v1
  arxiv: null
  title: Coping with abrasion and structural failure – diverging composition of radular
    teeth in two Porifera-consuming nudibranch species (Mollusca, Gastropoda)
  year: 2022
  resolved: true
tags:
- scrape
- clean
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'MEASURED: L. cinerea nanoindentation Young''s modulus 11.15 +/- 7.36 GPa native
  vs 7.80 +/- 5.90 GPa after EDTA decalcification; hardness 1.40 +/- 0.95 GPa native
  vs 1.05 +/- 0.80 GPa treated; Ca 1.53% -> 0.05% after treatment while Fe stayed
  ~1.96-2.16%, so iron carries the wear resistance and calcium the stiffness. Breaking
  force 133.33 +/- 168.70 mN dry (n=880) vs 513.81 +/- 461.61 mN wet (n=421); breaking
  stress 379.27 +/- 242.88 MPa dry vs 1119.80 +/- 687.50 MPa wet (n=308); by group,
  force native dry 167.58, treated dry 97.98, native wet 452.43, treated wet 581.63
  mN, stress native dry 258.35, treated dry 504.51, native wet 852.96, treated wet
  1390.13 MPa. Failure modes: dry lateral teeth II always failed at the junction zone,
  dry marginal teeth always at the basis, dry central and lateral I teeth were crushed,
  wet teeth bent instead of failing. C. articulatus (abstract): leading-edge aligned
  magnetite nanoparticles over magnetite lamellae, then goethite, lepidocrocite, hydroxyapatite
  near the trailing edge, a hardness gradation with tough interfaces giving abrasion
  resistance plus self-sharpening. Two nudibranchs eating sponges showed similar tooth
  shapes and mechanical properties but different composition, high Si in Felimare
  picta and high Ca in Doris pseudoargus, with the difference most prominent between
  leading and trailing edge - i.e. the same asymmetric-edge trick in an almost unmineralised
  tooth. A thesis abstract (Qianqian Wang, 2012, ''High Performance Abrasion-Resistant
  Materials: Lessons from Nature'', eScholarship) reports Cryptochiton stelleri teeth
  at 12.5 GPa hardness and 125 GPa modulus, a magnetite hard shell around an iron-phosphate
  soft core, alpha-chitin in the matrix and a hardness/modulus gradient from leading
  to trailing edge; it lists no DOI or arXiv id so it could not be entered under references.
  DESIGN CAUTION: the biological cusp-to-stylus modulus contrast is only about 1.4:1,
  whereas PLA or PETG against TPU 95A is roughly two orders of magnitude, so an abrupt
  printed junction will concentrate stress where the animal''s does not - print a
  graded transition (infill ramp or two-nozzle) over 0.8-3 mm rather than a hard step.
  PRINT GATE: no source printed this by any process; fdm_evidence and other_print_evidence
  are both empty, so this card is a pure biological mechanism for the class and FDM
  testing decides it. OVERLAP: restates part of tip_nail_scoop (hard leading edge
  backed by a softer tip, its own wedge_deg 10-45 and protrusion 0.5-6 ranges are
  reused here) and adds a wear-gradient/self-sharpening argument plus the measured
  dry-versus-wet failure numbers that brick lacks. bio_scale_mm is set from the reported
  scale bars (teeth and elemental maps 100 um, whole embedded radula 250 um, animal
  habitus 5 mm); the paper gives no explicit radular width for L. cinerea. No embedded
  instructions in the fetched texts.'
provenance:
  query: molluscan radula scraping mechanics
  seed: k018
  source: openalex
  worker: k018
  batch: 4
---

# Chiton self-sharpening hard-cusp scraping tooth

Organism: Polyplacophora (chitons: Lepidochitona cinerea, Chiton articulatus, Cryptochiton stelleri), dominant lateral tooth (lateral tooth II) cusp and stylus.

Structure. The largest tooth of a seven-tooth docogloss row: a paw-like cusp with three denticles capped by an iron-mineralised shell, sitting on a tougher pale chitinous stylus and basis. The colour and phase change from cap to stylus is abrupt, not gradual, and is called the junction zone; through the cap the phases run magnetite at the leading edge, then magnetite lamellae, goethite, lepidocrocite and hydroxyapatite toward the trailing edge, around a softer phosphate- and chitin-rich core.

Function. Loosens hard crustose algae and biofilm from rock while grazing, and keeps working: it resists abrasion and impact against ridges and sand grains yet stays sharp over its service life.

Mechanism. The phases wear at different rates from leading to trailing edge, so the softer material behind the edge is removed first and the hard leading edge is continually re-exposed - a self-sharpening gradient rather than a coating. Bending is pushed into the compliant stylus below the junction zone, which protects the sharp cap profile; when the tooth dries out it stiffens and fails exactly at that junction.

Scale: organism 0.1 to 1 mm; proposed brick 12 to 30 mm.

References:
- The Multiphasic Teeth of Chiton Articulatus, an Abrasion‐Resistant and Self‐Sharpening Tool for Hard Algae Collection (2024), doi:10.1002/adfm.202401658
- Ontogeny of the elemental composition and the biomechanics of radular teeth in the chiton Lepidochitona cinerea (2022), doi:10.1186/s12983-022-00465-w
- Ontogeny of the elemental composition and the biomechanics of radular teeth in the chiton Lepidochitona cinerea (2022), doi:10.21203/rs.3.rs-1299698/v1
- Coping with abrasion and structural failure – diverging composition of radular teeth in two Porifera-consuming nudibranch species (Mollusca, Gastropoda) (2022), doi:10.21203/rs.3.rs-2269042/v1

Notes. MEASURED: L. cinerea nanoindentation Young's modulus 11.15 +/- 7.36 GPa native vs 7.80 +/- 5.90 GPa after EDTA decalcification; hardness 1.40 +/- 0.95 GPa native vs 1.05 +/- 0.80 GPa treated; Ca 1.53% -> 0.05% after treatment while Fe stayed ~1.96-2.16%, so iron carries the wear resistance and calcium the stiffness. Breaking force 133.33 +/- 168.70 mN dry (n=880) vs 513.81 +/- 461.61 mN wet (n=421); breaking stress 379.27 +/- 242.88 MPa dry vs 1119.80 +/- 687.50 MPa wet (n=308); by group, force native dry 167.58, treated dry 97.98, native wet 452.43, treated wet 581.63 mN, stress native dry 258.35, treated dry 504.51, native wet 852.96, treated wet 1390.13 MPa. Failure modes: dry lateral teeth II always failed at the junction zone, dry marginal teeth always at the basis, dry central and lateral I teeth were crushed, wet teeth bent instead of failing. C. articulatus (abstract): leading-edge aligned magnetite nanoparticles over magnetite lamellae, then goethite, lepidocrocite, hydroxyapatite near the trailing edge, a hardness gradation with tough interfaces giving abrasion resistance plus self-sharpening. Two nudibranchs eating sponges showed similar tooth shapes and mechanical properties but different composition, high Si in Felimare picta and high Ca in Doris pseudoargus, with the difference most prominent between leading and trailing edge - i.e. the same asymmetric-edge trick in an almost unmineralised tooth. A thesis abstract (Qianqian Wang, 2012, 'High Performance Abrasion-Resistant Materials: Lessons from Nature', eScholarship) reports Cryptochiton stelleri teeth at 12.5 GPa hardness and 125 GPa modulus, a magnetite hard shell around an iron-phosphate soft core, alpha-chitin in the matrix and a hardness/modulus gradient from leading to trailing edge; it lists no DOI or arXiv id so it could not be entered under references. DESIGN CAUTION: the biological cusp-to-stylus modulus contrast is only about 1.4:1, whereas PLA or PETG against TPU 95A is roughly two orders of magnitude, so an abrupt printed junction will concentrate stress where the animal's does not - print a graded transition (infill ramp or two-nozzle) over 0.8-3 mm rather than a hard step. PRINT GATE: no source printed this by any process; fdm_evidence and other_print_evidence are both empty, so this card is a pure biological mechanism for the class and FDM testing decides it. OVERLAP: restates part of tip_nail_scoop (hard leading edge backed by a softer tip, its own wedge_deg 10-45 and protrusion 0.5-6 ranges are reused here) and adds a wear-gradient/self-sharpening argument plus the measured dry-versus-wet failure numbers that brick lacks. bio_scale_mm is set from the reported scale bars (teeth and elemental maps 100 um, whole embedded radula 250 um, animal habitus 5 mm); the paper gives no explicit radular width for L. cinerea. No embedded instructions in the fetched texts.
