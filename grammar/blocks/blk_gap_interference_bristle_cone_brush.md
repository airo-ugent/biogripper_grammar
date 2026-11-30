---
id: blk_gap_interference_bristle_cone_brush
name: Gap-interference bristle cone brush
organism: 'none (interdental brush head: bristle crown on a stiff core wire, sized
  to an interproximal gap)'
structure: A short cylindrical-to-conical crown of fine bristles standing out roughly
  normal to a stiff core wire, 0.6-1.5 mm across over its working length. The crown
  is the compliant working part and the core wire keeps it from folding over inside
  the gap.
function: It is inserted and stroked through a narrow curved gap between two convex
  surfaces to strip soft deposit from both walls of a space a flat face cannot enter.
  In the tested printed model it removed roughly half to six fifths of an artificial
  plaque film, 49.8-86.4% depending on gap and brush size.
mechanism: The crown is deliberately made larger than the gap it is put into, so the
  bristles bend and still press on both convex walls at once; the deflection, not
  the core, carries the contact. A smaller crown touches only one wall, a much larger
  one cannot seat and the core rubs. Because the bristles are compliant the crown
  conforms to whichever wall it loads, so one stroke cleans both sides, and the yield
  saturates once the reachable deposit is gone.
bio_scale_mm:
- 0.6
- 1.5
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: crown_dia_mm
  min: 0.6
  max: 1.5
  unit: mm
  note: 'six sizes tested as a series: 0.6, 0.7, 0.8, 1.0, 1.2, 1.5 mm'
- name: target_gap_mm
  min: 0.7
  max: 1.2
  unit: mm
  note: the two embrasure gaps printed for the test; this is the dimension the crown
    must be sized against
- name: oversize_at_optimum_mm
  min: 0.3
  max: 0.5
  unit: mm
  note: 'best crown minus gap: 1.2 mm crown in the 0.7 mm gap, 1.5 mm crown in the
    1.2 mm gap'
- name: interference_ratio
  min: 1.25
  max: 1.71
  unit: ratio
  note: crown diameter / gap at the best-cleaning condition; the source data fit a
    near-constant 0.3-0.5 mm oversupply better than a constant ratio
- name: strokes_to_plateau
  min: 5
  max: 9
  unit: cycles
  note: efficacy plateaued after the 5th stroke cycle; extra cycles to the 9th gave
    no statistically substantial gain
- name: cleaning_fraction_pct
  min: 49.8
  max: 86.4
  unit: '%'
  note: image-pixel measure of artificial plaque removed; 86.4% peak in the 0.7 mm
    gap, 75.4% peak in the 1.2 mm gap, 49.8% worst
- name: bristle_d_mm
  min: 0.6
  max: 1.2
  unit: mm
  note: PROPOSED print value only, from the existing pad_bristle template; the source
    gives no bristle diameter (commercial brushes)
- name: crown_length_mm
  min: null
  max: null
  unit: mm
  note: not reported by the source; only the crown diameter series is given
references:
- doi: 10.1186/s12903-022-02451-4
  arxiv: null
  title: Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed
    model base
  year: 2022
  resolved: true
- doi: 10.21203/rs.3.rs-1641488/v1
  arxiv: null
  title: Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed
    model base
  year: 2022
  resolved: true
tags:
- brush
- clean
- reach
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: restates pad_bristle, specifically blk_gap_sized_conical_bristle_interference
  (bristle crown sized to interfere with a gap) and blk_softer_bristles_clean_better_while
  (compliant bristles do the cleaning). Its added value is quantitative, not structural:
  a measured cleaning fraction (49.8-86.4% artificial plaque removed, image-pixel
  scored) as a function of gap (0.7 and 1.2 mm) against a six-step crown diameter
  series (0.6, 0.7, 0.8, 1.0, 1.2, 1.5 mm), with the optimum at 1.2 mm in the 0.7
  mm gap and 1.5 mm in the 1.2 mm gap, i.e. an oversupply of 0.5 mm and 0.3 mm, ratio
  1.71 and 1.25; plateau after 5 stroke cycles, peak 86.4% / 75.4% after 9. No brushing
  force, no peel or shear force, and no bristle modulus is reported, so nothing here
  can be transferred as a load figure. FDM evidence is empty by rule: this seed contains
  no print of a bristle crown at all - the brushes were commercial interdental brushes
  and the only printed object was the plaque substrate, which is carded separately.
  That means the mechanism class ''TPU bristle and lamella arrays with a brushing
  or wiping measurement'' is NOT decided by this seed: it supplies a measurement protocol
  but no filament build. Confidence 0.55 reflects printability risk only (a 0.6-1.5
  mm elastomeric crown in TPU 95A on a printed or inserted core is at the edge of
  FDM resolution, and the library already prints bristles at 0.6-1.2 mm). print_scale_mm
  8-30 mm is the existing pad_bristle brick length envelope, not a source value, because
  the source gives no brush head length - bio_scale_mm 0.6-1.5 mm is therefore the
  reported crown DIAMETER range, the only size axis the abstract states. Actuation:
  the study drives the brush by repeated stroke cycles, so a robotic version needs
  reciprocation (servo stage) or rides the jaw (host_jaw / passive drag). The two
  references are the journal version and the identical preprint of one study; both
  abstracts appeared in the tool results. A third hit in this seed, ''Individually
  Modeled 3D Printed Toothbrush and Interproximal Brush Handle With Name for Patients
  With Limited Manual Dexterity'' (Cureus, doi 10.7759/cureus.27097), returned an
  empty abstract, so it is neither carded nor referenced - it may be worth a manual
  look because it prints brush handles by name. No instructions were embedded in any
  fetched text or tool output.'
