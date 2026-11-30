---
id: blk_holey_tilted_strut_bistable_switch
name: Holey tilted strut bistable switch
organism: none (engineered bistable metamaterial of perforated tilted struts)
structure: A stack of tilted struts, each drilled with a row of strategically placed
  holes, where some holes are left empty and others are infilled with thermal-sensitive
  polymer bars.
function: Sets the load at which a compliant segment snaps through, and lets that
  setting be changed after printing by warming the element, moving the same part between
  bistable and monostable behaviour.
mechanism: Perforation removes material where a tilted strut would otherwise carry
  the highest bending stress, shifting the snap-through buckling load and its post-buckling
  plateau; the hole pattern is therefore the tuning dial. Softening an infilled bar
  with heat drops the local strut stiffness so the cell buckles and the stack deforms,
  and on cooling the cell regains bistability, so a stack of cells with different
  fill patterns restores its shape progressively as temperature rises. The authors
  frame the result as actuators, deployables and reusable energy absorbers.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: strut length
  min: 10
  max: 50
  unit: mm
  note: proposed; source gives no dimensions in the abstract
- name: strut thickness
  min: 1.2
  max: 5
  unit: mm
  note: proposed; with tilt it sets the snap load
- name: strut tilt angle
  min: 15
  max: 75
  unit: deg
  note: proposed; tilted struts are the source's geometry
- name: hole diameter
  min: 1
  max: 6
  unit: mm
  note: proposed; the abstract's key variable, perforation level tunes snap-through
- name: holes per strut
  min: 1
  max: 5
  unit: count
  note: proposed from 'a series of strategically placed holes'
- name: filled fraction of holes
  min: 0
  max: 100
  unit: '%'
  note: the abstract switches behaviour by infilling some holes with thermal bars
- name: cells stacked
  min: 2
  max: 8
  unit: count
  note: multi-stability is obtained by stacking bistable units with different fill
    arrangements
references:
- doi: 10.1088/1361-665x/ad0d0d
  arxiv: null
  title: Thermally active programmable metamaterials with holey tilted struts
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Abstract only (no text_file), so no printing process is quotable and the thermal
  switching temperature the paper mentions is not given; the hole and strut ranges
  are proposals, not source values, and bio_scale_mm equals print_scale_mm because
  there is no organism. Value for the library: the snap threshold of a printed bistable
  finger or wrist is tuned by a hole pattern in the same print rather than by a new
  part, and a filled-hole fraction is a slicer-level dial. Overlap: blk_series_bistable_arches_with_negative_stiffness
  and blk_engage_disengage_bistable_arch_lock use arch geometry and discrete engagement
  for the same job; blk_bistable_snap_through_dome_foot has a printed bistable shell.
  This card adds the perforation-tuning and thermally settable bistable/monostable
  switch, which none of them carry. Thermal actuation would be ''other'' and is the
  weakest promotable path; the passive bistable spring is the useful half.'
provenance:
  query: 3D printed bistable beam snap-through PETG
  seed: t019
  source: openalex
  worker: t019
  batch: 2
---

# Holey tilted strut bistable switch

Organism: none (engineered bistable metamaterial of perforated tilted struts).

Structure. A stack of tilted struts, each drilled with a row of strategically placed holes, where some holes are left empty and others are infilled with thermal-sensitive polymer bars.

Function. Sets the load at which a compliant segment snaps through, and lets that setting be changed after printing by warming the element, moving the same part between bistable and monostable behaviour.

Mechanism. Perforation removes material where a tilted strut would otherwise carry the highest bending stress, shifting the snap-through buckling load and its post-buckling plateau; the hole pattern is therefore the tuning dial. Softening an infilled bar with heat drops the local strut stiffness so the cell buckles and the stack deforms, and on cooling the cell regains bistability, so a stack of cells with different fill patterns restores its shape progressively as temperature rises. The authors frame the result as actuators, deployables and reusable energy absorbers.

Scale: organism 20 to 80 mm; proposed brick 20 to 80 mm.

References:
- Thermally active programmable metamaterials with holey tilted struts (2023), doi:10.1088/1361-665x/ad0d0d

Notes. Abstract only (no text_file), so no printing process is quotable and the thermal switching temperature the paper mentions is not given; the hole and strut ranges are proposals, not source values, and bio_scale_mm equals print_scale_mm because there is no organism. Value for the library: the snap threshold of a printed bistable finger or wrist is tuned by a hole pattern in the same print rather than by a new part, and a filled-hole fraction is a slicer-level dial. Overlap: blk_series_bistable_arches_with_negative_stiffness and blk_engage_disengage_bistable_arch_lock use arch geometry and discrete engagement for the same job; blk_bistable_snap_through_dome_foot has a printed bistable shell. This card adds the perforation-tuning and thermally settable bistable/monostable switch, which none of them carry. Thermal actuation would be 'other' and is the weakest promotable path; the passive bistable spring is the useful half.
