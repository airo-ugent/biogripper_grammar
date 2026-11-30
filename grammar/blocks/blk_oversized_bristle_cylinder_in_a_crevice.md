---
id: blk_oversized_bristle_cylinder_in_a_crevice
name: Oversized bristle cylinder in a crevice
organism: none (cylindrical interdental brush of nylon filaments, four ISO sizes,
  versus a conical interdental pick moulded with elastomeric fingers)
structure: A brush whose filament cylinder is deliberately one size larger than the
  1.0-1.3 mm slot it is pushed into, so the filaments splay against both walls; the
  elastomeric alternative is a cone of moulded rubber fingers with no splaying elements.
function: Scours debris off two facing walls inside a narrow gap that a flat brush
  face cannot reach - the standard interdental cleaning task, reproduced as a repeatable
  bench test.
mechanism: 'Interference fit converts insertion into wall contact: the filament cylinder
  drags along both surfaces and cleans 58.3% of a stained gap in ten machine cycles
  at only 0.6 N, while the rubber-finger cone needs 0.8 N and still cleans just 18.4%.
  Fit matters more than material - cleaning fraction tracked how well the cylinder
  size matched the gap, and the highest forces were recorded for the elastomeric pick
  in the smallest gap. Gap cross-section shape also sets the result: a triangular
  (two-wall line contact) gap cleaned significantly better than concave or convex
  ones for both tools.'
bio_scale_mm:
- 1.0
- 1.3
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: gap_width_mm
  min: 1.0
  max: 1.3
  unit: mm
  note: three gap sizes reproduced as specimens
- name: bristle_cylinder_oversize
  min: null
  max: null
  unit: mm
  note: the effective variable - four ISO 1-4 cylinder sizes fitted to the same gaps;
    the source gives ISO codes, not diameters
- name: cleaning_fraction_pct
  min: 18.4
  max: 58.3
  unit: '%'
  note: mean cleaned area +/- 14.9% for the nylon cylinder versus +/- 10.1% for the
    elastomeric cone, ten cycles
- name: insertion_force_N
  min: 0.6
  max: 0.8
  unit: N
  note: 0.6 +/- 0.4 N cylinder, 0.8 +/- 0.5 N elastomeric pick, measured on a load
    cell
- name: cycle_count
  min: 10
  max: 10
  unit: cycles
  note: standardised computer-aided ten cycles per site
- name: gap_cross_section
  min: null
  max: null
  unit: shape
  note: isosceles-triangle, concave and convex walls; triangle cleaned best for both
    tools
references:
- doi: 10.1186/s12903-021-01558-4
  arxiv: null
  title: In vitro comparison of cleaning efficacy and force of cylindric interdental
    brush versus an interdental rubber pick
  year: 2021
  resolved: true
tags:
- brush
- clean
- reach
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'All numbers above are from Graetz/Schoepke/Rabe/Schorr 2021, BMC Oral Health
  (abstract read in full). The 3D printing in this paper is the counter-geometry,
  not the brush: interdental tooth surfaces were printed on a Form 2 (Formlabs, resin/SLA)
  and matched to isosceles-triangle, concave and convex pairs at 1.0, 1.1 and 1.3
  mm gaps, with pre/post photographs subtracted digitally. Because no source printed
  a version of the bristle mechanism, other_print_evidence is left empty; the resin
  prints are recorded here as a ready-made test rig we can copy (a printed gap specimen
  plus a load cell gives cleaning fraction % and insertion force N). The elastomeric
  fingers are the closest non-printed analogue of a cast TPU lamella cone, and they
  lost to splaying filaments at 3x the force - useful negative result against a soft-finger
  brick. Overlap: pad_bristle, specifically blk_gap_sized_conical_bristle_interference
  (same interference-fit idea) and blk_softer_bristles_clean_better_while (this seed''s
  evidence says the softer element cleaned worse in a confined gap, a qualification
  worth recording); this card adds measured cleaning fraction %, insertion force N
  and the cross-section-shape effect. print_scale_mm 20-60 mm is a crevice-cleaning
  bristle sleeve on a fingertip: keep the splaying element at 0.4-1.2 mm filament
  scale inside that envelope, as pad_bristle already templates.'
provenance:
  query: brush cleaning force bristle bending
  seed: w009
  source: openalex
  worker: w009
  batch: 4
---

# Oversized bristle cylinder in a crevice

Organism: none (cylindrical interdental brush of nylon filaments, four ISO sizes, versus a conical interdental pick moulded with elastomeric fingers).

Structure. A brush whose filament cylinder is deliberately one size larger than the 1.0-1.3 mm slot it is pushed into, so the filaments splay against both walls; the elastomeric alternative is a cone of moulded rubber fingers with no splaying elements.

Function. Scours debris off two facing walls inside a narrow gap that a flat brush face cannot reach - the standard interdental cleaning task, reproduced as a repeatable bench test.

Mechanism. Interference fit converts insertion into wall contact: the filament cylinder drags along both surfaces and cleans 58.3% of a stained gap in ten machine cycles at only 0.6 N, while the rubber-finger cone needs 0.8 N and still cleans just 18.4%. Fit matters more than material - cleaning fraction tracked how well the cylinder size matched the gap, and the highest forces were recorded for the elastomeric pick in the smallest gap. Gap cross-section shape also sets the result: a triangular (two-wall line contact) gap cleaned significantly better than concave or convex ones for both tools.

Scale: organism 1 to 1.3 mm; proposed brick 20 to 60 mm.

References:
- In vitro comparison of cleaning efficacy and force of cylindric interdental brush versus an interdental rubber pick (2021), doi:10.1186/s12903-021-01558-4

Notes. All numbers above are from Graetz/Schoepke/Rabe/Schorr 2021, BMC Oral Health (abstract read in full). The 3D printing in this paper is the counter-geometry, not the brush: interdental tooth surfaces were printed on a Form 2 (Formlabs, resin/SLA) and matched to isosceles-triangle, concave and convex pairs at 1.0, 1.1 and 1.3 mm gaps, with pre/post photographs subtracted digitally. Because no source printed a version of the bristle mechanism, other_print_evidence is left empty; the resin prints are recorded here as a ready-made test rig we can copy (a printed gap specimen plus a load cell gives cleaning fraction % and insertion force N). The elastomeric fingers are the closest non-printed analogue of a cast TPU lamella cone, and they lost to splaying filaments at 3x the force - useful negative result against a soft-finger brick. Overlap: pad_bristle, specifically blk_gap_sized_conical_bristle_interference (same interference-fit idea) and blk_softer_bristles_clean_better_while (this seed's evidence says the softer element cleaned worse in a confined gap, a qualification worth recording); this card adds measured cleaning fraction %, insertion force N and the cross-section-shape effect. print_scale_mm 20-60 mm is a crevice-cleaning bristle sleeve on a fingertip: keep the splaying element at 0.4-1.2 mm filament scale inside that envelope, as pad_bristle already templates.
