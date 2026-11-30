---
id: blk_chiton_eight_overlapping_dorsal_plates
name: Chiton eight overlapping dorsal plates
organism: Polyplacophora (chitons; Rhyssoplax canariensis in this source), eight dorsal
  shell plates (valves)
structure: Eight bilaterally symmetrical mineralised shell plates overlap like a course
  of roof tiles along the anterior-posterior axis of a ca. 20 mm body, keyed to their
  neighbours and skirted by the scaled girdle. The plates themselves are hard and
  essentially unstretchable; the articulation lives in the overlap and in the tissue
  between adjacent plates.
function: The valve row lets a heavily mineralised back bend and curl so the animal
  can rock onto uneven surfaces and dome itself closed, giving protection from predators
  and against desiccation while keeping a rigid dorsal shield.
mechanism: Imposed curvature is taken up as relative rotation and sliding between
  adjacent plates, so the row follows a curved surface while every plate stays inextensional.
  Overlap keeps the surface sealed through the whole travel and caps how far any single
  joint can open, and a point load spreads across several plates through the overlapping
  neighbours instead of diving into one. Range of motion is therefore limited by overlap
  length and by the ligamented tissue between plates, not by strain in the plates.
bio_scale_mm:
- 3.0
- 20.0
print_scale_mm:
- 24.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: plate_count
  min: 6
  max: 8
  unit: null
  note: biological row is exactly eight valves; fewer for a short finger segment
- name: plate_pitch_mm
  min: 8
  max: 16
  unit: mm
  note: proposed for a gripper segment; the biological valves are about 2.5 mm each
    only by dividing a ca. 20 mm body by eight
- name: plate_overlap_mm
  min: 1
  max: 4
  unit: mm
  note: proposed; the source states the plates overlap but gives no valve overlap
    dimension
- name: interplate_ligament_t_mm
  min: 0.8
  max: 2
  unit: mm
  note: proposed soft web between plates, scaled from the girdle fibrous layer of
    ca. 200 um
- name: per_joint_bend_deg
  min: 1
  max: 15
  unit: deg
  note: from the source's second-hand turtle data (shell plates ca. 1 degrees red-eared
    slider, ca. 15 degrees leatherback); chiton valves are not measured
- name: plate_t_mm
  min: 1.2
  max: 3
  unit: mm
  note: proposed rigid tile thickness, printable in PLA/PETG over a TPU web
- name: cap_radius_mm
  min: 20
  max: 80
  unit: mm
  note: proposed convex surface the row must cap; biological body ca. 20 mm long
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
tags:
- conform
- wrap
- lock
- stiffen
confidence: 0.78
status: merged
restricted: false
notes: 'Overlaps vertebra (segment chains) and pad_miura (curve-adaptive face) - the
  latter a WEAK analogy: a valve row is tiling, not a fold, so it has no crease and
  no Miura degree of freedom. Contrast with wrist_waterbomb, which is in the library
  for a near-constant force plateau; an overlapping plate row gives no plateau at
  all and does not snap through. What the structure does mechanically: rotate and
  slide hard tiles to follow curvature while keeping coverage closed and spreading
  a point load over several neighbours. What it does not do: it cannot lock or stiffen
  by itself without a tendon or host-jaw preload closing the overlaps, and it does
  not stretch. Source values recorded: body ca. 20 mm, eight overlapping bilaterally
  symmetrical plates, plates functionally analogous to a crustacean segmented exoskeleton,
  girdle trilayer with fibrous layer ca. 200 um -> ca. 10 um, scales ca. 100-500 um
  spaced ca. 5 um apart, scale reduced modulus 79.7 +/- 4.6 GPa and hardness 3.8 +/-
  0.6 GPa (n=96), ca. 97% aragonite by weight, turtle plate bending ca. 1 degrees
  and ca. 15 degrees. No valve dimensions, no contact force and no print of a valve
  row in the fetched text; the per-plate 2.5 mm figure is derived by division, not
  measured, and is flagged as such. Print scale chosen as 3-6 plates at 8-16 mm pitch
  spanning 24-80 mm so the brick drops into the existing vertebra parameter box on
  a finger or wrist segment.'
provenance:
  query: tessellated armour flexibility scales conform
  seed: a09
  source: s2
  worker: a09
  batch: 5
---

# Chiton eight overlapping dorsal plates

Organism: Polyplacophora (chitons; Rhyssoplax canariensis in this source), eight dorsal shell plates (valves).

Structure. Eight bilaterally symmetrical mineralised shell plates overlap like a course of roof tiles along the anterior-posterior axis of a ca. 20 mm body, keyed to their neighbours and skirted by the scaled girdle. The plates themselves are hard and essentially unstretchable; the articulation lives in the overlap and in the tissue between adjacent plates.

Function. The valve row lets a heavily mineralised back bend and curl so the animal can rock onto uneven surfaces and dome itself closed, giving protection from predators and against desiccation while keeping a rigid dorsal shield.

Mechanism. Imposed curvature is taken up as relative rotation and sliding between adjacent plates, so the row follows a curved surface while every plate stays inextensional. Overlap keeps the surface sealed through the whole travel and caps how far any single joint can open, and a point load spreads across several plates through the overlapping neighbours instead of diving into one. Range of motion is therefore limited by overlap length and by the ligamented tissue between plates, not by strain in the plates.

Scale: organism 3 to 20 mm; proposed brick 24 to 80 mm.

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0

Notes. Overlaps vertebra (segment chains) and pad_miura (curve-adaptive face) - the latter a WEAK analogy: a valve row is tiling, not a fold, so it has no crease and no Miura degree of freedom. Contrast with wrist_waterbomb, which is in the library for a near-constant force plateau; an overlapping plate row gives no plateau at all and does not snap through. What the structure does mechanically: rotate and slide hard tiles to follow curvature while keeping coverage closed and spreading a point load over several neighbours. What it does not do: it cannot lock or stiffen by itself without a tendon or host-jaw preload closing the overlaps, and it does not stretch. Source values recorded: body ca. 20 mm, eight overlapping bilaterally symmetrical plates, plates functionally analogous to a crustacean segmented exoskeleton, girdle trilayer with fibrous layer ca. 200 um -> ca. 10 um, scales ca. 100-500 um spaced ca. 5 um apart, scale reduced modulus 79.7 +/- 4.6 GPa and hardness 3.8 +/- 0.6 GPa (n=96), ca. 97% aragonite by weight, turtle plate bending ca. 1 degrees and ca. 15 degrees. No valve dimensions, no contact force and no print of a valve row in the fetched text; the per-plate 2.5 mm figure is derived by division, not measured, and is flagged as such. Print scale chosen as 3-6 plates at 8-16 mm pitch spanning 24-80 mm so the brick drops into the existing vertebra parameter box on a finger or wrist segment.
