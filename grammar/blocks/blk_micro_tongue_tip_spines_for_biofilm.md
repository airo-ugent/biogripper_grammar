---
id: blk_micro_tongue_tip_spines_for_biofilm
name: Micro tongue-tip spines for biofilm grazing
organism: 'Charadriiform shorebirds: calidrid sandpipers (Calidris spp.), shanks (Tringa
  spp.), terek sandpiper (Xenus cinereus) and ruddy turnstone (Arenaria interpres)
  in one lineage, plus a plover lineage (black-fronted dotterel Thinornis melanops
  as example)'
structure: A field of small keratinised spines at the tip of the tongue, held nearly
  flush with the tip of the lower bill; the measured trait is the distance from tongue
  tip to mandible tip, which is short in exactly the spine-bearing species.
function: 'It supports grazing biofilm off the sediment surface: the bird takes surface
  material into the bill and the spine field engages the film while water and grains
  are expelled, which is why spine-bearing species are the smaller surface grazers
  rather than deep probers.'
mechanism: Keeping the tuft near flush with the leading bony edge means the spines
  stay loaded against the substrate as the bill closes and draws material in, instead
  of riding over the film; the offset, not the spine count, is the working parameter.
  The trait arose twice independently, in scolopacid and plover lineages, with no
  subsequent loss, so it is a stable solution that coexists with the pit-lined bill-tip
  organ of the same feeding apparatus.
bio_scale_mm:
- 1.0
- 8.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: tongue-tip to mandible-tip offset
  min: 0
  max: 8
  unit: mm
  note: the one trait Lin 2026 measures for this structure (spine-bearing species
    have a shorter offset); printed as the standoff between a fingertip's leading
    edge and its brush tuft. Upper bound is my estimate - the abstract reports no
    mm values
- name: spine height
  min: 0.5
  max: 3
  unit: mm
  note: PROPOSED; must stay stiff enough to shear a film yet bend over grit particles
- name: spine base diameter
  min: 0.3
  max: 1.0
  unit: mm
  note: PROPOSED; near the FDM floor for a bridged tuft on 1.7 mm TPU
- name: spine pitch
  min: 0.8
  max: 3
  unit: mm
  note: PROPOSED; dense enough to hold a continuous contact line along the scrape
- name: spine rake angle from the surface
  min: 20
  max: 70
  unit: deg
  note: PROPOSED; rearward rake gives a one-direction scraping bite like the existing
    raked-setae bricks
- name: tuft pad width
  min: 6
  max: 20
  unit: mm
  note: PROPOSED; a strip that fits a fingertip and can be pressed into a corner
references:
- doi: 10.1002/jmor.70175
  arxiv: null
  title: Functional Variation in the Feeding Apparatus of Charadriiform Shorebirds
    With Emphasis on Bill-Tip Organs and Micro Tongue Tip Spines
  year: 2026
  resolved: true
- doi: 10.1371/journal.pone.0080036
  arxiv: null
  title: 'The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions
    of the Brain: Comparisons with Shorebirds'
  year: 2013
  resolved: true
tags:
- brush
- scrape
- wipe
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: sits on top of the pad_bristle template (blk_tapered_rooted_hair_bristle_array,
  blk_long_span_bridged_brush_tuft), blk_bat_tongue_filiform_papillae_brush and blk_bee_labellum_bristled_scoop_tip;
  the genuinely new content is the flushness rule - tune the standoff between the
  brush and the finger''s leading edge rather than the bristle count - and that one
  appendage combines a remote-sensing pit array (this batch''s first card) with a
  surface-grazing brush. Confidence is capped because Lin 2026 is a comparative SEM
  and morphometric study only: it gives no spine dimensions, no counts in mm and no
  print, and the abstract is all I had (no text_file for that hit). bio_scale_mm is
  an estimate flagged as such; the functional unit there is the spine-bearing tongue
  tip of a small plover.'
provenance:
  query: shorebird bill tip probing sediment
  seed: c015
  source: openalex
  worker: c015
  batch: 2
---

# Micro tongue-tip spines for biofilm grazing

Organism: Charadriiform shorebirds: calidrid sandpipers (Calidris spp.), shanks (Tringa spp.), terek sandpiper (Xenus cinereus) and ruddy turnstone (Arenaria interpres) in one lineage, plus a plover lineage (black-fronted dotterel Thinornis melanops as example).

Structure. A field of small keratinised spines at the tip of the tongue, held nearly flush with the tip of the lower bill; the measured trait is the distance from tongue tip to mandible tip, which is short in exactly the spine-bearing species.

Function. It supports grazing biofilm off the sediment surface: the bird takes surface material into the bill and the spine field engages the film while water and grains are expelled, which is why spine-bearing species are the smaller surface grazers rather than deep probers.

Mechanism. Keeping the tuft near flush with the leading bony edge means the spines stay loaded against the substrate as the bill closes and draws material in, instead of riding over the film; the offset, not the spine count, is the working parameter. The trait arose twice independently, in scolopacid and plover lineages, with no subsequent loss, so it is a stable solution that coexists with the pit-lined bill-tip organ of the same feeding apparatus.

Scale: organism 1 to 8 mm; proposed brick 10 to 30 mm.

References:
- Functional Variation in the Feeding Apparatus of Charadriiform Shorebirds With Emphasis on Bill-Tip Organs and Micro Tongue Tip Spines (2026), doi:10.1002/jmor.70175
- The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions of the Brain: Comparisons with Shorebirds (2013), doi:10.1371/journal.pone.0080036

Notes. Overlap: sits on top of the pad_bristle template (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft), blk_bat_tongue_filiform_papillae_brush and blk_bee_labellum_bristled_scoop_tip; the genuinely new content is the flushness rule - tune the standoff between the brush and the finger's leading edge rather than the bristle count - and that one appendage combines a remote-sensing pit array (this batch's first card) with a surface-grazing brush. Confidence is capped because Lin 2026 is a comparative SEM and morphometric study only: it gives no spine dimensions, no counts in mm and no print, and the abstract is all I had (no text_file for that hit). bio_scale_mm is an estimate flagged as such; the functional unit there is the spine-bearing tongue tip of a small plover.
