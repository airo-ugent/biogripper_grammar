---
id: blk_hairy_comb_viscous_entrainment_density
name: Hairy-comb viscous entrainment density
organism: nectar-feeding bats (Phyllostomidae) and honeybee glossal hair rows
structure: A dense comb of flexible filaments carried on a tongue or appendage and
  modelled as a porous hair layer with through-flow between the filaments; a bat tongue
  tip carries mop-like erecting papillae, a bee segment band carries 16-20 bristles.
function: It entrains a film of viscous liquid on being withdrawn from it and releases
  that film when the comb is squeezed or flipped, maximising the volume taken per
  dip. Used by bats for lapping nectar and by bees for loading the glossa.
mechanism: Liquid held in the mat drains between the filaments, and that drainage
  behaves like Darcy-Brinkman flow through a porous layer, so a sparse comb leaks
  its load while a very dense comb adds drag without adding volume. The trade-off
  gives an optimum hair density for uptake. At the scale of a filament row the leakiness
  of the gaps, expressed as gap width over filament size and evaluated at the operating
  Reynolds number, decides whether the array works as a paddle or as a sieve.
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: comb_tooth_height_mm
  min: 8
  max: 25
  unit: mm
  note: bee long bristles 0.172 mm scaled x100; bat papilla size not reported in the
    material I had
- name: comb_tooth_diameter_mm
  min: 1
  max: 3
  unit: mm
  note: bee glossal hairs are a few tens of microns (Edrees 2019); printable floor
    set by one FDM perimeter
- name: gap_over_tooth_diameter
  min: 2
  max: 12
  unit: '-'
  note: the leakiness ratio (G over filament radius in Edrees 2019); the sources give
    the relation, not values, so this sweep is my choice for the template
- name: bristle_density_per_cm2
  min: 28
  max: 110
  unit: count/cm2
  note: set by the 3-6 mm printable pitch; the bee mat is far denser (about 3500/cm2
    derived from 16-20 hairs per 0.30 mm circumference)
- name: optimal_density_boundary
  min: null
  max: null
  unit: '-'
  note: Nasto 2018 shows an optimal hair density exists that maximises uptake but
    the abstract gives no value; the template should sweep to find its own optimum
- name: medium_sugar_concentration_pct_w_w
  min: 25
  max: 55
  unit: '% w/w'
  note: sucrose proxy used in the bee experiments as a stand-in for the viscosity
    of the cleaning medium
- name: comb_length_mm
  min: 50
  max: 100
  unit: mm
  note: chosen so one comb stroke covers a tile face or a pipe bore
references:
- doi: 10.1103/physrevfluids.3.024002
  arxiv: null
  title: Viscous entrainment on hairy surfaces
  year: 2018
  resolved: true
- doi: 10.33745/ijzi.2019.v05i02.006
  arxiv: null
  title: Impact of Soft Drink Feeding on Honeybee Mouth Parts Formation and the Effect
    of Supposed Malformation on the Quality of Gathering Nectar and Pollination
  year: 2019
  resolved: true
- doi: 10.1038/srep15002
  arxiv: null
  title: Energy saving strategies of honeybees in dipping nectar
  year: 2015
  resolved: true
tags:
- brush
- wipe
- capture
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'This is the pitch-and-density law card rather than the erection-flap card:
  it gives a template sweep for a fluid-carrying or fluid-shedding comb (squeegee
  row) and is the one I would attach to pad_bristle. Overlaps the erectable-hair card
  on biology, not on parameter space. Evidence level is uneven and stated: Nasto 2018
  is abstract-only for me (no full text in this seed), and the bat anatomy behind
  it (the mop tongue cited inside Wu 2015) was not fetched and carries no DOI in my
  results, so it is deliberately not cited. bio_scale_mm is the bee hairy-glossa unit,
  not a bat measurement, because no source I read gives a bat dimension. Print scale
  chosen as a 50-100 mm comb that bolts to a fingertip so the tooth pitch stays in
  the printable 3-6 mm band; no printing evidence in any source, so both evidence
  lists are empty and printability is a mechanical argument (vertical tapered teeth,
  1-3 mm wide, are one or two perimeters of TPU or PETG).'
provenance:
  query: honeybee tongue hairs viscous fluid
  seed: s096
  source: openalex
  worker: s096
  batch: 1
---

# Hairy-comb viscous entrainment density

Organism: nectar-feeding bats (Phyllostomidae) and honeybee glossal hair rows.

Structure. A dense comb of flexible filaments carried on a tongue or appendage and modelled as a porous hair layer with through-flow between the filaments; a bat tongue tip carries mop-like erecting papillae, a bee segment band carries 16-20 bristles.

Function. It entrains a film of viscous liquid on being withdrawn from it and releases that film when the comb is squeezed or flipped, maximising the volume taken per dip. Used by bats for lapping nectar and by bees for loading the glossa.

Mechanism. Liquid held in the mat drains between the filaments, and that drainage behaves like Darcy-Brinkman flow through a porous layer, so a sparse comb leaks its load while a very dense comb adds drag without adding volume. The trade-off gives an optimum hair density for uptake. At the scale of a filament row the leakiness of the gaps, expressed as gap width over filament size and evaluated at the operating Reynolds number, decides whether the array works as a paddle or as a sieve.

Scale: organism 1 to 3 mm; proposed brick 50 to 100 mm.

References:
- Viscous entrainment on hairy surfaces (2018), doi:10.1103/physrevfluids.3.024002
- Impact of Soft Drink Feeding on Honeybee Mouth Parts Formation and the Effect of Supposed Malformation on the Quality of Gathering Nectar and Pollination (2019), doi:10.33745/ijzi.2019.v05i02.006
- Energy saving strategies of honeybees in dipping nectar (2015), doi:10.1038/srep15002

Notes. This is the pitch-and-density law card rather than the erection-flap card: it gives a template sweep for a fluid-carrying or fluid-shedding comb (squeegee row) and is the one I would attach to pad_bristle. Overlaps the erectable-hair card on biology, not on parameter space. Evidence level is uneven and stated: Nasto 2018 is abstract-only for me (no full text in this seed), and the bat anatomy behind it (the mop tongue cited inside Wu 2015) was not fetched and carries no DOI in my results, so it is deliberately not cited. bio_scale_mm is the bee hairy-glossa unit, not a bat measurement, because no source I read gives a bat dimension. Print scale chosen as a 50-100 mm comb that bolts to a fingertip so the tooth pitch stays in the printable 3-6 mm band; no printing evidence in any source, so both evidence lists are empty and printability is a mechanical argument (vertical tapered teeth, 1-3 mm wide, are one or two perimeters of TPU or PETG).
