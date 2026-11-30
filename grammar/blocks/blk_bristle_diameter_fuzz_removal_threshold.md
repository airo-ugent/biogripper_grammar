---
id: blk_bristle_diameter_fuzz_removal_threshold
name: Bristle diameter fuzz-removal threshold
organism: Actinidia deliciosa (kiwifruit), loose surface trichomes on the fruit skin,
  brushed by polypropylene bristles
structure: The fruit carries a coat of weakly attached hairs (about 0.1 g removable
  per fruit) on living skin; the tool is an array of plain polypropylene bristles
  at four diameters, 0.25, 0.30, 0.50 and 0.60 mm, the coarser ones also made longer.
function: Brushing strips the hairs to make the fruit marketable. Beyond a threshold
  it also lifts surface tissue particles, and the wounding shows up afterwards as
  higher ethylene, higher soluble solids and lower firmness during four days at 4
  C - the fruit ages faster.
mechanism: 'What reaches the skin is the bristle''s resistance to bending, which depends
  on diameter AND length together: the 0.60 mm bristle was softer (0.85 N) than the
  0.50 mm one (2 N) because it was longer. The two finest bristles removed only the
  hairs; the coarser ones removed 12% more material including epidermal tissue, so
  contact pressure, not stroke count, decides whether a brush cleans or abrades. The
  AFM analogue gives the same rule one scale down: a bristle tip with small curvature
  radius cleaned dry particles off a contact surface better than a large worn face,
  with plastic tips deforming plastically before glass ones at the same load.'
bio_scale_mm:
- 0.25
- 0.6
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
- name: bristle_diameter_mm
  min: 0.25
  max: 0.6
  unit: mm
  note: four commercial polypropylene bristle diameters tested
- name: bristle_bending_resistance_N
  min: 0.85
  max: 2.0
  unit: N
  note: 0.85 N for the 0.60 mm bristle and 2 N for the 0.50 mm bristle - the thicker
    but longer bristle is the softer one
- name: trichome_removed_mass_g
  min: 0.1
  max: 0.1
  unit: g
  note: per fruit, removed by the two finest bristles
- name: extra_material_removed_pct
  min: 12
  max: 12
  unit: '%'
  note: additional removal by coarse bristles, including surface tissue particles
- name: bristle_length_effect
  min: null
  max: null
  unit: mm
  note: length reported only relatively ('greater length'), no absolute value - print
    templates should span length explicitly
- name: tip_curvature_radius_um
  min: 5
  max: 10
  unit: um
  note: 'from the AFM counterpart study: sphere radius glued to a k = 576.7 N/m stainless
    cantilever; smaller radius cleaned a 50 x 50 um contact better'
references:
- doi: 10.21273/hortsci.30.3.566
  arxiv: null
  title: Ripening of Kiwifruit following Simulated Brushing with Commercial Brushes
  year: 1995
  resolved: true
- doi: 10.1109/emap.2006.4430644
  arxiv: null
  title: Cleaning of Dust between Interactive Contact Surfaces by Applied Normal Load
    of Artificial Stainless-Cantilever in AFM
  year: 2006
  resolved: true
tags:
- brush
- clean
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Both sources read by abstract only (full texts were not in the hits folder).
  Massantini/Lanzarotta/Botondi/Mencarelli 1995 (HortScience 30(3):566) supplies the
  load values and the damage threshold; Choi/Horie/Ando 2006 (IEEE EMAP) supplies
  the tip-radius rule at micro scale, so its µm bracket is included as a parameter
  only to say ''sharper tip, higher contact pressure, better cleaning'' - the mechanism
  is scale-invariant but the printed version uses a 0.4 mm nozzle tip or a lamella
  edge, not 5 um. bio_scale_mm is the tool-side contact scale the source actually
  reports (bristle diameters); no fruit or trichome dimension is given, so treat the
  bracket as the contact element, not the organism. The brick this proposes: a graded
  TPU lamella brush whose bending resistance is tuned by length first and tip section
  second, so it strips lint, hair and fuzz from a surface without taking the substrate
  with it - the same trade the kiwifruit growers hit. Overlap: pad_bristle, closest
  to blk_softer_bristles_clean_better_while; this card adds bristle bending resistance
  in N against diameter, a quantified abrasion threshold (12% extra tissue removal),
  and the AFM tip-curvature argument. No FDM or other print evidence in either source.'
provenance:
  query: brush cleaning force bristle bending
  seed: w009
  source: openalex
  worker: w009
  batch: 4
---

# Bristle diameter fuzz-removal threshold

Organism: Actinidia deliciosa (kiwifruit), loose surface trichomes on the fruit skin, brushed by polypropylene bristles.

Structure. The fruit carries a coat of weakly attached hairs (about 0.1 g removable per fruit) on living skin; the tool is an array of plain polypropylene bristles at four diameters, 0.25, 0.30, 0.50 and 0.60 mm, the coarser ones also made longer.

Function. Brushing strips the hairs to make the fruit marketable. Beyond a threshold it also lifts surface tissue particles, and the wounding shows up afterwards as higher ethylene, higher soluble solids and lower firmness during four days at 4 C - the fruit ages faster.

Mechanism. What reaches the skin is the bristle's resistance to bending, which depends on diameter AND length together: the 0.60 mm bristle was softer (0.85 N) than the 0.50 mm one (2 N) because it was longer. The two finest bristles removed only the hairs; the coarser ones removed 12% more material including epidermal tissue, so contact pressure, not stroke count, decides whether a brush cleans or abrades. The AFM analogue gives the same rule one scale down: a bristle tip with small curvature radius cleaned dry particles off a contact surface better than a large worn face, with plastic tips deforming plastically before glass ones at the same load.

Scale: organism 0.25 to 0.6 mm; proposed brick 20 to 60 mm.

References:
- Ripening of Kiwifruit following Simulated Brushing with Commercial Brushes (1995), doi:10.21273/hortsci.30.3.566
- Cleaning of Dust between Interactive Contact Surfaces by Applied Normal Load of Artificial Stainless-Cantilever in AFM (2006), doi:10.1109/emap.2006.4430644

Notes. Both sources read by abstract only (full texts were not in the hits folder). Massantini/Lanzarotta/Botondi/Mencarelli 1995 (HortScience 30(3):566) supplies the load values and the damage threshold; Choi/Horie/Ando 2006 (IEEE EMAP) supplies the tip-radius rule at micro scale, so its µm bracket is included as a parameter only to say 'sharper tip, higher contact pressure, better cleaning' - the mechanism is scale-invariant but the printed version uses a 0.4 mm nozzle tip or a lamella edge, not 5 um. bio_scale_mm is the tool-side contact scale the source actually reports (bristle diameters); no fruit or trichome dimension is given, so treat the bracket as the contact element, not the organism. The brick this proposes: a graded TPU lamella brush whose bending resistance is tuned by length first and tip section second, so it strips lint, hair and fuzz from a surface without taking the substrate with it - the same trade the kiwifruit growers hit. Overlap: pad_bristle, closest to blk_softer_bristles_clean_better_while; this card adds bristle bending resistance in N against diameter, a quantified abrasion threshold (12% extra tissue removal), and the AFM tip-curvature argument. No FDM or other print evidence in either source.
