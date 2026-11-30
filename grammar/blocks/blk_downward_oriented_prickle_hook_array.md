---
id: blk_downward_oriented_prickle_hook_array
name: Downward-oriented prickle hook array
organism: Rosa arvensis and Rosa arvensis 'Splendens' (field rose); Asparagus falcatus
  and A. setaceus as comparators
structure: Prickles are lignified epidermal outgrowths with a broad basal footprint,
  a curved body and a distinct vertex where the tip bends back; the cultivar's are
  tilted toward the stem base, the wild species' point nearly square to the stem.
  Asparagus spines are a different tissue construction (leaf tissue, stem tissue and
  axillary-bud tissue) reaching about 5 mm and erected up to 80 deg near the apex.
  In both, cells grade from large and thin-walled in the core to small and thick-walled
  at the periphery.
function: The hooks stop a leaning stem from sliding back down its support, and they
  snap off at moderate stress so the axis itself is never torn.
mechanism: 'Whether a hooked fibre catches or slides off is set mostly by tip orientation
  and by how far the vertex sits back from the base: the cultivar''s downward-tilted
  prickles (median 47.1 deg and 53.5 deg between stem and inner tangent) engage a
  loop, while the wild species'' near-perpendicular 91.8 deg prickles and the more
  erect, smaller ones let the loop slip off; pulling at 45 or 90 deg to the stem never
  produced hook failure in Rosa arvensis. Strength scales with size in absolute force,
  but force per basal cross-section does not improve with size - the smaller type-I
  prickles were stronger per unit area than the larger type-II ones - so a printed
  array gains more from many small hooks than from a few big ones. Hooks fail at Fmax/basal
  area below 35 N/mm^2, deliberately short of stem damage, and in the cultivar the
  prickle reorients from upward to downward during the first weeks by differential
  growth, i.e. the catch angle is developed, not born.'
bio_scale_mm:
- 2.0
- 13.3
print_scale_mm:
- 5.0
- 20.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook height (prickle height above the surface)
  min: 2.7
  max: 8.4
  unit: mm
  note: medians 3.3 / 4.8 / 7.5 mm with quartiles for the three rose prickle types
- name: basal length along the stem
  min: 1.8
  max: 13.3
  unit: mm
  note: quartile extremes across the three prickle types
- name: basal width
  min: 1.2
  max: 3.4
  unit: mm
  note: quartile extremes; the basal area is the normaliser for failure
- name: vertex distance from the base
  min: 1.7
  max: 4.6
  unit: mm
  note: only identifiable in the cultivar's hooked prickles; the wild type shows no
    definable vertex, which is why it does not catch
- name: tip orientation angle to the stem
  min: 41.4
  max: 101
  unit: deg
  note: catching cultivar 47.1 and 53.5 deg (downward), non-committal wild species
    91.8 deg; quartiles 41.4-59.3 and 83.0-101.0
- name: erection angle, Asparagus spines
  min: 0
  max: 80
  unit: deg
  note: flat-lying in basal segments, up to 80 deg where fully erected apically
- name: failure stress of a single hook
  min: 0
  max: 35
  unit: N/mm^2
  note: Fmax/basal area at which the studied hooks fail; below this they bend or shed
    the loop, above it they snap
- name: supporting axis diameter
  min: 2.4
  max: 6.3
  unit: mm
  note: the stem the hook sits on; a printed hook patch needs its own backing of comparable
    stiffness
references:
- doi: 10.1371/journal.pone.0143850
  arxiv: null
  title: Rose Prickles and Asparagus Spines – Different Hook Structures as Attachment
    Devices in Climbing Plants
  year: 2015
  resolved: true
