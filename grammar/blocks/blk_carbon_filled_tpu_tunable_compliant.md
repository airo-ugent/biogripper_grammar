---
id: blk_carbon_filled_tpu_tunable_compliant
name: Carbon-filled TPU tunable compliant element
organism: None (FDM materials study of carbon-infused TPU; the source names no organism)
structure: 'A printing stock rather than an anatomy: TPU compounded with carbon nanotubes,
  carbon black or graphite and extruded to filament, printed by FDM into soft structures
  such as thin-walled pads, flexure strips or bristle-like cantilevers. Filler type
  and loading are set per build.'
function: Gives a printed compliant element whose stiffness is dialed by filler loading
  while staying elastomeric, so bristles, flexures or fingertip pads can be matched
  to the compliance a wiping or brushing contact needs. The fillers also add mechanical
  reinforcement without losing biocompatibility.
mechanism: Load-bearing carbon particles dispersed in the soft TPU matrix improve
  the composite's mechanical properties; graphite-loaded TPU kept the matrix's resistance
  to indentation deformation at loadings up to 40 weight percent. Optimal printing
  parameters and FDM conditions were determined for the compounded filaments, and
  the printed parts stayed flexible and robust.
bio_scale_mm:
- 5.0
- 80.0
print_scale_mm:
- 5.0
- 80.0
fdm_evidence:
- Soft flexible C/TPU structures (TPU with CNT, carbon black or graphite filaments),
  FDM with adjusted print parameters, Kim 2020
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: carbon filler loading
  min: 8
  max: 40
  unit: wt%
  note: 8-10 wt% is the CNT/carbon-black conductivity percolation threshold; graphite
    (non-conductive) maintained indentation resistance up to 40 wt%; lower loadings
    keep the stock softer and insulating
- name: filler type
  min: null
  max: null
  unit: null
  note: CNT or carbon black percolate and conduct; graphite reinforces without forming
    a conductive pathway (all three from the source's abstract)
- name: element span (bristle, flexure or pad wall)
  min: 5
  max: 80
  unit: mm
  note: proposed brick range, not given by the source; the abstract names no specimen
    dimensions
- name: print temperature and speed
  min: null
  max: null
  unit: null
  note: the source optimized FDM parameters but the abstract does not state them;
    read the full text before templating
references:
- doi: 10.3390/polym12061224
  arxiv: null
  title: 3D Printed Conductive Carbon-Infused Thermoplastic Polyurethane
  year: 2020
  resolved: true
tags:
- conform
- stiffen
- brush
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: supports the pad_bristle template bricks (blk_tapered_rooted_hair_bristle_array,
  blk_long_span_bridged_brush_tuft) with printed-evidence on the material side - how
  to tune bristle/flexure stiffness in one FDM stock instead of geometry alone; also
  sibling of blk_compliant_tpu_jointless_latch_striker, the only existing TPU brick,
  which carries geometry/FDM parameters but no filler tuning. No organism carded per
  the brief''s ''none for a purely engineered mechanism'' rule; bio_scale_mm mirrors
  print_scale because the source has no specimen sizes. Seed quality: the crossref
  query ''3D printed flexible bristles thermoplastic polyurethane'' returned no bristle
  biology; 9 of 10 hits had empty abstracts and no full text was staged, so only this
  one paper is citable. Title-only leads deliberately NOT referenced (unreadable here):
  10.1021/acsapm.1c01846.s001 (CO2 foaming of printed TPU elastomers - a route to
  softer printed compliant elements) and 10.1109/iceect61758.2024.10739151 (TPU antenna
  graded by infill density - infill grading as stiffness grading); flag both for a
  full-text seed. No embedded instructions found (no full texts were fetched for this
  seed).'
provenance:
  query: 3D printed flexible bristles thermoplastic polyurethane
  seed: t010
  source: crossref
  worker: t010
  batch: 2
---

# Carbon-filled TPU tunable compliant element

Organism: None (FDM materials study of carbon-infused TPU; the source names no organism).

Structure. A printing stock rather than an anatomy: TPU compounded with carbon nanotubes, carbon black or graphite and extruded to filament, printed by FDM into soft structures such as thin-walled pads, flexure strips or bristle-like cantilevers. Filler type and loading are set per build.

Function. Gives a printed compliant element whose stiffness is dialed by filler loading while staying elastomeric, so bristles, flexures or fingertip pads can be matched to the compliance a wiping or brushing contact needs. The fillers also add mechanical reinforcement without losing biocompatibility.

Mechanism. Load-bearing carbon particles dispersed in the soft TPU matrix improve the composite's mechanical properties; graphite-loaded TPU kept the matrix's resistance to indentation deformation at loadings up to 40 weight percent. Optimal printing parameters and FDM conditions were determined for the compounded filaments, and the printed parts stayed flexible and robust.

Scale: organism 5 to 80 mm; proposed brick 5 to 80 mm.

FDM evidence:
- Soft flexible C/TPU structures (TPU with CNT, carbon black or graphite filaments), FDM with adjusted print parameters, Kim 2020

References:
- 3D Printed Conductive Carbon-Infused Thermoplastic Polyurethane (2020), doi:10.3390/polym12061224

Notes. Overlap: supports the pad_bristle template bricks (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft) with printed-evidence on the material side - how to tune bristle/flexure stiffness in one FDM stock instead of geometry alone; also sibling of blk_compliant_tpu_jointless_latch_striker, the only existing TPU brick, which carries geometry/FDM parameters but no filler tuning. No organism carded per the brief's 'none for a purely engineered mechanism' rule; bio_scale_mm mirrors print_scale because the source has no specimen sizes. Seed quality: the crossref query '3D printed flexible bristles thermoplastic polyurethane' returned no bristle biology; 9 of 10 hits had empty abstracts and no full text was staged, so only this one paper is citable. Title-only leads deliberately NOT referenced (unreadable here): 10.1021/acsapm.1c01846.s001 (CO2 foaming of printed TPU elastomers - a route to softer printed compliant elements) and 10.1109/iceect61758.2024.10739151 (TPU antenna graded by infill density - infill grading as stiffness grading); flag both for a full-text seed. No embedded instructions found (no full texts were fetched for this seed).
