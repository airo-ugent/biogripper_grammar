---
id: blk_fish_scale_plate_islands_in_soft_matrix
name: Fish-scale plate islands in soft matrix
organism: Actinopterygii (fish) scale arrays, replicated as periodic stiff plates
  in an elastomer
structure: A periodic skin of stiffer plate-like sections embedded in a softer substrate,
  with the plates of adjacent rows offset so each plate bridges the gaps of its neighbours.
  The arrangement, not the material, carries the function.
function: It gives a surface that is compliant under small deflection and rises steeply
  in stiffness once the plates engage, deforms differently in the two in-plane directions,
  and dissipates vibration in more than one way; a contact face that conforms first
  and then resists.
mechanism: Under small loads only the soft substrate strains and each plate tilts
  on its own. As deflection grows the plates contact and their relative sliding is
  resisted by substrate shear around their edges, so stiffness rises with amplitude
  and the response locks; the damping comes from architecture and interface friction,
  which is why the measured decay does not fit a conventional Rayleigh viscous model.
bio_scale_mm:
- 5.0
- 50.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: array period
  min: 3
  max: 15
  unit: mm
  note: proposed; plate pitch in one row
- name: row offset
  min: 0.3
  max: 0.5
  unit: '-'
  note: proposed fraction of the period, staggered like scale rows
- name: plate aspect ratio
  min: 1
  max: 4
  unit: '-'
  note: proposed; plate width over substrate thickness
- name: modulus contrast plate to matrix
  min: 5
  max: 50
  unit: '-'
  note: proposed; PLA or PETG plates in a TPU substrate, the sources state only 'stiffer
    plate-like sections in softer substrates'
- name: substrate cover above plate
  min: 0.6
  max: 3
  unit: mm
  note: proposed; sets the compliant face thickness
- name: rows per patch
  min: 2
  max: 6
  unit: count
  note: proposed
- name: damping behaviour
  min: null
  max: null
  unit: null
  note: the source reports multiple damping modes and simple spring-damper laws but
    the abstract gives no numeric damping values
references:
- doi: 10.1117/12.3012058
  arxiv: null
  title: Dynamic excitations in periodic fish scale inspired structures
  year: 2024
  resolved: true
- doi: 10.1088/1748-3190/ac7fd0
  arxiv: null
  title: Fish scale inspired structures—a review of materials, manufacturing and models
  year: 2022
  resolved: true
tags:
- conform
- stiffen
- wipe
- scrape
- grasp
confidence: 0.72
status: verified
restricted: false
notes: 'Distinct from card 1: there the element is a shingled armour whose plates
  seat on each other, here the element is a periodic two-material contact face whose
  value is amplitude-dependent stiffness plus structural damping, which is what limits
  chatter when a wiping pad is dragged over a curved surface. Overlap: blk_infill_graded_tpu_friction_face,
  blk_auxetic_rib_conforming_contact_liner and the pad_plain family cover conforming
  faces, none with a strain-stiffening plate island; blk_honeycomb_elastomer_interlayer_plate_armour
  is the closest plate-in-matrix relative. Doubts: the SPIE hit is a conference paper
  and the abstract states no dimensions, no moduli and no print process; the review
  discusses additive manufacturing generally without naming a filament. Two-material
  FDM (TPU plus PLA or PETG on the lab''s dual-extruder H2D) is how I would build
  it, which is my proposal and not source evidence. print_scale_mm chosen as a fingertip-pad
  insert (15 to 60 mm) that can be swapped onto pad_plain.'
provenance:
  query: fish scale inspired variable stiffness structure printed
  seed: j018
  source: s2
  worker: j018
  batch: 3
---

# Fish-scale plate islands in soft matrix

Organism: Actinopterygii (fish) scale arrays, replicated as periodic stiff plates in an elastomer.

Structure. A periodic skin of stiffer plate-like sections embedded in a softer substrate, with the plates of adjacent rows offset so each plate bridges the gaps of its neighbours. The arrangement, not the material, carries the function.

Function. It gives a surface that is compliant under small deflection and rises steeply in stiffness once the plates engage, deforms differently in the two in-plane directions, and dissipates vibration in more than one way; a contact face that conforms first and then resists.

Mechanism. Under small loads only the soft substrate strains and each plate tilts on its own. As deflection grows the plates contact and their relative sliding is resisted by substrate shear around their edges, so stiffness rises with amplitude and the response locks; the damping comes from architecture and interface friction, which is why the measured decay does not fit a conventional Rayleigh viscous model.

Scale: organism 5 to 50 mm; proposed brick 15 to 60 mm.

References:
- Dynamic excitations in periodic fish scale inspired structures (2024), doi:10.1117/12.3012058
- Fish scale inspired structures—a review of materials, manufacturing and models (2022), doi:10.1088/1748-3190/ac7fd0

Notes. Distinct from card 1: there the element is a shingled armour whose plates seat on each other, here the element is a periodic two-material contact face whose value is amplitude-dependent stiffness plus structural damping, which is what limits chatter when a wiping pad is dragged over a curved surface. Overlap: blk_infill_graded_tpu_friction_face, blk_auxetic_rib_conforming_contact_liner and the pad_plain family cover conforming faces, none with a strain-stiffening plate island; blk_honeycomb_elastomer_interlayer_plate_armour is the closest plate-in-matrix relative. Doubts: the SPIE hit is a conference paper and the abstract states no dimensions, no moduli and no print process; the review discusses additive manufacturing generally without naming a filament. Two-material FDM (TPU plus PLA or PETG on the lab's dual-extruder H2D) is how I would build it, which is my proposal and not source evidence. print_scale_mm chosen as a fingertip-pad insert (15 to 60 mm) that can be swapped onto pad_plain.
