---
id: blk_lower_mandible_cradle_for_loose_lining
name: Lower-mandible cradle for loose lining
organism: Cyanistes caeruleus (Eurasian blue tit) and other cavity-nesting passerines
structure: The lower mandible acts as a shallow dished cradle under a load of loose
  feathers, hair and plant down, with the upper mandible closing lightly at the sides
  to keep the load on. The same beak then presses and pats the load into place inside
  the cup.
function: Cavity and cup nesters collect soft lining and place it inside the nest,
  where it insulates eggs and chicks; blue tits additionally lay large conspicuous
  feathers on top of the lining, which makes prospecting rival flycatchers hesitate
  at the box entrance. The media is bulky, very light and not graspable by force.
mechanism: A wide, dished, low-friction cradle carries a bulky light load between
  the tips with no force grip at all, so release is only a matter of opening and tipping.
  Feather barbs snag on the cradle walls and resist sliding sideways, yet slide free
  along the beak axis, giving a clean one-direction deposit. Repeated press-and-pat
  strokes spread the lining into a thin even layer instead of a lump.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: scoop inner width
  min: 20
  max: 60
  unit: mm
  note: must span a folded cloth and a sponge nib; design range
- name: scoop inner length
  min: 30
  max: 90
  unit: mm
  note: cradle length ahead of the hinge
- name: dish depth
  min: 4
  max: 18
  unit: mm
  note: deep enough that a light load stays in on the approach, shallow enough to
    release by tipping
- name: wall thickness
  min: 1
  max: 3
  unit: mm
  note: thin shell keeps the carried-to-payload ratio low
- name: cradle curvature radius
  min: 25
  max: 150
  unit: mm
  note: match to the concave bowl and convex pipe targets; printable as a variable
    in one template
- name: side lip height
  min: 3
  max: 12
  unit: mm
  note: the light upper-mandible equivalent that keeps the load on sideways
- name: barb-catching surface pitch
  min: 0.5
  max: 2.5
  unit: mm
  note: 'fine transverse texture in the dish: holds sideways, releases axially'
- name: release tilt
  min: 5
  max: 45
  unit: deg
  note: wrist rotation needed to dump the load
references:
- doi: 10.1111/eth.13501
  arxiv: null
  title: Intrusion of birds into nest cavities depends on the presence of feathers
    in the cavity and not on species of nest owner
  year: 2024
  resolved: true
- doi: 10.3389/fevo.2020.566018
  arxiv: null
  title: 'Climate as an Evolutionary Driver of Nest Morphology in Birds: A Review'
  year: 2020
  resolved: true
- doi: 10.1098/rstb.2022.0157
  arxiv: null
  title: 'Bird nest building: visions for the future'
  year: 2023
  resolved: true
tags:
- grasp
- capture
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'The scoop half of media handling: carry a bulky low-density load (loose cloth,
  sponge, fibre bundle, cleaning media) between open tips on a dished cradle and deposit
  it without a force grip, then pat it flat. Perez 2020 is the source that framing
  comes from - birds collect feathers, plant down and fur to cover the inner cup,
  and lining is defined as material with no structural function that is placed within
  the nest, quantified by weight, so it is carried and positioned rather than built.
  Slagsvold 2024 (10.1111/eth.13501) supplies the feather-placement act (blue tops
  lay large conspicuous feathers on top of the nest, and flycatchers hesitate only
  when feathers are present) - its relevance here is the deposit action and the fact
  that a loose feather load stays where it is placed, not the anti-predator function.
  OVERLAP: nothing existing scoops - palm (blk_brittle_star_disc) is a hub, tip_bistable
  (blk_venus_flytrap) snaps shut rather than cradles; shares the concave-geometry
  variable with the S2 concave-bowl target set, so the same curvature parameter may
  serve both. EVIDENCE GAPS: no printing anywhere in this set, and the sources report
  no scoop dimensions; every parameter is a design range. bio_scale_mm [10,25] estimated
  for a passerine beak used as a cradle. print_scale_mm 40-110 chosen so the dish
  holds a real cloth bundle while staying under 150 mm. PRINT ARGUMENT: a shallow
  dish with 1-3 mm walls and a 3-12 mm lip prints support-free in PETG or PLA at 45
  degrees or steeper, and the barb texture is a 0.5-2.5 mm wall feature, not a separate
  part - hence the higher confidence. DOUBT: the axial-release claim is inference
  from feather barbule structure, not measured in any cited paper.'
provenance:
  query: bird beak nest material manipulation
  seed: s182
  source: openalex
  worker: s182
  batch: 1
---

# Lower-mandible cradle for loose lining

Organism: Cyanistes caeruleus (Eurasian blue tit) and other cavity-nesting passerines.

Structure. The lower mandible acts as a shallow dished cradle under a load of loose feathers, hair and plant down, with the upper mandible closing lightly at the sides to keep the load on. The same beak then presses and pats the load into place inside the cup.

Function. Cavity and cup nesters collect soft lining and place it inside the nest, where it insulates eggs and chicks; blue tits additionally lay large conspicuous feathers on top of the lining, which makes prospecting rival flycatchers hesitate at the box entrance. The media is bulky, very light and not graspable by force.

Mechanism. A wide, dished, low-friction cradle carries a bulky light load between the tips with no force grip at all, so release is only a matter of opening and tipping. Feather barbs snag on the cradle walls and resist sliding sideways, yet slide free along the beak axis, giving a clean one-direction deposit. Repeated press-and-pat strokes spread the lining into a thin even layer instead of a lump.

Scale: organism 10 to 25 mm; proposed brick 40 to 110 mm.

References:
- Intrusion of birds into nest cavities depends on the presence of feathers in the cavity and not on species of nest owner (2024), doi:10.1111/eth.13501
- Climate as an Evolutionary Driver of Nest Morphology in Birds: A Review (2020), doi:10.3389/fevo.2020.566018
- Bird nest building: visions for the future (2023), doi:10.1098/rstb.2022.0157

Notes. The scoop half of media handling: carry a bulky low-density load (loose cloth, sponge, fibre bundle, cleaning media) between open tips on a dished cradle and deposit it without a force grip, then pat it flat. Perez 2020 is the source that framing comes from - birds collect feathers, plant down and fur to cover the inner cup, and lining is defined as material with no structural function that is placed within the nest, quantified by weight, so it is carried and positioned rather than built. Slagsvold 2024 (10.1111/eth.13501) supplies the feather-placement act (blue tops lay large conspicuous feathers on top of the nest, and flycatchers hesitate only when feathers are present) - its relevance here is the deposit action and the fact that a loose feather load stays where it is placed, not the anti-predator function. OVERLAP: nothing existing scoops - palm (blk_brittle_star_disc) is a hub, tip_bistable (blk_venus_flytrap) snaps shut rather than cradles; shares the concave-geometry variable with the S2 concave-bowl target set, so the same curvature parameter may serve both. EVIDENCE GAPS: no printing anywhere in this set, and the sources report no scoop dimensions; every parameter is a design range. bio_scale_mm [10,25] estimated for a passerine beak used as a cradle. print_scale_mm 40-110 chosen so the dish holds a real cloth bundle while staying under 150 mm. PRINT ARGUMENT: a shallow dish with 1-3 mm walls and a 3-12 mm lip prints support-free in PETG or PLA at 45 degrees or steeper, and the barb texture is a 0.5-2.5 mm wall feature, not a separate part - hence the higher confidence. DOUBT: the axial-release claim is inference from feather barbule structure, not measured in any cited paper.
