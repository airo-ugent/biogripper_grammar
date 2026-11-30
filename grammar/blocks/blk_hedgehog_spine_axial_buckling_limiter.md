---
id: blk_hedgehog_spine_axial_buckling_limiter
name: Hedgehog spine axial bending energy absorber
organism: Erinaceidae (hedgehogs), dorsal spines; the 1986 abstract compares them
  with porcupine quills (Hystrix); no hedgehog species is named in what I read
structure: Short keratin spines on the back. The 1986 abstract says the spines have
  an internal morphology that delays local buckling; the 2022 title names a porous
  morphology and graded materials. Wall, septa and core dimensions were not in what
  I read.
function: Acts mainly as a shock absorber that stores or dissipates impact energy
  when the animal falls from a height (1986 abstract); keeping enemies away is described
  as incidental.
mechanism: 'The spines are as short as possible while still able to bend when loaded
  axially, so an end load makes the whole spine bend (column bending) instead of crushing
  it. The internal morphology delays the onset of local buckling of the wall, so the
  spine stays in global bending longer and absorbs more mechanical energy. Porcupine
  quills are the opposite design: long but stiff against axial bending, and made to
  break at the tip. Neither source read reports a force-displacement curve, so a flat
  force plateau, the property a force-capping wrist or pad would need, is not shown;
  it is an inference from post-buckling column behaviour.'
bio_scale_mm:
- 1.0
- 25.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: column_len_mm
  min: 10
  max: 40
  unit: mm
  note: 'proposed: free length of one printed column between two plates'
- name: column_d_mm
  min: 1.5
  max: 6
  unit: mm
  note: 'proposed: outer diameter; with length sets the slenderness and the Euler
    load'
- name: wall_t_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: 'proposed: wall of a hollow column, at least two 0.4 mm lines'
- name: septum_pitch_mm
  min: 2
  max: 10
  unit: mm
  note: 'proposed: spacing of internal transverse walls that delay local buckling;
    the sources read give no spacing'
- name: column_count
  min: 3
  max: 12
  unit: count
  note: 'proposed: columns in a ring between two disks'
- name: material
  min: null
  max: null
  unit: enum
  note: 'proposed: tpu95a or petg'
references:
- doi: 10.1111/j.1469-7998.1986.tb03620.x
  arxiv: null
  title: Mechanical design of hedgehog spines and porcupine quills
  year: 1986
  resolved: true
- doi: 10.1016/j.actbio.2022.05.027
  arxiv: null
  title: Porous morphology and graded materials endow hedgehog spines with impact
    resistance and structural stability
  year: 2022
  resolved: true
tags:
- stiffen
- conform
confidence: 0.4
status: parked
restricted: false
notes: 'Written by the brick-curator (Claude Opus 5.5) on 2026-11-14 from the proposal
  in docs/decisions/2026-11-14-bio-source-audit.md (step 3, my own search), placed
  in batch 5 so that scout verify covers it. What was read: 10.1111/j.1469-7998.1986.tb03620.x
  (Vincent and Owers), abstract only (OpenAlex record; full text paywalled). 10.1016/j.actbio.2022.05.027,
  title and Crossref record only (paywalled, no abstract in OpenAlex or Crossref;
  Semantic Scholar rate-limited). The audit entry''s sentence that transverse diaphragms
  and longitudinal stiffeners delay buckling in the 2022 paper is not confirmed by
  anything I read today; this card does not rely on it. bio_scale_mm 1 to 25 is my
  estimate (spine diameter to spine length), not from the sources. All parameters
  are proposed for a printed column; none is measured. No printed or robotic build
  is in these sources. Unpark evidence: a force-displacement curve with a plateau,
  from the full texts or a printed TPU or PETG column coupon. Overlaps: pad_core buckling_post
  core and wrist_buckle_ring (buckling force caps, engineered sources); blk_proleg_flexural_buckling_spine_pad
  and blk_sea_urchin_spine_crush_plateau were rejected as sources in the audit. Searches:
  OpenAlex, Crossref and Semantic Scholar on hedgehog spine mechanics. No embedded
  instructions were found in the fetched records.'
provenance:
  query: mechanical design of hedgehog spines
  seed: x02
  source: openalex
  worker: opus-curator
  agent: brick-curator
  batch: 5
---

# Hedgehog spine axial bending energy absorber

Organism: Erinaceidae (hedgehogs), dorsal spines; the 1986 abstract compares them with porcupine quills (Hystrix); no hedgehog species is named in what I read.

Structure. Short keratin spines on the back. The 1986 abstract says the spines have an internal morphology that delays local buckling; the 2022 title names a porous morphology and graded materials. Wall, septa and core dimensions were not in what I read.

Function. Acts mainly as a shock absorber that stores or dissipates impact energy when the animal falls from a height (1986 abstract); keeping enemies away is described as incidental.

Mechanism. The spines are as short as possible while still able to bend when loaded axially, so an end load makes the whole spine bend (column bending) instead of crushing it. The internal morphology delays the onset of local buckling of the wall, so the spine stays in global bending longer and absorbs more mechanical energy. Porcupine quills are the opposite design: long but stiff against axial bending, and made to break at the tip. Neither source read reports a force-displacement curve, so a flat force plateau, the property a force-capping wrist or pad would need, is not shown; it is an inference from post-buckling column behaviour.

Scale: organism 1 to 25 mm; proposed brick 10 to 60 mm.

References:
- Mechanical design of hedgehog spines and porcupine quills (1986), doi:10.1111/j.1469-7998.1986.tb03620.x
- Porous morphology and graded materials endow hedgehog spines with impact resistance and structural stability (2022), doi:10.1016/j.actbio.2022.05.027

Notes. Written by the brick-curator (Claude Opus 5.5) on 2026-11-14 from the proposal in docs/decisions/2026-11-14-bio-source-audit.md (step 3, my own search), placed in batch 5 so that scout verify covers it. What was read: 10.1111/j.1469-7998.1986.tb03620.x (Vincent and Owers), abstract only (OpenAlex record; full text paywalled). 10.1016/j.actbio.2022.05.027, title and Crossref record only (paywalled, no abstract in OpenAlex or Crossref; Semantic Scholar rate-limited). The audit entry's sentence that transverse diaphragms and longitudinal stiffeners delay buckling in the 2022 paper is not confirmed by anything I read today; this card does not rely on it. bio_scale_mm 1 to 25 is my estimate (spine diameter to spine length), not from the sources. All parameters are proposed for a printed column; none is measured. No printed or robotic build is in these sources. Unpark evidence: a force-displacement curve with a plateau, from the full texts or a printed TPU or PETG column coupon. Overlaps: pad_core buckling_post core and wrist_buckle_ring (buckling force caps, engineered sources); blk_proleg_flexural_buckling_spine_pad and blk_sea_urchin_spine_crush_plateau were rejected as sources in the audit. Searches: OpenAlex, Crossref and Semantic Scholar on hedgehog spine mechanics. No embedded instructions were found in the fetched records.
