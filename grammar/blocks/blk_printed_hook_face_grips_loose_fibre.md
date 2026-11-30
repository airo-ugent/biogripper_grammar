---
id: blk_printed_hook_face_grips_loose_fibre
name: Printed hook face grips loose-fibre cloth
organism: none - hook-and-loop jaw face (Velcro-type hook skin); its biological model
  is not named in any source read, so none is claimed
structure: 'A dense field of small cantilever hooks, J-headed or mushroom-headed with
  0.4-1.0 mm stems 0.8-3 mm tall on a 1.2-4 mm pitch, printed as one piece with a
  soft TPU skin over a 15-35 mm fingertip pad. The loop half is not printed: it is
  the loose fibre pile of a microfibre cloth, terry towelling, or the free fibres
  the review reports on a compressed non-woven acoustic pad.'
function: Lets a bare fingertip pick up, hold and drag a cloth without any clamp,
  and drop it by peeling instead of releasing. For a cleaning arm it is the cheapest
  way to make a tip that carries a wipe across a curved surface and sheds it at a
  changeover.
mechanism: Each hook is pushed into the fibre pile along the pile direction, and a
  loose fibre loop caught behind the head resists withdrawal, so holding force is
  the sum of many single-hook entanglements, most of which unload elastically rather
  than rupturing the fibre. Loading is strongly directional - cheap to slide along
  the pile, stiff to pull out of it - which is what lets one face both drag a cloth
  and hold it. Stiff PETG or PLA hook stems keep their head shape at that scale while
  the TPU backing keeps the array pressed normal into a curved cloth; cloth damage
  concentrates as fibre rupture at the head radius.
bio_scale_mm:
- 0.4
- 3.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook_height_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; should be 1-2x the loose-fibre pile depth of the cloth
- name: stem_w_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: proposed; at 0.4 mm a PLA/PETG hook is one or two extrusion widths and will
    bend out
- name: pitch_mm
  min: 1.2
  max: 4.0
  unit: mm
  note: proposed; coarse pitch keeps neighbouring hooks printable and cleanable
- name: head_radius_mm
  min: 0.3
  max: 0.8
  unit: mm
  note: proposed; the fibre-rupture stress raiser, so the damage knob
- name: head_type
  min: null
  max: null
  unit: choice
  note: J vs mushroom head; mushroom entangles from more pull directions, J releases
    more easily - neither in the sources
- name: cloth_pile_thickness_mm
  min: 0.3
  max: 3.0
  unit: mm
  note: counter-surface variable of the brick pair, not of the print
- name: shear_displacement_mm
  min: 2.0
  max: 10.0
  unit: mm
  note: in-plane travel before the array is fully loaded; sets the wipe stroke
- name: face_area_mm2
  min: 200.0
  max: 900.0
  unit: mm^2
  note: hook skin per fingertip pad; scales hold force roughly linearly until the
    cloth shears
references:
- doi: 10.1016/j.heliyon.2024.e40387
  arxiv: null
  title: A systematic review of developments in gripper technologies for rigid fabric
    parts
  year: 2024
  resolved: true
- doi: 10.3390/machines12120887
  arxiv: null
  title: 'Soft Grippers in Robotics: Progress of Last 10 Years'
  year: 2024
  resolved: true
- doi: 10.1002/app.57887
  arxiv: null
  title: Enhancing Superhydrophobicity of Fabrics via Chemical Vapor Deposition and
    Thermal Aging
  year: 2025
  resolved: true
tags:
- adhere
- capture
- wipe
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Only two evidentiary legs from the sources, both thin: heliyon.e40387 lists
  Velcro among the technologies applicable to fabrics and porous objects (in its account
  of Fantoni et al.''s report), and machines12120887 puts hooks inside the ingressive
  class together with pins and hackles. Neither gives a hook geometry, a peel or shear
  force in N, an adhesion pressure in kPa, or a print. Everything in structure/mechanism
  beyond ''the surface is porous and carries many loose fibres'' is my own hook-and-loop
  engineering reading, and the entanglement description is not sourced - treat it
  as a hypothesis to measure, not as a citation. The biological model (burdock burr)
  is deliberately absent from organism because no read source names one; if a later
  seed supplies the burr literature, this card should be re-organised around it. 10.1002/app.57887
  is included as a counter-surface caution, not as support: it shows PET and PA 66
  fabrics rendered superhydrophobic by 0.5 h chemical vapour deposition (with 24 h
  thermal aging needed for the same effect by aging alone), the dual-treated PET fabric
  surviving 20 tape rubs - so a cloth whose surface has been low-energy coated or
  nano-roughened presents a different, possibly harder and more abraded, loop population
  to a printed hook face, and cleaning cloths with water-repellent finishes may not
  hold. Overlap: pad_microspine is the closest existing brick (hinged microspine array
  in soft pad, squirrel claw asperity hook lock, print-pause hinged microspine array)
  - the difference is the counter-surface, fibre pile instead of rough wall, plus
  a much finer and denser hook; also pad_bristle, since a printed hook is a bristle
  with a head, and pad_bristle already spans bristle_d 0.6-1.2 mm and pitch 1-3 mm,
  which brackets this card''s stem and pitch. Recommend this becomes a head-variant
  entry under pad_microspine/pad_bristle rather than a new family. The mechanism class
  names terry cloth and open-cell foam explicitly: no source in this seed tested either,
  only compressed non-woven fibre with loose surface fibres, so the cloth-side claims
  stay unvalidated. FDM floor risk: a 0.4 mm stem at 0.8 mm height printed in TPU
  95A will not stand up; the workable build is probably PETG or PLA hooks printed
  at an angle in a pause-and-insert, or a printed mould over purchased hook-and-loop,
  and no source here proves any of it. print_scale_mm is a fingertip pad from the
  library envelope, not from a printed version in the literature.'
