---
id: blk_radula_marginal_tooth_rasp_array
name: Radula marginal tooth rasp array
organism: Spekia zonata (freshwater grazing snail), taenioglossan radular teeth, central
  and marginal types
structure: 'A transverse row of discrete, forward-raked cutting elements carried on
  a flexible radular membrane: a boxy central tooth flanked by hook-like lateral teeth
  and many slender curved marginals, each with a stiff stylus base and a thinner pointed
  cusp. The marginal teeth are the numerous, more compliant elements on the flanks
  of the ribbon.'
function: Rasps biofilm and soft adherent material off hard substrate; the teeth loosen
  material in successive strokes and the collected particles are swept posteriorly.
  Marginal teeth do the bulk of the contact with the surface.
mechanism: 'Performance is set by tooth geometry through two coupled effects: geometric
  stiffness in bending (how much the tooth height drops under load) and the length
  of edge actually engaged with the substrate. Stiffer marginal geometries deflect
  less, keep their full cutting edge in contact and remove more material per stroke,
  while central geometries can absorb much more work in a stiffer gel without a proportional
  yield, so work and removal decouple.'
bio_scale_mm:
- 0.05
- 0.3
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Biomimetic central and marginal radular tooth arrays (four cusp variants and four
  stylus variants per tooth type) in photopolymer resin by stereolithography, with
  array configuration, material and boundary conditions held constant, Krings 2026
actuation:
- passive
- host_jaw
- servo
parameters:
- name: tooth_type
  min: null
  max: null
  unit: null
  note: central vs marginal geometry; marginals were stiffer and removed more substrate
    (Krings 2026)
- name: cusp_geometry_variants
  min: 1
  max: 4
  unit: count
  note: number of cusp shapes varied per tooth type
- name: stylus_geometry_variants
  min: 1
  max: 4
  unit: count
  note: number of stylus (supporting base) shapes varied per tooth type
- name: substrate_stiffness
  min: 0.4
  max: 0.8
  unit: wt% agarose
  note: the two gel hardness levels of the pull-through removal assay
- name: tooth_stiffness_metric
  min: null
  max: null
  unit: N or mm height loss
  note: quantified in bending as load-induced height reduction; no absolute values
    in the abstract I could see
- name: printed_tooth_pitch_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: 'PROPOSED: scale the pitch up to the FDM floor (0.4 mm needle) rather than
    copy the microscale original'
- name: printed_tooth_height_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: 'PROPOSED: keep the source height-to-pitch ratio so bending stiffness, the
    controlling variable, is preserved'
- name: rasp_patch_size_mm
  min: 25
  max: 60
  unit: mm
  note: 'PROPOSED: rectangular tooth field on a fingertip or flat scraper face'
references:
- doi: 10.3390/biomimetics11040246
  arxiv: null
  title: Tooth Shape Controls Stiffness and Food Collection Efficiency in Biomimetic
    Radular Teeth
  year: 2026
  resolved: true
- doi: 10.1038/s41598-021-88953-7
  arxiv: null
  title: Feeding experiments on Vittina turrita (Mollusca, Gastropoda, Neritidae)
    reveal tooth contact areas and bent radular shape during foraging
  year: 2021
  resolved: true
tags:
- scrape
- clean
- brush
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'The only hit in this seed that printed the biological element and measured
  a removal output, so it is the reference experiment for a radula brick. Reported
  measurements: removal assessed as removed mass in a controlled pull-through assay
  with continuous force recording, in 0.4% and 0.8% agarose; marginal-tooth geometries
  were stiffer and consistently removed more substrate than central variants; work
  increased substantially in the stiffer gel but removal did not scale with it and
  declined for central teeth, so performance correlated with active engagement rather
  than work alone. Absolute tooth sizes, stiffness values and removed masses are NOT
  in the abstract (this hit had no text_file). PRINT SCALE: 25 by 60 mm tooth patch,
  chosen as a fingertip-width scraper face with teeth at 1.5-4 mm pitch, roughly a
  100x scale-up of the snail ribbon, the same ratio a gripper brick bears to the animal.
  bio_scale_mm 0.05-0.3 mm is INFERRED: Krings 2026 gives no dimensions, so the range
  is borrowed from the tooth sizes Krings 2021 reports for a comparable heterodont
  gastropod radula (central tooth 52-70 um wide, lateral II 90-110 um high); flagged
  as inference. fdm_evidence is empty by the batch rule because the source says stereolithography,
  i.e. resin, so it goes to other_print_evidence even though an FDM reprint is exactly
  the next build. OVERLAP: restates pad_bristle (tip family, template, bristle arrays)
  but adds the shape-to-stiffness-to-engagement result and a measured cleaning metric
  that no pad_bristle source carries; also adjacent to pad_microspine (hooked elements)
  and tip_nail_scoop (a scraping lip), which differ in being one element rather than
  an array.'
