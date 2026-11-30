---
id: blk_auxetic_rib_conformal_contact_skin
name: Auxetic rib conformal contact skin
organism: none (mechanical metamaterial; the paper lists bioinspired grippers in general
  but attributes the auxetic rib to no organism)
structure: A soft auxetic lattice with compliant ribs printed continuously with the
  walls of a monolithic pneumatic finger, occupying the face that meets the object;
  the finger is printed lying along its width so no support material is needed, and
  fingers of this type plug into one base in two, three or four counts.
function: It turns a point contact into a broad one so irregular and delicate objects
  can be enveloped without sensors or force control, and it restrains the finger from
  splaying out of plane while it wraps.
mechanism: Under local compression the auxetic cells draw inward laterally instead
  of bulging out, so the ribs stay normal to the object surface and keep closing onto
  it; finite element models put the contact pressure up to 8.5 times below the same
  finger without the metamaterial, with 8 times reported in the earlier conference
  build. The ribs also carry the out-of-plane load, which is what stabilised the two-,
  three- and four-finger configurations on the same base. Zig-zag chamber walls stop
  adjacent pneumatic chambers touching and losing stroke, and a bottom layer acts
  as the strain-limiting skin.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- Monolithic TPU soft pneumatic finger with integrated auxetic structure and compliant
  ribs, NinjaFlex TPU on a FlashForge Inventor FDM printer in a single step with no
  supports and no post-processing, Tawk, Mutlu & Alici 2022
- Same fingers built into two-, three- and four-finger modular gripper configurations,
  TPU FDM, Tawk, Mutlu & Alici 2022 (conference predecessor Tawk, Mutlu & Alici 2020
  prints the auxetic rib with the finger in TPU and reports up to 8 times lower contact
  pressure)
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: layer height
  min: 0.1
  max: 0.1
  unit: mm
  note: primary layer height optimised for airtight chambers
- name: extrusion width
  min: 0.4
  max: 0.4
  unit: mm
  note: with first layer 0.125 mm wide and 0.09 mm high
- name: outline perimeter shells
  min: 4
  max: 4
  unit: '-'
  note: plus 10 top and 10 bottom solid layers
- name: infill percentage
  min: 100
  max: 100
  unit: '%'
  note: needed for airtightness of the printed chamber
- name: infill to perimeter overlap
  min: 30
  max: 30
  unit: '%'
  note: with 15% allowed perimeter overlap for thin walls
- name: printing temperature
  min: 240
  max: 240
  unit: C
  note: NinjaFlex TPU, bed at 32 C, 50% fan
- name: contact pressure reduction
  min: 8
  max: 8.5
  unit: x
  note: FEM, rib metamaterial versus plain finger; 8x in the 2020 build
- name: finger modules per base
  min: 2
  max: 4
  unit: '-'
  note: the modular interchange demonstrated by the same base
references:
- doi: 10.3389/frobt.2021.799230
  arxiv: null
  title: A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal
    Grasping
  year: 2022
  resolved: true
- doi: 10.1109/aim43001.2020.9158818
  arxiv: null
  title: A3D Printed Modular Soft Gripper for Conformal Grasping
  year: 2020
  resolved: true
tags:
- conform
- wrap
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: blk_re_entrant_auxetic_bending_shell and blk_auxetic_lattice_orientation_tuned_caging
  already carry the auxetic-finger mechanism, so this is a reference card adding resolved
  FDM TPU evidence (single-step, no supports, the slicer settings above) and the 8x
  to 8.5x contact-pressure numbers plus the interchangeable finger-count base. Promotion
  risk: the paper''s own actuation is positive pressure, which criterion 2 of the
  brief excludes, so the brick must be argued as a passive rib skin bonded or printed
  onto a tendon- or servo-driven finger; I found no evidence in these two sources
  that the rib skin was ever built on a non-pneumatic finger. Dimension honesty: Figure
  2 of the paper lettered finger length L and width W but those numerals are not in
  the text supplied to me, so bio_scale_mm 10-100 mm is a scale estimate and must
  not be read as reported; print_scale_mm 40-90 mm is my proposal for a rib skin on
  a cobot finger.'
provenance:
  query: interchangeable printed fingers servo gripper modular
  seed: v029
  source: s2
  worker: v029
  batch: 2
---

# Auxetic rib conformal contact skin

Organism: none (mechanical metamaterial; the paper lists bioinspired grippers in general but attributes the auxetic rib to no organism).

Structure. A soft auxetic lattice with compliant ribs printed continuously with the walls of a monolithic pneumatic finger, occupying the face that meets the object; the finger is printed lying along its width so no support material is needed, and fingers of this type plug into one base in two, three or four counts.

Function. It turns a point contact into a broad one so irregular and delicate objects can be enveloped without sensors or force control, and it restrains the finger from splaying out of plane while it wraps.

Mechanism. Under local compression the auxetic cells draw inward laterally instead of bulging out, so the ribs stay normal to the object surface and keep closing onto it; finite element models put the contact pressure up to 8.5 times below the same finger without the metamaterial, with 8 times reported in the earlier conference build. The ribs also carry the out-of-plane load, which is what stabilised the two-, three- and four-finger configurations on the same base. Zig-zag chamber walls stop adjacent pneumatic chambers touching and losing stroke, and a bottom layer acts as the strain-limiting skin.

Scale: organism 10 to 100 mm; proposed brick 40 to 90 mm.

FDM evidence:
- Monolithic TPU soft pneumatic finger with integrated auxetic structure and compliant ribs, NinjaFlex TPU on a FlashForge Inventor FDM printer in a single step with no supports and no post-processing, Tawk, Mutlu & Alici 2022
- Same fingers built into two-, three- and four-finger modular gripper configurations, TPU FDM, Tawk, Mutlu & Alici 2022 (conference predecessor Tawk, Mutlu & Alici 2020 prints the auxetic rib with the finger in TPU and reports up to 8 times lower contact pressure)

References:
- A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal Grasping (2022), doi:10.3389/frobt.2021.799230
- A3D Printed Modular Soft Gripper for Conformal Grasping (2020), doi:10.1109/aim43001.2020.9158818

Notes. Overlap: blk_re_entrant_auxetic_bending_shell and blk_auxetic_lattice_orientation_tuned_caging already carry the auxetic-finger mechanism, so this is a reference card adding resolved FDM TPU evidence (single-step, no supports, the slicer settings above) and the 8x to 8.5x contact-pressure numbers plus the interchangeable finger-count base. Promotion risk: the paper's own actuation is positive pressure, which criterion 2 of the brief excludes, so the brick must be argued as a passive rib skin bonded or printed onto a tendon- or servo-driven finger; I found no evidence in these two sources that the rib skin was ever built on a non-pneumatic finger. Dimension honesty: Figure 2 of the paper lettered finger length L and width W but those numerals are not in the text supplied to me, so bio_scale_mm 10-100 mm is a scale estimate and must not be read as reported; print_scale_mm 40-90 mm is my proposal for a rib skin on a cobot finger.
