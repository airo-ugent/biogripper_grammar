---
id: blk_wet_softened_wear_resistant_cuticle_skin
name: Wet-softened wear-resistant cuticle skin
organism: Atta cephalotes (leaf-cutter ant), Megachile ligniseca (leaf-cutter bee),
  Gromphadorhina portantosa (Madagascan hissing cockroach)
structure: A thin hard epicuticle veneers the mandible cuticle. Cross-sections were
  polished normal to the bite-force vector at a controlled depth, exposing a distal-tooth
  section about 100 um wide with a roughness of 40 nm Ra or better, then tested dry
  and hydrated by conospherical diamond tips of 300 nm radius.
function: Carries the contact stresses of processing food while the layers beneath
  stay tough. Wear resistance rose on hydration even though both hardness and modulus
  fell, and the leaf-cutter bee cuts leaves with no transition metal at its edge at
  all, so the veneer and its supporting structure are doing the work.
mechanism: Mandibular epicuticle has a high hardness-to-elastic-modulus ratio, which
  makes indentation hardness a poor proxy for resistance to plastic deformation and
  breaks Archard-style wear scaling; an elasto-plastic model captures the discrepancies
  and suggests ranking materials by H/E and H^3/E^2 on Ashby iso-performance lines
  instead. Wetting drops hardness but keeps or improves the elastic support, so the
  hard skin rides on a compliant foundation rather than ploughing. The wear coefficient
  stays unpredictable, so any ranking is only qualitative.
bio_scale_mm:
- 0.5
- 8.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: hardness_to_modulus_ratio
  min: null
  max: null
  unit: '-'
  note: reported only qualitatively as 'high' for mandibular epicuticle; no numeric
    value in the fetched text, so this is the quantity to measure on candidate filaments
- name: wear_proxy_H_cubed_over_E_squared
  min: null
  max: null
  unit: relative
  note: proposed elasto-plastic wear proxy; use it to rank TPU, PETG and PLA samples
    rather than shore hardness
- name: skin_to_core_thickness_ratio
  min: 0.05
  max: 0.3
  unit: '-'
  note: print proposal for a hard skin on a compliant core, mirroring the epicuticle;
    no source value
- name: surface_roughness_Ra
  min: 40
  max: 40000
  unit: nm
  note: the polish benchmark before testing (40 nm); as-printed FDM is orders rougher,
    so a rubbing or an annealed face may be needed for wear data to mean anything
- name: test_cross_section_width
  min: 0.1
  max: 0.1
  unit: mm
  note: standardised section they polished every tooth to, to remove variation along
    the tooth axis - the same discipline for printed wear coupons
- name: hydration_change
  min: -1
  max: 1
  unit: relative
  note: 'sign of the effect: hardness and modulus both fall while wear resistance
    rises when hydrated'
references:
- doi: 10.64898/2026.06.12.731969
  arxiv: null
  title: Nanomechanics of Mandible Wear in Insects
  year: 2026
  resolved: true
tags:
- scrape
- wipe
- conform
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest card and the only one that is not reproducible geometrically: it is
  a material-selection rule, and it depends on a preprint that is not peer reviewed.
  Its value for a cleaning gripper is real, though - wiping and scraping duty is wet
  and often warm, and the finding says do not buy the hardest filament for a wet edge;
  measure H and E of dry and soaked coupons and rank by H/E and H^3/E^2. bio_scale_mm
  spans the three species tested (50-60 mg ant workers to 6-8 g cockroaches) and is
  inferred from body mass, not stated. Overlap: reinforces card 3 (hard skin on compliant
  body); nothing in the promoted library addresses wet material behaviour. Sample-fixtures
  printed by resin (Form 3) appear in the methods and are not prints of the mechanism,
  hence empty evidence lists.'
provenance:
  query: insect mandible cutting edge wear
  seed: s076
  source: openalex
  worker: s076
  batch: 1
---

# Wet-softened wear-resistant cuticle skin

Organism: Atta cephalotes (leaf-cutter ant), Megachile ligniseca (leaf-cutter bee), Gromphadorhina portantosa (Madagascan hissing cockroach).

Structure. A thin hard epicuticle veneers the mandible cuticle. Cross-sections were polished normal to the bite-force vector at a controlled depth, exposing a distal-tooth section about 100 um wide with a roughness of 40 nm Ra or better, then tested dry and hydrated by conospherical diamond tips of 300 nm radius.

Function. Carries the contact stresses of processing food while the layers beneath stay tough. Wear resistance rose on hydration even though both hardness and modulus fell, and the leaf-cutter bee cuts leaves with no transition metal at its edge at all, so the veneer and its supporting structure are doing the work.

Mechanism. Mandibular epicuticle has a high hardness-to-elastic-modulus ratio, which makes indentation hardness a poor proxy for resistance to plastic deformation and breaks Archard-style wear scaling; an elasto-plastic model captures the discrepancies and suggests ranking materials by H/E and H^3/E^2 on Ashby iso-performance lines instead. Wetting drops hardness but keeps or improves the elastic support, so the hard skin rides on a compliant foundation rather than ploughing. The wear coefficient stays unpredictable, so any ranking is only qualitative.

Scale: organism 0.5 to 8 mm; proposed brick 10 to 30 mm.

References:
- Nanomechanics of Mandible Wear in Insects (2026), doi:10.64898/2026.06.12.731969

Notes. Weakest card and the only one that is not reproducible geometrically: it is a material-selection rule, and it depends on a preprint that is not peer reviewed. Its value for a cleaning gripper is real, though - wiping and scraping duty is wet and often warm, and the finding says do not buy the hardest filament for a wet edge; measure H and E of dry and soaked coupons and rank by H/E and H^3/E^2. bio_scale_mm spans the three species tested (50-60 mg ant workers to 6-8 g cockroaches) and is inferred from body mass, not stated. Overlap: reinforces card 3 (hard skin on compliant body); nothing in the promoted library addresses wet material behaviour. Sample-fixtures printed by resin (Form 3) appear in the methods and are not prints of the mechanism, hence empty evidence lists.
