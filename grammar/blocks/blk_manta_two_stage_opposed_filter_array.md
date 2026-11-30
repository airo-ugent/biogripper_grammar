---
id: blk_manta_two_stage_opposed_filter_array
name: Manta two-stage opposed filter array
organism: Mobulidae (Manta birostris, Mobula tarapacana)
structure: 'A single apparatus with two louver fields in series along one flow path:
  a spoiler-oriented anterior field followed by a wing-oriented posterior field, both
  carried on modified gill rakers as long parallel arrays of leaf-like lobes. Mobula
  tarapacana keeps the identical layout with apertures roughly four times wider, so
  the arrangement persists as species change absolute size.'
function: Water leaving the mouth passes an aperture whose vanes tilt one way and
  then an aperture whose vanes tilt the other, which holds near-neutrally-buoyant
  prey smaller than either aperture while keeping hydrodynamic resistance low enough
  not to break the animal's energy budget. Neither field alone reaches that combination
  of capture and permeability.
mechanism: The first field's edges ricochet most solids back into the freestream;
  the second field, mounted reversed, intercepts by direct contact the particles the
  first field let through, again with elastic rebound instead of sticking. Both apertures
  hold a recirculating vortex shed from the lobe edge, so the through-flow feeding
  the next stage also clears debris from that stage's edges. Because nothing on either
  stage is adhesive, the retained load stays mobile and can be carried away by the
  cross-flow above the array.
bio_scale_mm:
- 0.34
- 1.36
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Both lobe orientations were tested as 3D-printed models in the same flow tank, though
  not printed as one two-stage assembly; print process not stated, Divi 2018
actuation:
- passive
- host_jaw
parameters:
- name: aperture pitch across the two species
  min: 0.34
  max: 1.36
  unit: mm
  note: M. birostris 0.34 mm; M. tarapacana reported with pore sizes approximately
    four times larger (max is my arithmetic on that factor)
- name: number of opposed stages in the flow path
  min: 2
  max: 2
  unit: stages
  note: anterior spoiler field plus posterior wing field, both in one unidirectional
    path
- name: spacing between the two louver fields
  min: null
  max: null
  unit: mm
  note: not reported in the text available; free parameter for a printed template,
    propose one to two pitches
- name: series flow resistance of the pair
  min: 1161
  max: 2834
  unit: Pa*s/m
  note: my sum of the per-orientation CFD values (1673 + 1161); the source reports
    the orientations separately, not the pair, so read the max as an estimate
- name: freestream velocity through the stages
  min: 0.05
  max: 0.7
  unit: m/s
  note: onset of high capture above 0.300 m/s in both orientations
- name: Reynolds number per stage
  min: 900
  max: 1075
  unit: null
  note: each stage must stay above the ricochet threshold, which constrains how finely
    the two-stage pitch can be printed at a given through-flow
references:
- doi: 10.1126/sciadv.aat9533
  arxiv: null
  title: Manta rays feed using ricochet separation, a novel nonclogging filtration
    mechanism
  year: 2018
  resolved: true
tags:
- capture
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Assembly-level card: in the animal the two fields share ONE unidirectional
  flow, so the obvious brick reading - one opposed pair that captures on both halves
  of a back-and-forth wiping stroke - is my design inference and is not demonstrated
  in the source; that is why confidence is 0.5 and why the stage spacing is left null.
  Overlap: supersedes nothing in bricks.json (no debris-capture brick exists) and
  is the stackable version of the two single-orientation cards above, so if the curator
  keeps only one of the three, keep the wing card. No published print of a two-stage
  mobulid array, and the source''s single 3D model is unstated-process, so fdm_evidence
  stays empty here too. print_scale_mm 60-110 mm is my own choice: two louver stages
  plus their mounts fit a finger segment rather than a fingertip pad. No embedded
  instructions in the fetched text beyond the banner.'
provenance:
  query: manta ray filtration cross-step
  seed: s099
  source: s2
  worker: s099
  batch: 1
---

# Manta two-stage opposed filter array

Organism: Mobulidae (Manta birostris, Mobula tarapacana).

Structure. A single apparatus with two louver fields in series along one flow path: a spoiler-oriented anterior field followed by a wing-oriented posterior field, both carried on modified gill rakers as long parallel arrays of leaf-like lobes. Mobula tarapacana keeps the identical layout with apertures roughly four times wider, so the arrangement persists as species change absolute size.

Function. Water leaving the mouth passes an aperture whose vanes tilt one way and then an aperture whose vanes tilt the other, which holds near-neutrally-buoyant prey smaller than either aperture while keeping hydrodynamic resistance low enough not to break the animal's energy budget. Neither field alone reaches that combination of capture and permeability.

Mechanism. The first field's edges ricochet most solids back into the freestream; the second field, mounted reversed, intercepts by direct contact the particles the first field let through, again with elastic rebound instead of sticking. Both apertures hold a recirculating vortex shed from the lobe edge, so the through-flow feeding the next stage also clears debris from that stage's edges. Because nothing on either stage is adhesive, the retained load stays mobile and can be carried away by the cross-flow above the array.

Scale: organism 0.34 to 1.36 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Both lobe orientations were tested as 3D-printed models in the same flow tank, though not printed as one two-stage assembly; print process not stated, Divi 2018

References:
- Manta rays feed using ricochet separation, a novel nonclogging filtration mechanism (2018), doi:10.1126/sciadv.aat9533

Notes. Assembly-level card: in the animal the two fields share ONE unidirectional flow, so the obvious brick reading - one opposed pair that captures on both halves of a back-and-forth wiping stroke - is my design inference and is not demonstrated in the source; that is why confidence is 0.5 and why the stage spacing is left null. Overlap: supersedes nothing in bricks.json (no debris-capture brick exists) and is the stackable version of the two single-orientation cards above, so if the curator keeps only one of the three, keep the wing card. No published print of a two-stage mobulid array, and the source's single 3D model is unstated-process, so fdm_evidence stays empty here too. print_scale_mm 60-110 mm is my own choice: two louver stages plus their mounts fit a finger segment rather than a fingertip pad. No embedded instructions in the fetched text beyond the banner.