tags:
- adhere
- capture
- lock
- brush
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: blk_burdock_burr_hook_array and blk_burdock_burr_hooked_bract_array
  give hook arrays from a burr, blk_porcupine_quill_retrose_barb_array gives barbs;
  this card is different in kind - it supplies measured hook geometry (h, basal l
  and w, vertex distance, orientation angle) and a size-normalised failure limit,
  which is exactly what a parametric hook template needs, from epidermal prickles
  and leaf-derived spines rather than a bract. Its second transferable rule is the
  inverse size effect (smaller hooks stronger per basal area) and the sacrificial-failure
  rule (hook breaks, structure survives) - useful for a replaceable hooked fingertip
  insert. Scale choice: a natural prickle is already 3-13 mm, so print_scale_mm 5-20
  mm is near 1:1 to a small scale-up rather than a magnification; I chose the upper
  end so a hook keeps a printable wall thickness at 0.4 mm nozzles. DOUBT: the ontogenetic
  upward-to-downward reorientation by differential growth is reported but I found
  no printed analogue, and reproducing it would need a post-print shape change (pre-stressed
  bimorph), so I left it out of the parameters and only flag it here as a lead. The
  full text was truncated at 20k characters, so I have the rose results table and
  failure modes but not the Asparagus force figures. No print evidence of any process
  for this mechanism.'
provenance:
  query: Galium aparine hooks attachment
  seed: o005
  source: openalex
  worker: o005
  batch: 2
---

# Downward-oriented prickle hook array

Organism: Rosa arvensis and Rosa arvensis 'Splendens' (field rose); Asparagus falcatus and A. setaceus as comparators.

Structure. Prickles are lignified epidermal outgrowths with a broad basal footprint, a curved body and a distinct vertex where the tip bends back; the cultivar's are tilted toward the stem base, the wild species' point nearly square to the stem. Asparagus spines are a different tissue construction (leaf tissue, stem tissue and axillary-bud tissue) reaching about 5 mm and erected up to 80 deg near the apex. In both, cells grade from large and thin-walled in the core to small and thick-walled at the periphery.

Function. The hooks stop a leaning stem from sliding back down its support, and they snap off at moderate stress so the axis itself is never torn.

Mechanism. Whether a hooked fibre catches or slides off is set mostly by tip orientation and by how far the vertex sits back from the base: the cultivar's downward-tilted prickles (median 47.1 deg and 53.5 deg between stem and inner tangent) engage a loop, while the wild species' near-perpendicular 91.8 deg prickles and the more erect, smaller ones let the loop slip off; pulling at 45 or 90 deg to the stem never produced hook failure in Rosa arvensis. Strength scales with size in absolute force, but force per basal cross-section does not improve with size - the smaller type-I prickles were stronger per unit area than the larger type-II ones - so a printed array gains more from many small hooks than from a few big ones. Hooks fail at Fmax/basal area below 35 N/mm^2, deliberately short of stem damage, and in the cultivar the prickle reorients from upward to downward during the first weeks by differential growth, i.e. the catch angle is developed, not born.

Scale: organism 2 to 13.3 mm; proposed brick 5 to 20 mm.

References:
- Rose Prickles and Asparagus Spines – Different Hook Structures as Attachment Devices in Climbing Plants (2015), doi:10.1371/journal.pone.0143850

Notes. OVERLAP: blk_burdock_burr_hook_array and blk_burdock_burr_hooked_bract_array give hook arrays from a burr, blk_porcupine_quill_retrose_barb_array gives barbs; this card is different in kind - it supplies measured hook geometry (h, basal l and w, vertex distance, orientation angle) and a size-normalised failure limit, which is exactly what a parametric hook template needs, from epidermal prickles and leaf-derived spines rather than a bract. Its second transferable rule is the inverse size effect (smaller hooks stronger per basal area) and the sacrificial-failure rule (hook breaks, structure survives) - useful for a replaceable hooked fingertip insert. Scale choice: a natural prickle is already 3-13 mm, so print_scale_mm 5-20 mm is near 1:1 to a small scale-up rather than a magnification; I chose the upper end so a hook keeps a printable wall thickness at 0.4 mm nozzles. DOUBT: the ontogenetic upward-to-downward reorientation by differential growth is reported but I found no printed analogue, and reproducing it would need a post-print shape change (pre-stressed bimorph), so I left it out of the parameters and only flag it here as a lead. The full text was truncated at 20k characters, so I have the rose results table and failure modes but not the Asparagus force figures. No print evidence of any process for this mechanism.
