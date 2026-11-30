---
id: blk_bistable_auxetic_snap_through_energy
name: Bistable auxetic snap-through energy absorber
organism: None in source (engineered re-entrant auxetic honeycomb unit with a buckling
  strip; negative-Poisson-ratio architecture, no biological model stated)
structure: A re-entrant honeycomb unit cell in which a slender strip is arranged to
  buckle into a second, tunable stable shape, so the cell has a pre-deformed and a
  post-snap geometry. Printed as repeated cells in one of three polymers.
function: Dissipates an impact by snapping rather than by yielding, then springs back
  to its original shape with no external help, so the same unit can absorb many hits
  instead of one.
mechanism: Loading is taken up first by elastic bending of the re-entrant walls, then
  a strip reaches its buckling limit and snaps through, adding a discrete burst of
  'snapping energy' to the absorbed total. Because the energy goes into a geometric
  instability rather than plastic strain, unloading lets the cell recover elastically
  and the configuration is reusable. Cell topology - strip thickness and re-entrant
  angle - sets both the trigger load and how much extra area the loop encloses.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Re-entrant auxetic unit cells with tunable bistable snap-through strips, 3D printed
  in three polymer types for material characterisation, Sharma 2025 (printer process
  not stated in the abstract)
actuation:
- passive
parameters:
- name: strip thickness
  min: null
  max: null
  unit: mm
  note: the paper's headline tuning variable ('optimized strip thickness'); values
    are in the body, not the abstract
- name: re-entrant cell angle
  min: null
  max: null
  unit: deg
  note: second tuning variable named in the abstract ('ReEntrant angle')
- name: polymers compared
  min: 3
  max: 3
  unit: count
  note: three polymer types printed and characterised - a material sweep is part of
    the design method
- name: snap-through added dissipation
  min: null
  max: null
  unit: J
  note: reported as 'additional snapping energy' improving total dissipation; no number
    in the abstract
- name: residual plastic strain after recovery
  min: null
  max: null
  unit: '%'
  note: 'the reusability claim is qualitative here: shape regained by elastic recovery
    alone'
references:
- doi: 10.1108/ijsi-01-2025-0021
  arxiv: null
  title: A novel hybrid bistable auxetic metamaterials with reusable geometric configuration
    for energy dissipation
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- grasp
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: direct sibling of blk_re_entrant_auxetic_bending_shell (re-entrant
  auxetic honeycomb) and of blk_auxetic_lattice_orientation_tuned_caging; it earns
  a separate card only because it adds two things those cards lack - (a) printed specimens
  in three polymers as the evidence base, and (b) the *reusability* argument: dissipation
  by geometric snap-through rather than inelastic deformation, so the unit recovers
  its shape elastically. That matters for our gripper because a scraping/wiping tool
  is hammered into edges repeatedly and a crush-to-damper pad would be single-use;
  a bistable PETG strip is a many-cycle shock element for a compliant wrist or a fingertip
  backing. FDM: kept out of fdm_evidence - ''specimens are 3D printed'' after ''investigating
  three polymer types'' names neither a filament nor FFF. bio_scale_mm [30,80] is
  not source-reported (no mm dimension in the abstract); it is a patch-of-cells size
  and print_scale_mm repeats it, which I flag as a weakness of this card - the useful
  numbers (strip thickness, angle) are unnamed-value parameters. Highest-value follow-up
  if the orchestrator can fetch the full text.'
provenance:
  query: bistable PETG strip snap-through gripper printed
  seed: t018
  source: s2
  worker: t018
  batch: 2
---

# Bistable auxetic snap-through energy absorber

Organism: None in source (engineered re-entrant auxetic honeycomb unit with a buckling strip; negative-Poisson-ratio architecture, no biological model stated).

Structure. A re-entrant honeycomb unit cell in which a slender strip is arranged to buckle into a second, tunable stable shape, so the cell has a pre-deformed and a post-snap geometry. Printed as repeated cells in one of three polymers.

Function. Dissipates an impact by snapping rather than by yielding, then springs back to its original shape with no external help, so the same unit can absorb many hits instead of one.

Mechanism. Loading is taken up first by elastic bending of the re-entrant walls, then a strip reaches its buckling limit and snaps through, adding a discrete burst of 'snapping energy' to the absorbed total. Because the energy goes into a geometric instability rather than plastic strain, unloading lets the cell recover elastically and the configuration is reusable. Cell topology - strip thickness and re-entrant angle - sets both the trigger load and how much extra area the loop encloses.

Scale: organism 30 to 80 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Re-entrant auxetic unit cells with tunable bistable snap-through strips, 3D printed in three polymer types for material characterisation, Sharma 2025 (printer process not stated in the abstract)

References:
- A novel hybrid bistable auxetic metamaterials with reusable geometric configuration for energy dissipation (2025), doi:10.1108/ijsi-01-2025-0021

Notes. OVERLAP: direct sibling of blk_re_entrant_auxetic_bending_shell (re-entrant auxetic honeycomb) and of blk_auxetic_lattice_orientation_tuned_caging; it earns a separate card only because it adds two things those cards lack - (a) printed specimens in three polymers as the evidence base, and (b) the *reusability* argument: dissipation by geometric snap-through rather than inelastic deformation, so the unit recovers its shape elastically. That matters for our gripper because a scraping/wiping tool is hammered into edges repeatedly and a crush-to-damper pad would be single-use; a bistable PETG strip is a many-cycle shock element for a compliant wrist or a fingertip backing. FDM: kept out of fdm_evidence - 'specimens are 3D printed' after 'investigating three polymer types' names neither a filament nor FFF. bio_scale_mm [30,80] is not source-reported (no mm dimension in the abstract); it is a patch-of-cells size and print_scale_mm repeats it, which I flag as a weakness of this card - the useful numbers (strip thickness, angle) are unnamed-value parameters. Highest-value follow-up if the orchestrator can fetch the full text.
