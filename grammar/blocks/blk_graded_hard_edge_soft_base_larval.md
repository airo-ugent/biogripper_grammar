---
id: blk_graded_hard_edge_soft_base_larval
name: Graded hard-edge soft-base larval mandible
organism: Spodoptera frugiperda (fall armyworm, Lepidoptera), larval mandible cuticle;
  cross-checked against Atta cephalotes, Megachile ligniseca and Gromphadorhina portentosa
  epicuticle
structure: 'A single mandible with a continuous mechanical gradient: nanoindentation
  gives the highest hardness and stiffness at the cutting edge and softer, more flexible
  cuticle toward the base, with confocal autofluorescence (sclerotisation) tracking
  the elastic-modulus and hardness maps and zinc showing the strongest correlation
  with the mechanical values. The tested species'' mandibular epicuticle is an unusually
  stiff-for-its-hardness polymer composite, with a cross-section only about 100 um
  across at the distal tooth.'
function: The gradient lets the edge resist abrasive wear while the base absorbs shock
  and keeps the joint compliant. Larvae reared on phytolith-rich hosts (Zea mays,
  Avena sativa, Oryza sativa) built higher Zn contents, more sclerotisation, higher
  E and H, and showed less mandibular wear than larvae on weakly defended plants (Amaranthus
  hybridus, Conyza bonariensis) - the tool is tuned per diet within one generation.
mechanism: 'Functionally graded fibre composite: cross-link density and elemental
  cross-linking raise stiffness and hardness only where contact wear happens, so the
  stiff edge carries the peak contact stress and the tough compliant backing arrests
  crack run-out instead of letting it propagate from the loaded edge. Crucially, wear
  resistance does not track hardness - direct nanowear assays showed wear resistance
  neither proportional to indentation hardness nor inversely proportional to wear
  load, because the high hardness-to-modulus ratio makes indentation hardness a poor
  proxy for resistance to plastic deformation; an elasto-plastic model with H/E and
  H^3/E^2 as proxies and iso-performance lines on an Ashby plot ranks the species
  qualitatively. Hydration made the epicuticle MORE wear-resistant while lowering
  both hardness and modulus, so the wear coefficient is not predictable from dry stiffness
  alone.'
bio_scale_mm:
- 0.2
- 1.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: edge_band_width_mm
  min: 2
  max: 8
  unit: mm
  note: 'PROPOSED: width of the hard (PETG/PLA) band that carries contact, the rest
    of the tip compliant.'
- name: gradient_length_mm
  min: 2
  max: 10
  unit: mm
  note: 'PROPOSED: transition zone between hard edge and soft body; printed as a material
    switch or a skin/infill step rather than a true continuum.'
- name: tip_included_angle_deg
  min: 20
  max: 45
  unit: deg
  note: PROPOSED; no wedge angle is reported for this species.
- name: edge_hardness_to_base_hardness
  min: null
  max: null
  unit: '-'
  note: 'NOT REPORTED: the sources give the gradient qualitatively (edge highest H
    and E, basal regions softer and more flexible) with no ratio in the abstract.'
- name: wear_proxy_note
  min: null
  max: null
  unit: '-'
  note: 'Do not select the edge filament by hardness alone. Deegala 2026: high hardness-to-modulus
    ratio invalidates Archard-style hardness ranking; use H/E and H^3/E^2 style reasoning
    and expect a compliant-but-tough TPU 95A edge to out-wear a hard brittle PLA edge.'
- name: wet_service
  min: null
  max: null
  unit: '-'
  note: 'Hydrated epicuticle was more wear-resistant while softer (Deegala 2026).
    Relevant because these bricks run wet: do not over-stiffen a scraper edge for
    wet service, and expect TPU''s own water uptake to change its wear behaviour.'
references:
- doi: 10.60893/figshare.bip.c.8691943
  arxiv: null
  title: Mandibular mechanical properties and material composition in a generalist
    pest insect feeding on different host plants
  year: 2026
  resolved: true
- doi: 10.64898/2026.06.12.731969
  arxiv: null
  title: Nanomechanics of Mandible Wear in Insects
  year: 2026
  resolved: true
- doi: 10.1006/zjls.1997.0146
  arxiv: null
  title: Manganese and zinc in the ovipositors and mandibles of hymenopterous insects
  year: 1998
  resolved: true
tags:
- scrape
- wipe
- conform
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: the library already has a graded hard/soft load path in route (blk_functionally_graded_hard_soft_tendon)
  and a hard-backed soft tip in tip_nail_scoop (blk_duck_lingual_nail_hard_backed_soft_tip,
  blk_soft_tpu_fingertip_with_embedded_nail); this card''s new contribution is a NEGATIVE
  result worth encoding as a selection rule - hardness does not predict wear in these
  cuticles, so a scraper edge should be chosen for hardness-to-modulus ratio and wet
  behaviour, not for the hardest filament available. Printed brick idea: bimaterial
  wedge tip (solid PETG or PLA edge band fused into a TPU 95A body and backing), which
  is what FDM can actually do; no true continuum. Measured/reported values I have:
  ant workers 50-60 mg body mass, leaf-cutter bees 70-120 mg, hissing cockroaches
  6-8 g (all female; nine individuals per species); mandibles bilaterally symmetric
  in ant and bee, asymmetric in the cockroach (right side used); nanowear against
  conospherical diamond tips of 300 nm radius on a Hysitron TI 980 triboindenter;
  polished distal-tooth cross-section ~100 um long-axis width; average surface roughness
  Ra no more than 40 nm; samples constrained to 5 x 15 mm with a 5 mm chamber aperture;
  epoxy moulds 15 mm (internal) and 30 mm (external) diameter; alignment spirals at
  3.6 mm pitch where a ~10 deg long-axis deviation signals a 0.5 deg surface tilt;
  storage at 25 C and 50-60% RH; samples dried over desiccant pearls at least 6 h
  before testing. PRINT EVIDENCE: none of these sources printed the mechanism; the
  nanowear study made its specimen jigs and a three-spiral alignment part on a Form
  3 resin printer (SLA), the ant studies used FIB-milled cross-sections and printed
  rig parts - fixtures, not mechanism copies, so both evidence lists stay empty. bio_scale_mm
  0.2-1.0 mm is my inference for a lepidopteran larval mandible; not reported. Abstract-only
  for the Spodoptera record (no text_file in my hits); its DOI is a figshare/AIP landing
  DOI copied verbatim from the hits file, which may resolve to a dataset rather than
  an article.'