provenance:
  query: pin gripper fabric penetration
  seed: h012
  source: openalex
  worker: h012
  batch: 4
---

# Printed hook face grips loose-fibre cloth

Organism: none - hook-and-loop jaw face (Velcro-type hook skin); its biological model is not named in any source read, so none is claimed.

Structure. A dense field of small cantilever hooks, J-headed or mushroom-headed with 0.4-1.0 mm stems 0.8-3 mm tall on a 1.2-4 mm pitch, printed as one piece with a soft TPU skin over a 15-35 mm fingertip pad. The loop half is not printed: it is the loose fibre pile of a microfibre cloth, terry towelling, or the free fibres the review reports on a compressed non-woven acoustic pad.

Function. Lets a bare fingertip pick up, hold and drag a cloth without any clamp, and drop it by peeling instead of releasing. For a cleaning arm it is the cheapest way to make a tip that carries a wipe across a curved surface and sheds it at a changeover.

Mechanism. Each hook is pushed into the fibre pile along the pile direction, and a loose fibre loop caught behind the head resists withdrawal, so holding force is the sum of many single-hook entanglements, most of which unload elastically rather than rupturing the fibre. Loading is strongly directional - cheap to slide along the pile, stiff to pull out of it - which is what lets one face both drag a cloth and hold it. Stiff PETG or PLA hook stems keep their head shape at that scale while the TPU backing keeps the array pressed normal into a curved cloth; cloth damage concentrates as fibre rupture at the head radius.

Scale: organism 0.4 to 3 mm; proposed brick 15 to 35 mm.

References:
- A systematic review of developments in gripper technologies for rigid fabric parts (2024), doi:10.1016/j.heliyon.2024.e40387
- Soft Grippers in Robotics: Progress of Last 10 Years (2024), doi:10.3390/machines12120887
- Enhancing Superhydrophobicity of Fabrics via Chemical Vapor Deposition and Thermal Aging (2025), doi:10.1002/app.57887

Notes. Only two evidentiary legs from the sources, both thin: heliyon.e40387 lists Velcro among the technologies applicable to fabrics and porous objects (in its account of Fantoni et al.'s report), and machines12120887 puts hooks inside the ingressive class together with pins and hackles. Neither gives a hook geometry, a peel or shear force in N, an adhesion pressure in kPa, or a print. Everything in structure/mechanism beyond 'the surface is porous and carries many loose fibres' is my own hook-and-loop engineering reading, and the entanglement description is not sourced - treat it as a hypothesis to measure, not as a citation. The biological model (burdock burr) is deliberately absent from organism because no read source names one; if a later seed supplies the burr literature, this card should be re-organised around it. 10.1002/app.57887 is included as a counter-surface caution, not as support: it shows PET and PA 66 fabrics rendered superhydrophobic by 0.5 h chemical vapour deposition (with 24 h thermal aging needed for the same effect by aging alone), the dual-treated PET fabric surviving 20 tape rubs - so a cloth whose surface has been low-energy coated or nano-roughened presents a different, possibly harder and more abraded, loop population to a printed hook face, and cleaning cloths with water-repellent finishes may not hold. Overlap: pad_microspine is the closest existing brick (hinged microspine array in soft pad, squirrel claw asperity hook lock, print-pause hinged microspine array) - the difference is the counter-surface, fibre pile instead of rough wall, plus a much finer and denser hook; also pad_bristle, since a printed hook is a bristle with a head, and pad_bristle already spans bristle_d 0.6-1.2 mm and pitch 1-3 mm, which brackets this card's stem and pitch. Recommend this becomes a head-variant entry under pad_microspine/pad_bristle rather than a new family. The mechanism class names terry cloth and open-cell foam explicitly: no source in this seed tested either, only compressed non-woven fibre with loose surface fibres, so the cloth-side claims stay unvalidated. FDM floor risk: a 0.4 mm stem at 0.8 mm height printed in TPU 95A will not stand up; the workable build is probably PETG or PLA hooks printed at an angle in a pause-and-insert, or a printed mould over purchased hook-and-loop, and no source here proves any of it. print_scale_mm is a fingertip pad from the library envelope, not from a printed version in the literature.
