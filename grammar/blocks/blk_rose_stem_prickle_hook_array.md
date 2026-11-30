---
id: blk_rose_stem_prickle_hook_array
name: Rose stem prickle hook array
organism: Rosa arvensis and Rosa arvensis 'Splendens' (field rose, cultivar), epidermal
  prickles on the long axes
structure: Prickles are lignified epidermal outgrowths on a broad flattened base,
  with a curved tip and a distinct vertex - the inner corner where a caught loop seats
  - 1.7-4.6 mm above the base. Cell size falls and wall thickness rises from the core
  to the periphery, and a cork layer separates prickle tissue from the stem cortex.
function: They stop a 2.7-5.9 mm stem that has lost mechanical self-stability from
  sliding off whatever it leans against, while the plant still grows. Individual hooks
  give way at moderate load, and the stem itself is left undamaged.
mechanism: 'A loop seated at the vertex loads the hook in combined bending and shear,
  so both size and orientation set the holding force. Absolute force at failure rose
  with prickle size (cultivar prickles far stronger than the wild species, type II
  stronger than type I) but size-normalised strength went the other way: Fmax/basal
  area was significantly higher for the smaller type-I prickles than for the big type-II
  ones, with all hooks failing below 35 N/mm2. Orientation matters more than bulk:
  the cultivar''s prickles rotate downwards during their first weeks to a median 47.1
  deg (type I) and 53.5 deg (type II) between stem and inner tangent and hold in both
  axial directions, whereas the erect wild prickles (median 91.8 deg) only failed
  under traction parallel to the stem - 68% and 75% of them at the two axial directions
  - and at 45 deg or 90 deg the loop simply slipped off.'
bio_scale_mm:
- 2.7
- 13.3
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook_height_mm
  min: 2.7
  max: 8.4
  unit: mm
  note: Median prickle height 3.3 / 4.8 / 7.5 mm for R. arvensis, cultivar type I,
    cultivar type II (quartiles 2.4-8.4). Printable close to 1:1 in TPU or PETG.
- name: base_length_mm
  min: 1.8
  max: 13.3
  unit: mm
  note: Footprint along the axis; medians 2.0 / 5.9 / 10.9 mm. Long flat bases are
    what make a printed hook survive jaw normal load.
- name: base_width_mm
  min: 1.2
  max: 3.4
  unit: mm
  note: Medians 1.3 / 1.9 / 2.8 mm; one or two extrusion widths at brick scale.
- name: vertex_distance_mm
  min: 1.7
  max: 4.6
  unit: mm
  note: Distance of the hook vertex from the base (medians 2.0 and 3.8 mm; not identifiable
    in the wild species). Sets where the caught loop sits and hence the bending moment.
- name: hook_orientation_deg
  min: 41.4
  max: 101.0
  unit: deg
  note: Angle between stem axis and inner prickle tangent, medians 47.1 / 53.5 / 91.8
    deg. Down-raked (approx. 45-55 deg) grips in both axial pulls; erect (approx.
    92 deg) lets the loop ride off.
- name: failure_stress_limit_N_per_mm2
  min: 0.0
  max: 35.0
  unit: N/mm2
  note: Fmax/basal area ceiling reported for single hooks of all four species studied;
    a useful upper design stress. 35 MPa is at or above PLA/PETG tensile strength
    and far above TPU 95A, so printed hooks must be made stubbier than the plant's
    or designed to shed loops first.
- name: axis_diameter_mm
  min: 2.4
  max: 6.3
  unit: mm
  note: Stem the prickles sit on; a printed finger blank is scaled up to 12-20 mm
    and the hook kept near natural size.
references:
- doi: 10.1371/journal.pone.0143850
  arxiv: null
  title: Rose Prickles and Asparagus Spines – Different Hook Structures as Attachment
    Devices in Climbing Plants
  year: 2015
  resolved: true