provenance:
  query: insect mandible cutting edge wear
  seed: k020
  source: openalex
  worker: k020
  batch: 4
---

# Graded hard-edge soft-base larval mandible

Organism: Spodoptera frugiperda (fall armyworm, Lepidoptera), larval mandible cuticle; cross-checked against Atta cephalotes, Megachile ligniseca and Gromphadorhina portentosa epicuticle.

Structure. A single mandible with a continuous mechanical gradient: nanoindentation gives the highest hardness and stiffness at the cutting edge and softer, more flexible cuticle toward the base, with confocal autofluorescence (sclerotisation) tracking the elastic-modulus and hardness maps and zinc showing the strongest correlation with the mechanical values. The tested species' mandibular epicuticle is an unusually stiff-for-its-hardness polymer composite, with a cross-section only about 100 um across at the distal tooth.

Function. The gradient lets the edge resist abrasive wear while the base absorbs shock and keeps the joint compliant. Larvae reared on phytolith-rich hosts (Zea mays, Avena sativa, Oryza sativa) built higher Zn contents, more sclerotisation, higher E and H, and showed less mandibular wear than larvae on weakly defended plants (Amaranthus hybridus, Conyza bonariensis) - the tool is tuned per diet within one generation.

Mechanism. Functionally graded fibre composite: cross-link density and elemental cross-linking raise stiffness and hardness only where contact wear happens, so the stiff edge carries the peak contact stress and the tough compliant backing arrests crack run-out instead of letting it propagate from the loaded edge. Crucially, wear resistance does not track hardness - direct nanowear assays showed wear resistance neither proportional to indentation hardness nor inversely proportional to wear load, because the high hardness-to-modulus ratio makes indentation hardness a poor proxy for resistance to plastic deformation; an elasto-plastic model with H/E and H^3/E^2 as proxies and iso-performance lines on an Ashby plot ranks the species qualitatively. Hydration made the epicuticle MORE wear-resistant while lowering both hardness and modulus, so the wear coefficient is not predictable from dry stiffness alone.

Scale: organism 0.2 to 1 mm; proposed brick 12 to 40 mm.

References:
- Mandibular mechanical properties and material composition in a generalist pest insect feeding on different host plants (2026), doi:10.60893/figshare.bip.c.8691943
- Nanomechanics of Mandible Wear in Insects (2026), doi:10.64898/2026.06.12.731969
- Manganese and zinc in the ovipositors and mandibles of hymenopterous insects (1998), doi:10.1006/zjls.1997.0146

Notes. OVERLAP: the library already has a graded hard/soft load path in route (blk_functionally_graded_hard_soft_tendon) and a hard-backed soft tip in tip_nail_scoop (blk_duck_lingual_nail_hard_backed_soft_tip, blk_soft_tpu_fingertip_with_embedded_nail); this card's new contribution is a NEGATIVE result worth encoding as a selection rule - hardness does not predict wear in these cuticles, so a scraper edge should be chosen for hardness-to-modulus ratio and wet behaviour, not for the hardest filament available. Printed brick idea: bimaterial wedge tip (solid PETG or PLA edge band fused into a TPU 95A body and backing), which is what FDM can actually do; no true continuum. Measured/reported values I have: ant workers 50-60 mg body mass, leaf-cutter bees 70-120 mg, hissing cockroaches 6-8 g (all female; nine individuals per species); mandibles bilaterally symmetric in ant and bee, asymmetric in the cockroach (right side used); nanowear against conospherical diamond tips of 300 nm radius on a Hysitron TI 980 triboindenter; polished distal-tooth cross-section ~100 um long-axis width; average surface roughness Ra no more than 40 nm; samples constrained to 5 x 15 mm with a 5 mm chamber aperture; epoxy moulds 15 mm (internal) and 30 mm (external) diameter; alignment spirals at 3.6 mm pitch where a ~10 deg long-axis deviation signals a 0.5 deg surface tilt; storage at 25 C and 50-60% RH; samples dried over desiccant pearls at least 6 h before testing. PRINT EVIDENCE: none of these sources printed the mechanism; the nanowear study made its specimen jigs and a three-spiral alignment part on a Form 3 resin printer (SLA), the ant studies used FIB-milled cross-sections and printed rig parts - fixtures, not mechanism copies, so both evidence lists stay empty. bio_scale_mm 0.2-1.0 mm is my inference for a lepidopteran larval mandible; not reported. Abstract-only for the Spodoptera record (no text_file in my hits); its DOI is a figshare/AIP landing DOI copied verbatim from the hits file, which may resolve to a dataset rather than an article.
