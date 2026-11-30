---
id: blk_unattached_lamella_comb_with_tip_capture
name: Unattached lamella comb with tip capture
organism: Lepetodrilus fucensis (Juan de Fuca Ridge vent limpet, Lepetodrilidae)
structure: A ctenidial gill of parallel sheet-like lamellae spaced 1.1 to 1.3 per
  mm of gill axis. In this species the lamellae are untapered (similar depth at tip
  and base), free of the mantle along their entire length, and held apart by lateral
  ciliary junctions, with ciliated frontal pads on their faces; the array is about
  30% larger than in non-host congeners whose lamellae taper and are attached for
  at least a third of their length.
function: 'The animal farms filamentous bacterial episymbionts on the gill and also
  takes up suspended particles: filaments and carmine tracer collect at the lamellar
  tips, are formed into a cylindrical mass, are moved by cilia to the neck, and are
  sorted there into accepted material that passes to the mouth and rejected material
  that does not.'
mechanism: Free, untapered lamellae expose their whole facing to the flow and place
  a continuous line of capture sites along the tips, while the junctions hold the
  inter-lamellar gap open so the comb cannot collapse and blind. Ciliary action on
  that tip line then rolls the collected material into a cord and walks it along the
  array to a sorting gate, so the trap clears itself as it fills. Bates 2007 also
  measures a significantly reduced radular ribbon length, tooth cusp area and stomach
  volume in the same animal, so for this niche the comb replaces the rasp rather than
  feeding it.
bio_scale_mm:
- 1.0
- 8.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: lamellae per mm of axis
  min: 1.1
  max: 1.3
  unit: count/mm
  note: Bates 2007, counted along a 1 mm length of gill axis (1.3 in the two symbiont-hosting
    species, 1.1 in the five others).
- name: lamellar pitch
  min: 1.5
  max: 6
  unit: mm
  note: Printed suggestion, 2-6x biological pitch so TPU walls print and rinse clear.
- name: free-standing fraction of lamella length
  min: 0.5
  max: 1.0
  unit: ratio
  note: 'Source: host species free along the entire length; non-hosts attached for
    at least one third to one half.'
- name: lamella taper
  min: 0
  max: 0.5
  unit: ratio
  note: Depth at tip over depth at base; 1.0 means untapered (host species). Print
    the untapered version for tip capture.
- name: capture particle size
  min: 0.05
  max: 0.5
  unit: mm
  note: Bates used carmine red <0.5 mm; the lower bound is my assumption, not a source
    value.
- name: array area gain over attached tapered design
  min: 30
  max: 30
  unit: '%'
  note: 'Bates 2007: gills about 30% larger in symbiont-hosting species.'
- name: lamella wall thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: Printed knob; no biological thickness in the source.
- name: comb depth (lamella height)
  min: 8
  max: 40
  unit: mm
  note: Printed knob; Bates measured lamella lengths but the excerpt gives no numeric
    mm value.
references:
- doi: 10.3354/meps07020
  arxiv: null
  title: Feeding strategy, morphological specialisation and presence of bacterial
    episymbionts in lepetodrilid gastropods from hydrothermal vents
  year: 2007
  resolved: true
tags:
- clean
- capture
- brush
- reach
- conform
confidence: 0.55
status: parked
restricted: false
notes: 'Full text read (one of the two text_file hits). Overlap: blk_baleen_rack_fringe_sieve,
  blk_duck_bill_lamellae_sieve_comb, blk_larval_siphon_pecten_spine_comb and blk_ctenidia_one_way_canal_conveyor
  all own the parallel-lamella sieve, and blk_leaky_bristle_comb_for_wet_strokes owns
  the wet comb. The distinct parts here are (a) lamellae fully free of their support
  and untapered so the tip edge is the capture site, (b) a fixed gap maintained by
  discrete junctions rather than by the sheet itself, giving clog resistance, and
  (c) an on-array transport line with an accept/reject gate, which no existing lamellar
  brick carries. bio_scale_mm: 1 mm from the figure scale bar and the 1 mm counting
  window, 8 mm from the 5-8 mm shell length animals; the paper reports gill axis and
  lamella lengths but not in the excerpt read. print_scale_mm chosen so the comb can
  stand in a corner or gap and still hold 8-40 mm lamellae at print-robust thickness.
  Confidence is limited because ciliary transport is not reproducible in FDM; the
  brick gets the trapping, spacing and channel geometry only, and any self-clearing
  must come from the wipe stroke itself.'
provenance:
  query: radula functional morphology feeding gastropod
  seed: z009
  source: openalex
  worker: z009
  batch: 2
---

# Unattached lamella comb with tip capture

Organism: Lepetodrilus fucensis (Juan de Fuca Ridge vent limpet, Lepetodrilidae).

Structure. A ctenidial gill of parallel sheet-like lamellae spaced 1.1 to 1.3 per mm of gill axis. In this species the lamellae are untapered (similar depth at tip and base), free of the mantle along their entire length, and held apart by lateral ciliary junctions, with ciliated frontal pads on their faces; the array is about 30% larger than in non-host congeners whose lamellae taper and are attached for at least a third of their length.

Function. The animal farms filamentous bacterial episymbionts on the gill and also takes up suspended particles: filaments and carmine tracer collect at the lamellar tips, are formed into a cylindrical mass, are moved by cilia to the neck, and are sorted there into accepted material that passes to the mouth and rejected material that does not.

Mechanism. Free, untapered lamellae expose their whole facing to the flow and place a continuous line of capture sites along the tips, while the junctions hold the inter-lamellar gap open so the comb cannot collapse and blind. Ciliary action on that tip line then rolls the collected material into a cord and walks it along the array to a sorting gate, so the trap clears itself as it fills. Bates 2007 also measures a significantly reduced radular ribbon length, tooth cusp area and stomach volume in the same animal, so for this niche the comb replaces the rasp rather than feeding it.

Scale: organism 1 to 8 mm; proposed brick 20 to 60 mm.

References:
- Feeding strategy, morphological specialisation and presence of bacterial episymbionts in lepetodrilid gastropods from hydrothermal vents (2007), doi:10.3354/meps07020

Notes. Full text read (one of the two text_file hits). Overlap: blk_baleen_rack_fringe_sieve, blk_duck_bill_lamellae_sieve_comb, blk_larval_siphon_pecten_spine_comb and blk_ctenidia_one_way_canal_conveyor all own the parallel-lamella sieve, and blk_leaky_bristle_comb_for_wet_strokes owns the wet comb. The distinct parts here are (a) lamellae fully free of their support and untapered so the tip edge is the capture site, (b) a fixed gap maintained by discrete junctions rather than by the sheet itself, giving clog resistance, and (c) an on-array transport line with an accept/reject gate, which no existing lamellar brick carries. bio_scale_mm: 1 mm from the figure scale bar and the 1 mm counting window, 8 mm from the 5-8 mm shell length animals; the paper reports gill axis and lamella lengths but not in the excerpt read. print_scale_mm chosen so the comb can stand in a corner or gap and still hold 8-40 mm lamellae at print-robust thickness. Confidence is limited because ciliary transport is not reproducible in FDM; the brick gets the trapping, spacing and channel geometry only, and any self-clearing must come from the wipe stroke itself.
