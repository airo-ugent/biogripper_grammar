---
id: blk_asymmetric_claw_pair_for_two_hair_sizes
name: Asymmetric claw pair for two hair sizes
organism: Hippoboscidae (louse flies parasitising even-toed mammals), paired pretarsal
  claws and pulvilli
structure: All studied hippoboscid and nycteribiid species carry a uniform foot design
  of two monodentate claws and two pulvilli, quite different from other calyptrate
  flies. In the mammal-feeding Hippoboscidae the claws and pulvilli are asymmetric
  - the two elements of a pair differ in size and curvature - whereas in bat-feeding
  Nycteribiidae they are symmetric.
function: 'Lets one foot grip the host coat reliably on all body surfaces, where two
  very different fibre classes coexist: thin woolly underhair and thick guard hair
  of artiodactyls; the well-developed pulvilli take over on thick hairs or on smooth
  skin where nothing can be hooked.'
mechanism: 'Hook capture only works when the gap and curvature suit the fibre, so
  splitting the claw pair asymmetrically gives one foot two differently sized hooks
  and covers a bimodal fibre-diameter distribution instead of a single diameter; the
  compliant pads then fill the gap for fibres too thick or too smooth to latch. The
  comparative control is the point: bat fur has one hair thickness and those parasites
  reverted to symmetric claws, so asymmetry is a matched response to substrate spread,
  not a general improvement. Pull direction selects which of the two hooks loads.'
bio_scale_mm:
- 0.2
- 0.9
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: fine_hook_protrusion_mm
  min: 1.0
  max: 2.5
  unit: mm
  note: small claw of the asymmetric pair, for thin fibres; proposed
- name: coarse_hook_protrusion_mm
  min: 2.5
  max: 5
  unit: mm
  note: large claw of the pair, for thick loops or foam struts; proposed
- name: hook_size_ratio
  min: 1.5
  max: 3.0
  unit: '-'
  note: magnitude of the asymmetry; source reports the asymmetry qualitatively (SEM/CLSM),
    no ratio measured
- name: matched_fibre_diameter_mm
  min: 0.3
  max: 4
  unit: mm
  note: 'source: two hair classes, thin woolly underhair and thick coat hair; printed
    span runs from microfibre tow to terry pile loop'
- name: hooks_per_row
  min: 2
  max: 6
  unit: count
  note: 'source: two claws per tarsus; proposed row size for a pad'
- name: row_pitch_mm
  min: 2
  max: 6
  unit: mm
  note: proposed
- name: curvature_asymmetry_deg
  min: 10
  max: 35
  unit: deg
  note: difference in hook rake between the two sizes, which biases which fibre engages
    under pull; proposed
- name: pad_share_pct
  min: 20
  max: 60
  unit: '%'
  note: fraction of the contact face given to the pulvillus-like soft pad for thick/smooth
    fibres; proposed
references:
- doi: 10.1002/jmor.21523
  arxiv: null
  title: 'Louse flies holding on mammals'' hair: Comparative functional morphology
    of specialized attachment devices of ectoparasites (Diptera: Hippoboscoidea)'
  year: 2022
  resolved: true
- doi: 10.1111/1749-4877.12786
  arxiv: null
  title: Morphology of the wings and attachment apparatus in the evolution of the
    family Hippoboscidae (Diptera)
  year: 2023
  resolved: true
tags:
- conform
- adhere
- capture
- brush
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: pad_microspine (rows of hooks in a pad) and pad_bristle/pad_pocket
  for the mixed hook-plus-pad face; the new content is a template rule rather than
  a new shape - put two hook sizes in one array, and choose them from the substrate''s
  fibre-diameter distribution, because the same family loses the asymmetry when the
  substrate is uniform. Directly usable for the batch class: terry cloth is bimodal
  (cut pile vs loop pile), open-cell foam is bimodal (strut vs window), microfibre
  cloths are bimodal (fibre vs tow), so a single-size hook array underperforms on
  all three. Yatsuk 2023 gives the second comparative rule: bird parasites have bifid
  claws, LONG hooks on the pulvilli and long empodial setae, mammal parasites simple
  claws, SHORT hook lobes and zones of short setae - hook length tracks substrate
  fibre geometry, and wing reduction / flight loss is what selected for it. FDM EVIDENCE:
  none - SEM and confocal morphology only, 26 Palearctic species in the comparative
  study, no printed or robotic model. MEASURED VALUES: none quantitative in either
  abstract - no force, no claw length, no hair diameter. Bio scale 0.2-0.9 mm is inferred
  (not reported). Highest confidence in this seed because a mixed-size hook array
  is trivially printable as one TPU part. No embedded instructions found.'
provenance:
  query: louse fly claws hair attachment
  seed: h013
  source: openalex
  worker: h013
  batch: 4
---

# Asymmetric claw pair for two hair sizes

Organism: Hippoboscidae (louse flies parasitising even-toed mammals), paired pretarsal claws and pulvilli.

Structure. All studied hippoboscid and nycteribiid species carry a uniform foot design of two monodentate claws and two pulvilli, quite different from other calyptrate flies. In the mammal-feeding Hippoboscidae the claws and pulvilli are asymmetric - the two elements of a pair differ in size and curvature - whereas in bat-feeding Nycteribiidae they are symmetric.

Function. Lets one foot grip the host coat reliably on all body surfaces, where two very different fibre classes coexist: thin woolly underhair and thick guard hair of artiodactyls; the well-developed pulvilli take over on thick hairs or on smooth skin where nothing can be hooked.

Mechanism. Hook capture only works when the gap and curvature suit the fibre, so splitting the claw pair asymmetrically gives one foot two differently sized hooks and covers a bimodal fibre-diameter distribution instead of a single diameter; the compliant pads then fill the gap for fibres too thick or too smooth to latch. The comparative control is the point: bat fur has one hair thickness and those parasites reverted to symmetric claws, so asymmetry is a matched response to substrate spread, not a general improvement. Pull direction selects which of the two hooks loads.

Scale: organism 0.2 to 0.9 mm; proposed brick 20 to 45 mm.

References:
- Louse flies holding on mammals' hair: Comparative functional morphology of specialized attachment devices of ectoparasites (Diptera: Hippoboscoidea) (2022), doi:10.1002/jmor.21523
- Morphology of the wings and attachment apparatus in the evolution of the family Hippoboscidae (Diptera) (2023), doi:10.1111/1749-4877.12786

Notes. OVERLAP: pad_microspine (rows of hooks in a pad) and pad_bristle/pad_pocket for the mixed hook-plus-pad face; the new content is a template rule rather than a new shape - put two hook sizes in one array, and choose them from the substrate's fibre-diameter distribution, because the same family loses the asymmetry when the substrate is uniform. Directly usable for the batch class: terry cloth is bimodal (cut pile vs loop pile), open-cell foam is bimodal (strut vs window), microfibre cloths are bimodal (fibre vs tow), so a single-size hook array underperforms on all three. Yatsuk 2023 gives the second comparative rule: bird parasites have bifid claws, LONG hooks on the pulvilli and long empodial setae, mammal parasites simple claws, SHORT hook lobes and zones of short setae - hook length tracks substrate fibre geometry, and wing reduction / flight loss is what selected for it. FDM EVIDENCE: none - SEM and confocal morphology only, 26 Palearctic species in the comparative study, no printed or robotic model. MEASURED VALUES: none quantitative in either abstract - no force, no claw length, no hair diameter. Bio scale 0.2-0.9 mm is inferred (not reported). Highest confidence in this seed because a mixed-size hook array is trivially printable as one TPU part. No embedded instructions found.
