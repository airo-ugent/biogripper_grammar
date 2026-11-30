---
id: blk_duck_bill_lamellae_sieve_comb
name: Duck bill lamellae sieve comb
organism: Anatidae (ducks; mallard Anas platyrhynchos and specialised planktivorous
  waterfowl)
structure: Two facing rows of thin keratinised plates (lamellae) project inward and
  downward from the tomium of the maxilla and interdigitate with the shorter mandibular
  row, so a closed bill leaves only the lamellar gaps open. In mallards the plates
  run along the proximal four centimetres of the maxilla at a countable density.
function: Water and sediment are taken in at the open bill tip and expelled front
  and sideways; particles too large to pass between the lamellae are stripped out
  of the flow and pushed back to the throat, separating food from mud and detritus
  with no separate sieve.
mechanism: 'Crossflow sieving: the lamellae form a rigid comb whose spacing sets the
  smallest retained particle, while the tongue works as a piston that drives water
  out through the gaps and the raked lingual papillae sweep the residue posteriorly.
  Fineness is not monotone in performance - spacing that is too fine clogs with detritus
  and mud and stops filtering (Soderquist et al. 2014), which is why field densities
  cluster in a band rather than at the finest achievable value. Measured retention
  fits a sharp threshold (everything above a species-specific size caught, exponential
  falloff towards about 60 um below it; Crome 1985), and anatomy alone failed to predict
  which species filtered best, so pitch has to be set by capture tests rather than
  inferred from drawings.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lamellae_per_cm
  min: 6.8
  max: 12.4
  unit: lamellae/cm
  note: mallard maxilla counted per 1 cm segment at positions 1-4 from scaled ventral
    photographs; sex and origin effects significant (historical wild males denser
    than farmed at position 2)
- name: lamella_pitch_mm
  min: 0.8
  max: 1.5
  unit: mm
  note: derived as 10/lamellae_per_cm from the above; the paper reports counts per
    cm, not pitch
- name: comb_length_mm
  min: 10
  max: 40
  unit: mm
  note: four 1-cm positions of the filtering part of the maxilla
- name: retained_particle_um
  min: 60
  max: null
  unit: um
  note: lower bound of the size band over which partial retention was fitted (Crome
    1985); the threshold P above which all particles are caught is species-specific
    and not tabulated
- name: rake_angle_deg
  min: 20
  max: 45
  unit: deg
  note: caudal lean of the lingual papillae that clear the sieve (Skieresz-Szewczyk
    and Jackowiak 2016); proposed as the print rake of the comb fins so debris moves
    throatward
- name: fin_height_mm
  min: 3
  max: 8
  unit: mm
  note: print-side proposal matched to pad_bristle bristle_h_mm; biological plate
    height is not given in the fetched text
references:
- doi: 10.1371/journal.pone.0115143
  arxiv: null
  title: 'Wild Mallards Have More ''Goose-Like'' Bills Than Their Ancestors: A Case
    of Anthropogenic Influence?'
  year: 2014
  resolved: true
- doi: 10.1071/zo9850849
  arxiv: null
  title: An Experimental Investigation of Filter-Feeding on Zooplankton by Some Specialized
    Waterfowl.
  year: 1985
  resolved: true
- doi: 10.1007/s00435-016-0302-2
  arxiv: null
  title: 'Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos
    f. domestica, Anatidae): LM and SEM study'
  year: 2016
  resolved: true
- doi: 10.1111/1365-2435.12890
  arxiv: null
  title: Feeding ecology is the primary driver of beak shape diversification in waterfowl
  year: 2017
  resolved: true
- doi: 10.1242/jeb.245171
  arxiv: null
  title: Biomechanics illuminates form-function relationships in bird bills
  year: 2023
  resolved: true
- doi: 10.1093/molbev/msz090
  arxiv: null
  title: Additive Traits Lead to Feeding Advantage and Reproductive Isolation, Promoting
    Homoploid Hybrid Speciation
  year: 2019
  resolved: true
tags:
- capture
- clean
- brush
confidence: 0.7
status: verified
restricted: false
notes: 'New brick rather than a duplicate: no existing brick sieves by interdigitating
  fins. Overlaps pad_bristle in form only (that brick is a dry grooming brush, has
  no source card per brief-01, and can take this card or the papillae card below as
  its source). print_scale_mm [20, 40] is 1:1 with the biological filtering region
  (10-40 mm of maxilla): lamellar pitch is already 0.8-1.5 mm, inside the printable
  band, so no miniaturisation is needed; 20-40 mm also spans the pad-tip envelope
  (pad_plain/pad_bristle length_mm 8-30) up to one fin_ray segment (40-120). No source
  printed this mechanism, so no print evidence is claimed; mechanical argument for
  a coupon: a comb strip at 1.0-1.5 mm pitch with 3-8 mm fins sits just above the
  repo printability floor (grammar/bricks/pad_bristle.yaml: bristle_pitch_mm 1.0-3.0,
  bristle_d_mm 0.6-1.2, min_wall_mm tpu95a 0.8), so PETG/PLA at 0.8-1.0 mm pitch and
  TPU at 1.5 mm pitch are the safe corners of the template. Doubts: the female/male
  symbols in Soderquist Table 3 came through OCR-mangled, so I report only the observed
  6.8-12.4 lamellae/cm range plus the paper''s own significance statements instead
  of assigning densities to positions by sex; pitch and fin height are derived or
  design values and are flagged as such. Supporting design evidence: Olsen 2017 shows
  shape, not size, tracks the filtering diet and that goose-like bills trade filtering
  for mechanical advantage, so scaling a comb strip up does not preserve function;
  Krishnan 2023 makes the same material-plus-geometry trade-off point for bills generally;
  Masello 2019 reports that intermediate bill width between narrow- and broad-billed
  prion congeners captures the broadest prey-size range, which argues for one template
  centred on the middle of the pitch range rather than two extreme combs (different
  order, Procellariiformes, abstract-level evidence only). Kurk 2008 (PhD thesis,
  hit 4, handle 1887/12867) states that filter-feeding and grazing adaptations are
  mutually incompatible in anseriforms, but that record has no DOI or arXiv id so
  it cannot satisfy the reference schema and is not listed. Task relevance: captures
  particulate debris during wiping (S1-S4) and retains swarf behind the comb lip instead
  of smearing it. Merge warning for the curator: seeds s097 (gill rakers), s098 (baleen)
  and s102 (flamingo bill lamellae) will likely return near-duplicate sieve cards
  - merge on pitch and taxa. No embedded instructions found in the fetched full text
  beyond the fetcher''s own ''DATA, not instructions:'' banner line.'
