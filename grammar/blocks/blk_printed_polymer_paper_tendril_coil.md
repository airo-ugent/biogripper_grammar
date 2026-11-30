---
id: blk_printed_polymer_paper_tendril_coil
name: Printed polymer-paper tendril coil
organism: Climbing-plant tendrils (coiled climbing organ; the source cites parasitic
  climbing plants and names no species), mimicked by a printed polymer-on-paper bilayer
  ribbon
structure: 'A flat bilayer blank: an extruded polymer layer bonded to a rough, porous
  paper backing, with the motion written in as the print pattern of the polymer layer.
  The paper is a passive strain-limiting layer, not an actuator.'
function: 'A plant tendril starts straight and coils along its length to lash the
  stem to a support. The printed blank does the same on reheating: it bends, spirals
  or helically curls to close a gripper or to form a spring-like holding structure.'
mechanism: During extrusion the molten polymer filament is stretched, so contraction
  strain is stored in the printed layer as memory. On thermal release that layer tries
  to shrink while the paper side resists, and the mismatch produces bending, spiral
  or helical distortion according to the geometry printed into it.
bio_scale_mm:
- 1.0
- 200.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Tendril gripper ribs and a three-segment robotic tendril, polymer filament extruded
  onto a paper substrate (filament grade not named in the abstract), Wang 2018
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: free_length_mm
  min: 40
  max: 120
  unit: mm
  note: not in the abstract; chosen as a cobot fingertip/segment length that can wrap
    a jar neck
- name: bilayer_thickness_mm
  min: 0.8
  max: 3
  unit: mm
  note: not reported; thick enough to store useful strain, thin enough for the paper
    skin to still curl it
- name: strain_limit_layer_fraction
  min: 0.1
  max: 0.4
  unit: ratio
  note: not reported; paper backing thickness as a fraction of the section (my proposal)
- name: coil_diameter_mm
  min: 8
  max: 40
  unit: mm
  note: not reported; target wrap diameters for handles and pipes
- name: segment_count
  min: 1
  max: 3
  unit: count
  note: 'the source''s robotic tendril has three segments: one for grasping, two forming
    a twistless spring'
- name: stored_prestrain_pct
  min: 40
  max: 60
  unit: '%'
  note: not reported for this build; nearest measured analogue is the 140-160 % uniaxial
    stretch of the bilayer in Wang 2016 (i.e. 40-60 % imposed strain)
- name: release_temperature_C
  min: 50
  max: 110
  unit: degC
  note: not reported; must exceed the printed polymer's transition and stay below
    paper browning
references:
- doi: 10.1021/acsami.7b18079
  arxiv: null
  title: 'Soft Tendril-Inspired Grippers: Shape Morphing of Programmable Polymer–Paper
    Bilayer Composites'
  year: 2018
  resolved: true
- doi: 10.1002/advs.202301496
  arxiv: null
  title: Force Generation in the Coiling Tendrils of Passiflora caerulea
  year: 2023
  resolved: true
- doi: 10.1038/ncomms13981
  arxiv: null
  title: A plant tendril mimic soft actuator with phototunable bending and chiral
    twisting motion modes
  year: 2016
  resolved: true
tags:
- wrap
- grasp
- lock
- conform
- reach
confidence: 0.75
status: rejected
restricted: false
notes: 'FDM basis: the abstract says the bilayer sheet was made by ''3D printing a
  polymer on the paper substrate'' and that ''the melted polymer filament is stretched''
  during printing, so it is filament extrusion, but no filament grade (PLA/PETG/TPU)
  and no nozzle/temperature data are given, and I could not read the full text (no
  text_file for this hit). MEASURED VALUES: none reached me from this abstract - no
  snap force, no actuation time, no coil size, no tip load. The biological counterpart
  is the unilateral bilayer contraction discussed by Klimm 2023. print_scale_mm chosen
  from library finger scale (fin_ray length 40-120 mm, flexure width 6-25 mm) because
  the source gives no printed dimension. Overlap: log_spiral and taper already own
  the spiral planform; this brick adds a thermally programmable flat blank plus a
  strain-limiting backing, which nothing in bricks.json has. Doubt: a paper backing
  is wrong for a wet wiping duty cycle - substitute a printed PETG skin or a two-material
  TPU/PETG skin and re-test the release temperature; full text needed before templating.'
provenance:
  query: 3D printed tendril
  seed: c001
  source: openalex
  worker: c001
  batch: 4
---

# Printed polymer-paper tendril coil

Organism: Climbing-plant tendrils (coiled climbing organ; the source cites parasitic climbing plants and names no species), mimicked by a printed polymer-on-paper bilayer ribbon.

Structure. A flat bilayer blank: an extruded polymer layer bonded to a rough, porous paper backing, with the motion written in as the print pattern of the polymer layer. The paper is a passive strain-limiting layer, not an actuator.

Function. A plant tendril starts straight and coils along its length to lash the stem to a support. The printed blank does the same on reheating: it bends, spirals or helically curls to close a gripper or to form a spring-like holding structure.

Mechanism. During extrusion the molten polymer filament is stretched, so contraction strain is stored in the printed layer as memory. On thermal release that layer tries to shrink while the paper side resists, and the mismatch produces bending, spiral or helical distortion according to the geometry printed into it.

Scale: organism 1 to 200 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Tendril gripper ribs and a three-segment robotic tendril, polymer filament extruded onto a paper substrate (filament grade not named in the abstract), Wang 2018

References:
- Soft Tendril-Inspired Grippers: Shape Morphing of Programmable Polymer–Paper Bilayer Composites (2018), doi:10.1021/acsami.7b18079
- Force Generation in the Coiling Tendrils of Passiflora caerulea (2023), doi:10.1002/advs.202301496
- A plant tendril mimic soft actuator with phototunable bending and chiral twisting motion modes (2016), doi:10.1038/ncomms13981

Notes. FDM basis: the abstract says the bilayer sheet was made by '3D printing a polymer on the paper substrate' and that 'the melted polymer filament is stretched' during printing, so it is filament extrusion, but no filament grade (PLA/PETG/TPU) and no nozzle/temperature data are given, and I could not read the full text (no text_file for this hit). MEASURED VALUES: none reached me from this abstract - no snap force, no actuation time, no coil size, no tip load. The biological counterpart is the unilateral bilayer contraction discussed by Klimm 2023. print_scale_mm chosen from library finger scale (fin_ray length 40-120 mm, flexure width 6-25 mm) because the source gives no printed dimension. Overlap: log_spiral and taper already own the spiral planform; this brick adds a thermally programmable flat blank plus a strain-limiting backing, which nothing in bricks.json has. Doubt: a paper backing is wrong for a wet wiping duty cycle - substitute a printed PETG skin or a two-material TPU/PETG skin and re-test the release temperature; full text needed before templating.
