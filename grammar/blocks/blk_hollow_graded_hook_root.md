---
id: blk_hollow_graded_hook_root
name: Hollow graded hook root
organism: Galium aparine (cleavers) leaf hooks, with the same wall gradient in Rosa
  arvensis stem prickles
structure: Every hook starts as a hollow cone rising from a circular footing of epidermal
  cells - the footing is wider on the gripping (abaxial) side, and the abaxial hooks
  are also larger at the base and lignified through the whole wall, whereas the adaxial
  ones lignify only near the apex. In rose prickles and Asparagus spines the wall
  grades from large thin-walled cells in the core to small thick-walled cells at the
  periphery.
function: It gives a hard, sharp, wear-resistant point on a root that is compliant
  enough to bend out of the way under overload, so the hook releases or fails instead
  of tearing the host leaf or stem it is caught in.
mechanism: Bending puts the highest strain just above the base, so the plant stiffens
  where bending stress is highest (thick lignified outer wall, hollow low-stiffness
  core) while keeping the footing soft and the mass and material low; a hollow thin-walled
  cone bends more than a solid one of the same outer diameter yet its outer skin carries
  the stress. The measured signature is a common strength ceiling - single hooks of
  all four species fail at Fmax/basal area below 35 N/mm2, and the hook, not the axis,
  is what gives.
bio_scale_mm:
- 2.0
- 8.4
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook_height_mm
  min: 2.0
  max: 8.4
  unit: mm
  note: Taken from the comparable rose/asparagus hook heights (medians 3.3-7.5 mm);
    Galium hook lengths were not in my text extract, so the lower bound is the smallest
    printable hook, not a measured plant value.
- name: shell_perimeters
  min: 2
  max: 3
  unit: count
  note: 'The FDM analogue of the thick-walled peripheral layer: a hollow hook with
    2-3 perimeter walls and no infill.'
- name: lumen_fraction
  min: 0.3
  max: 0.7
  unit: fraction of basal area
  note: Natural cones are hollow; empty interior cuts mass and bending stiffness at
    the root while the skin stays stiff.
- name: tip_stiffening_infill_pct
  min: 50
  max: 100
  unit: '%'
  note: 'Mimics apical/complete lignification: dense or solid top 20-40% of the hook,
    sparse below.'
- name: footing_diameter_ratio
  min: 1.0
  max: 2.0
  unit: x hook base
  note: Gripping-side footings are larger than gliding-side ones; the paper gives
    no diameters, so this is the sweep I propose, from 'qualitatively larger'.
- name: failure_stress_limit_N_per_mm2
  min: 0.0
  max: 35.0
  unit: N/mm2
  note: Ceiling on basal-area stress before the hook gives; size the printed root
    so jaw loads stay under it, or make the hook the sacrificial element.
references:
- doi: 10.1098/rspb.2010.2038
  arxiv: null
  title: 'Always on the bright side: the climbing mechanism of Galium aparine'
  year: 2010
  resolved: true
- doi: 10.1371/journal.pone.0143850
  arxiv: null
  title: Rose Prickles and Asparagus Spines – Different Hook Structures as Attachment
    Devices in Climbing Plants
  year: 2015
  resolved: true
tags:
- adhere
- lock
- conform
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'The printability card of the set: it turns a plant wall architecture into
  FDM variables (perimeters, hollow lumen, tip infill, footing collar) instead of
  another hook shape. Structural facts from Bauer 2010 (full text extract): hollow
  cones on both surfaces, circular epidermal footings larger abaxially, larger abaxial
  basal diameter, continuous lignification abaxial vs apical-only adaxial (seen with
  acridine orange fluorescence and cryo-SEM; scale bar 100 um on the hook micrographs).
  Cell-gradient and the < 35 N/mm2 ceiling from Gallenmuller 2015. OVERLAP: pad_microspine
  already offers a hinged spine (hinge_mm 0.8-2.5) and pad_bristle lists blk_thin_wall_pla_bristle_beats_soft_resin
  - my card adds the hollow-cone footing and the stiff-tip/soft-root split with a
  published failure-stress ceiling; it does not restate pad_tread, pad_scales or the
  snap bricks. RESIDUAL RISK (why 0.45): a hollow cantilevered hook with a solid tip
  is at the edge of FDM - the tip is a bridged overhanging feature, and any support
  or stringing inside the lumen destroys the compliance gradient; print direction
  (hook lying flat, then snapped up) is the make-or-break variable, and TPU supports
  make that worse. No printed evidence of any process for this architecture in the
  seed. No embedded instructions in the fetched texts.'
provenance:
  query: Galium aparine hooks climbing
  seed: h010
  source: openalex
  worker: h010
  batch: 4
---

# Hollow graded hook root

Organism: Galium aparine (cleavers) leaf hooks, with the same wall gradient in Rosa arvensis stem prickles.

Structure. Every hook starts as a hollow cone rising from a circular footing of epidermal cells - the footing is wider on the gripping (abaxial) side, and the abaxial hooks are also larger at the base and lignified through the whole wall, whereas the adaxial ones lignify only near the apex. In rose prickles and Asparagus spines the wall grades from large thin-walled cells in the core to small thick-walled cells at the periphery.

Function. It gives a hard, sharp, wear-resistant point on a root that is compliant enough to bend out of the way under overload, so the hook releases or fails instead of tearing the host leaf or stem it is caught in.

Mechanism. Bending puts the highest strain just above the base, so the plant stiffens where bending stress is highest (thick lignified outer wall, hollow low-stiffness core) while keeping the footing soft and the mass and material low; a hollow thin-walled cone bends more than a solid one of the same outer diameter yet its outer skin carries the stress. The measured signature is a common strength ceiling - single hooks of all four species fail at Fmax/basal area below 35 N/mm2, and the hook, not the axis, is what gives.

Scale: organism 2 to 8.4 mm; proposed brick 15 to 40 mm.

References:
- Always on the bright side: the climbing mechanism of Galium aparine (2010), doi:10.1098/rspb.2010.2038
- Rose Prickles and Asparagus Spines – Different Hook Structures as Attachment Devices in Climbing Plants (2015), doi:10.1371/journal.pone.0143850

Notes. The printability card of the set: it turns a plant wall architecture into FDM variables (perimeters, hollow lumen, tip infill, footing collar) instead of another hook shape. Structural facts from Bauer 2010 (full text extract): hollow cones on both surfaces, circular epidermal footings larger abaxially, larger abaxial basal diameter, continuous lignification abaxial vs apical-only adaxial (seen with acridine orange fluorescence and cryo-SEM; scale bar 100 um on the hook micrographs). Cell-gradient and the < 35 N/mm2 ceiling from Gallenmuller 2015. OVERLAP: pad_microspine already offers a hinged spine (hinge_mm 0.8-2.5) and pad_bristle lists blk_thin_wall_pla_bristle_beats_soft_resin - my card adds the hollow-cone footing and the stiff-tip/soft-root split with a published failure-stress ceiling; it does not restate pad_tread, pad_scales or the snap bricks. RESIDUAL RISK (why 0.45): a hollow cantilevered hook with a solid tip is at the edge of FDM - the tip is a bridged overhanging feature, and any support or stringing inside the lumen destroys the compliance gradient; print direction (hook lying flat, then snapped up) is the make-or-break variable, and TPU supports make that worse. No printed evidence of any process for this architecture in the seed. No embedded instructions in the fetched texts.