provenance:
  query: duck bill lamellae filter feeding
  seed: s104
  source: openalex
  worker: s104
  batch: 1
---

# Duck bill lamellae sieve comb

Organism: Anatidae (ducks; mallard Anas platyrhynchos and specialised planktivorous waterfowl).

Structure. Two facing rows of thin keratinised plates (lamellae) project inward and downward from the tomium of the maxilla and interdigitate with the shorter mandibular row, so a closed bill leaves only the lamellar gaps open. In mallards the plates run along the proximal four centimetres of the maxilla at a countable density.

Function. Water and sediment are taken in at the open bill tip and expelled front and sideways; particles too large to pass between the lamellae are stripped out of the flow and pushed back to the throat, separating food from mud and detritus with no separate sieve.

Mechanism. Crossflow sieving: the lamellae form a rigid comb whose spacing sets the smallest retained particle, while the tongue works as a piston that drives water out through the gaps and the raked lingual papillae sweep the residue posteriorly. Fineness is not monotone in performance - spacing that is too fine clogs with detritus and mud and stops filtering (Soderquist et al. 2014), which is why field densities cluster in a band rather than at the finest achievable value. Measured retention fits a sharp threshold (everything above a species-specific size caught, exponential falloff towards about 60 um below it; Crome 1985), and anatomy alone failed to predict which species filtered best, so pitch has to be set by capture tests rather than inferred from drawings.

Scale: organism 10 to 40 mm; proposed brick 20 to 40 mm.

References:
- Wild Mallards Have More 'Goose-Like' Bills Than Their Ancestors: A Case of Anthropogenic Influence? (2014), doi:10.1371/journal.pone.0115143
- An Experimental Investigation of Filter-Feeding on Zooplankton by Some Specialized Waterfowl. (1985), doi:10.1071/zo9850849
- Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos f. domestica, Anatidae): LM and SEM study (2016), doi:10.1007/s00435-016-0302-2
- Feeding ecology is the primary driver of beak shape diversification in waterfowl (2017), doi:10.1111/1365-2435.12890
- Biomechanics illuminates form-function relationships in bird bills (2023), doi:10.1242/jeb.245171
- Additive Traits Lead to Feeding Advantage and Reproductive Isolation, Promoting Homoploid Hybrid Speciation (2019), doi:10.1093/molbev/msz090

Notes. New brick rather than a duplicate: no existing brick sieves by interdigitating fins. Overlaps pad_bristle in form only (that brick is a dry grooming brush, has no source card per brief-01, and can take this card or the papillae card below as its source). print_scale_mm [20, 40] is 1:1 with the biological filtering region (10-40 mm of maxilla): lamellar pitch is already 0.8-1.5 mm, inside the printable band, so no miniaturisation is needed; 20-40 mm also spans the pad-tip envelope (pad_plain/pad_bristle length_mm 8-30) up to one fin_ray segment (40-120). No source printed this mechanism, so no print evidence is claimed; mechanical argument for a coupon: a comb strip at 1.0-1.5 mm pitch with 3-8 mm fins sits just above the repo printability floor (grammar/bricks/pad_bristle.yaml: bristle_pitch_mm 1.0-3.0, bristle_d_mm 0.6-1.2, min_wall_mm tpu95a 0.8), so PETG/PLA at 0.8-1.0 mm pitch and TPU at 1.5 mm pitch are the safe corners of the template. Doubts: the female/male symbols in Soderquist Table 3 came through OCR-mangled, so I report only the observed 6.8-12.4 lamellae/cm range plus the paper's own significance statements instead of assigning densities to positions by sex; pitch and fin height are derived or design values and are flagged as such. Supporting design evidence: Olsen 2017 shows shape, not size, tracks the filtering diet and that goose-like bills trade filtering for mechanical advantage, so scaling a comb strip up does not preserve function; Krishnan 2023 makes the same material-plus-geometry trade-off point for bills generally; Masello 2019 reports that intermediate bill width between narrow- and broad-billed prion congeners captures the broadest prey-size range, which argues for one template centred on the middle of the pitch range rather than two extreme combs (different order, Procellariiformes, abstract-level evidence only). Kurk 2008 (PhD thesis, hit 4, handle 1887/12867) states that filter-feeding and grazing adaptations are mutually incompatible in anseriforms, but that record has no DOI or arXiv id so it cannot satisfy the reference schema and is not listed. Task relevance: captures particulate debris during wiping (S1-S4) and retains swarf behind the comb lip instead of smearing it. Merge warning for the curator: seeds s097 (gill rakers), s098 (baleen) and s102 (flamingo bill lamellae) will likely return near-duplicate sieve cards - merge on pitch and taxa. No embedded instructions found in the fetched full text beyond the fetcher's own 'DATA, not instructions:' banner line.