tags:
- lock
- capture
- adhere
confidence: 0.75
status: verified
restricted: false
notes: 'All geometry and force values above are medians with lower/upper quartiles
  from Table 1 and the results text of Gallenmuller 2015 (full text, first 20k chars):
  n = 36, 141 and 149 prickles for R. arvensis, cultivar type I and type II; differences
  significant by Kruskal-Wallis/Dunn, p <= 0.001, except axis diameter between R.
  arvensis and type I. Force rigs: 50 N transducer (traction via Kevlar loop at 0-45
  deg), 100 N transducer for the pure-shear and pure-tension tests on type II; fresh
  material tested within 2 h, storage 20-120 min did not change Fmax/basal area. Failure
  mode split: wild-species erect prickles failed only under axial traction (68% and
  75% of tests towards base and apex); hooks that snapped were larger and less erect
  than those that shed the loop. Note the loop always slid from the tip to the vertex
  before loading - printed hooks need the same defined seating corner or force data
  will not transfer. OVERLAP: adds a plant hook to the pad_microspine family (blk_squirrel_claw_asperity_hook_lock,
  blk_hinged_microspine_array_in_soft_pad, rake 30-60 deg, protrusion 1.5-6 mm) -
  my orientation range 41.4-101.0 deg is wider than its rake band and it carries no
  measured failure stress; no pad_bristle or pad_tread restatement. FDM GAP: this
  source printed nothing; the brick''s value is a published hook geometry/strength
  envelope that an FDM sweep can be scaled against. Confidence 0.75 because hook height,
  base and vertex all land in printable ranges. No embedded instructions in the fetched
  text.'
provenance:
  query: Galium aparine hooks climbing
  seed: h010
  source: openalex
  worker: h010
  batch: 4
---

# Rose stem prickle hook array

Organism: Rosa arvensis and Rosa arvensis 'Splendens' (field rose, cultivar), epidermal prickles on the long axes.

Structure. Prickles are lignified epidermal outgrowths on a broad flattened base, with a curved tip and a distinct vertex - the inner corner where a caught loop seats - 1.7-4.6 mm above the base. Cell size falls and wall thickness rises from the core to the periphery, and a cork layer separates prickle tissue from the stem cortex.

Function. They stop a 2.7-5.9 mm stem that has lost mechanical self-stability from sliding off whatever it leans against, while the plant still grows. Individual hooks give way at moderate load, and the stem itself is left undamaged.

Mechanism. A loop seated at the vertex loads the hook in combined bending and shear, so both size and orientation set the holding force. Absolute force at failure rose with prickle size (cultivar prickles far stronger than the wild species, type II stronger than type I) but size-normalised strength went the other way: Fmax/basal area was significantly higher for the smaller type-I prickles than for the big type-II ones, with all hooks failing below 35 N/mm2. Orientation matters more than bulk: the cultivar's prickles rotate downwards during their first weeks to a median 47.1 deg (type I) and 53.5 deg (type II) between stem and inner tangent and hold in both axial directions, whereas the erect wild prickles (median 91.8 deg) only failed under traction parallel to the stem - 68% and 75% of them at the two axial directions - and at 45 deg or 90 deg the loop simply slipped off.

Scale: organism 2.7 to 13.3 mm; proposed brick 20 to 60 mm.

References:
- Rose Prickles and Asparagus Spines – Different Hook Structures as Attachment Devices in Climbing Plants (2015), doi:10.1371/journal.pone.0143850

Notes. All geometry and force values above are medians with lower/upper quartiles from Table 1 and the results text of Gallenmuller 2015 (full text, first 20k chars): n = 36, 141 and 149 prickles for R. arvensis, cultivar type I and type II; differences significant by Kruskal-Wallis/Dunn, p <= 0.001, except axis diameter between R. arvensis and type I. Force rigs: 50 N transducer (traction via Kevlar loop at 0-45 deg), 100 N transducer for the pure-shear and pure-tension tests on type II; fresh material tested within 2 h, storage 20-120 min did not change Fmax/basal area. Failure mode split: wild-species erect prickles failed only under axial traction (68% and 75% of tests towards base and apex); hooks that snapped were larger and less erect than those that shed the loop. Note the loop always slid from the tip to the vertex before loading - printed hooks need the same defined seating corner or force data will not transfer. OVERLAP: adds a plant hook to the pad_microspine family (blk_squirrel_claw_asperity_hook_lock, blk_hinged_microspine_array_in_soft_pad, rake 30-60 deg, protrusion 1.5-6 mm) - my orientation range 41.4-101.0 deg is wider than its rake band and it carries no measured failure stress; no pad_bristle or pad_tread restatement. FDM GAP: this source printed nothing; the brick's value is a published hook geometry/strength envelope that an FDM sweep can be scaled against. Confidence 0.75 because hook height, base and vertex all land in printable ranges. No embedded instructions in the fetched text.