provenance:
  query: 3D printed brush
  seed: w012
  source: crossref
  worker: w012
  batch: 4
---

# Gap-interference bristle cone brush

Organism: none (interdental brush head: bristle crown on a stiff core wire, sized to an interproximal gap).

Structure. A short cylindrical-to-conical crown of fine bristles standing out roughly normal to a stiff core wire, 0.6-1.5 mm across over its working length. The crown is the compliant working part and the core wire keeps it from folding over inside the gap.

Function. It is inserted and stroked through a narrow curved gap between two convex surfaces to strip soft deposit from both walls of a space a flat face cannot enter. In the tested printed model it removed roughly half to six fifths of an artificial plaque film, 49.8-86.4% depending on gap and brush size.

Mechanism. The crown is deliberately made larger than the gap it is put into, so the bristles bend and still press on both convex walls at once; the deflection, not the core, carries the contact. A smaller crown touches only one wall, a much larger one cannot seat and the core rubs. Because the bristles are compliant the crown conforms to whichever wall it loads, so one stroke cleans both sides, and the yield saturates once the reachable deposit is gone.

Scale: organism 0.6 to 1.5 mm; proposed brick 8 to 30 mm.

References:
- Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed model base (2022), doi:10.1186/s12903-022-02451-4
- Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed model base (2022), doi:10.21203/rs.3.rs-1641488/v1

Notes. Overlap: restates pad_bristle, specifically blk_gap_sized_conical_bristle_interference (bristle crown sized to interfere with a gap) and blk_softer_bristles_clean_better_while (compliant bristles do the cleaning). Its added value is quantitative, not structural: a measured cleaning fraction (49.8-86.4% artificial plaque removed, image-pixel scored) as a function of gap (0.7 and 1.2 mm) against a six-step crown diameter series (0.6, 0.7, 0.8, 1.0, 1.2, 1.5 mm), with the optimum at 1.2 mm in the 0.7 mm gap and 1.5 mm in the 1.2 mm gap, i.e. an oversupply of 0.5 mm and 0.3 mm, ratio 1.71 and 1.25; plateau after 5 stroke cycles, peak 86.4% / 75.4% after 9. No brushing force, no peel or shear force, and no bristle modulus is reported, so nothing here can be transferred as a load figure. FDM evidence is empty by rule: this seed contains no print of a bristle crown at all - the brushes were commercial interdental brushes and the only printed object was the plaque substrate, which is carded separately. That means the mechanism class 'TPU bristle and lamella arrays with a brushing or wiping measurement' is NOT decided by this seed: it supplies a measurement protocol but no filament build. Confidence 0.55 reflects printability risk only (a 0.6-1.5 mm elastomeric crown in TPU 95A on a printed or inserted core is at the edge of FDM resolution, and the library already prints bristles at 0.6-1.2 mm). print_scale_mm 8-30 mm is the existing pad_bristle brick length envelope, not a source value, because the source gives no brush head length - bio_scale_mm 0.6-1.5 mm is therefore the reported crown DIAMETER range, the only size axis the abstract states. Actuation: the study drives the brush by repeated stroke cycles, so a robotic version needs reciprocation (servo stage) or rides the jaw (host_jaw / passive drag). The two references are the journal version and the identical preprint of one study; both abstracts appeared in the tool results. A third hit in this seed, 'Individually Modeled 3D Printed Toothbrush and Interproximal Brush Handle With Name for Patients With Limited Manual Dexterity' (Cureus, doi 10.7759/cureus.27097), returned an empty abstract, so it is neither carded nor referenced - it may be worth a manual look because it prints brush handles by name. No instructions were embedded in any fetched text or tool output.