provenance:
  query: radula inspired robot
  seed: c016
  source: openalex
  worker: c016
  batch: 4
---

# Radula marginal tooth rasp array

Organism: Spekia zonata (freshwater grazing snail), taenioglossan radular teeth, central and marginal types.

Structure. A transverse row of discrete, forward-raked cutting elements carried on a flexible radular membrane: a boxy central tooth flanked by hook-like lateral teeth and many slender curved marginals, each with a stiff stylus base and a thinner pointed cusp. The marginal teeth are the numerous, more compliant elements on the flanks of the ribbon.

Function. Rasps biofilm and soft adherent material off hard substrate; the teeth loosen material in successive strokes and the collected particles are swept posteriorly. Marginal teeth do the bulk of the contact with the surface.

Mechanism. Performance is set by tooth geometry through two coupled effects: geometric stiffness in bending (how much the tooth height drops under load) and the length of edge actually engaged with the substrate. Stiffer marginal geometries deflect less, keep their full cutting edge in contact and remove more material per stroke, while central geometries can absorb much more work in a stiffer gel without a proportional yield, so work and removal decouple.

Scale: organism 0.05 to 0.3 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Biomimetic central and marginal radular tooth arrays (four cusp variants and four stylus variants per tooth type) in photopolymer resin by stereolithography, with array configuration, material and boundary conditions held constant, Krings 2026

References:
- Tooth Shape Controls Stiffness and Food Collection Efficiency in Biomimetic Radular Teeth (2026), doi:10.3390/biomimetics11040246
- Feeding experiments on Vittina turrita (Mollusca, Gastropoda, Neritidae) reveal tooth contact areas and bent radular shape during foraging (2021), doi:10.1038/s41598-021-88953-7

Notes. The only hit in this seed that printed the biological element and measured a removal output, so it is the reference experiment for a radula brick. Reported measurements: removal assessed as removed mass in a controlled pull-through assay with continuous force recording, in 0.4% and 0.8% agarose; marginal-tooth geometries were stiffer and consistently removed more substrate than central variants; work increased substantially in the stiffer gel but removal did not scale with it and declined for central teeth, so performance correlated with active engagement rather than work alone. Absolute tooth sizes, stiffness values and removed masses are NOT in the abstract (this hit had no text_file). PRINT SCALE: 25 by 60 mm tooth patch, chosen as a fingertip-width scraper face with teeth at 1.5-4 mm pitch, roughly a 100x scale-up of the snail ribbon, the same ratio a gripper brick bears to the animal. bio_scale_mm 0.05-0.3 mm is INFERRED: Krings 2026 gives no dimensions, so the range is borrowed from the tooth sizes Krings 2021 reports for a comparable heterodont gastropod radula (central tooth 52-70 um wide, lateral II 90-110 um high); flagged as inference. fdm_evidence is empty by the batch rule because the source says stereolithography, i.e. resin, so it goes to other_print_evidence even though an FDM reprint is exactly the next build. OVERLAP: restates pad_bristle (tip family, template, bristle arrays) but adds the shape-to-stiffness-to-engagement result and a measured cleaning metric that no pad_bristle source carries; also adjacent to pad_microspine (hooked elements) and tip_nail_scoop (a scraping lip), which differ in being one element rather than an array.
