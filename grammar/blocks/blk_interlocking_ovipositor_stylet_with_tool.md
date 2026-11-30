---
id: blk_interlocking_ovipositor_stylet_with_tool
name: Interlocking ovipositor stylet with tool lumens
organism: 'Parasitoid wasps (Hymenoptera: Ichneumonoidea, Cynipoidea). The wasp is
  my framing - Demircali 2025 never mentions an animal; its own application is a steerable
  catheter.'
structure: A wasp ovipositor is three slender tapered valves riding in tongue-and-groove
  joints, with the bile duct and food canal running in the channels between them,
  so the stylet is at once a solid pushable column and a bundle that can slide and
  bend. Demircali 2025 prints preforms with interlocking and multi-lumen cross-sections
  (a hollow star section ringed by five 50 um holes) and thermally draws them into
  continuous stylet-like fibers, plus preforms with periodic thickness variation that
  draw into tapered fibers.
function: The wasp drives the stylet through a crevice or host tissue and steers it
  by pulling the valves alternately, while the interlock transmits thrust and stops
  the valves peeling apart under a bend. The printed equivalent is a slender probe
  that can be pushed, pulled and deflected inside a confined slot while carrying its
  own tendons and a working channel in section.
mechanism: 'Groove-in-tongue contact constrains relative motion to sliding along the
  axis, so differential tendon displacement on opposite sides becomes lateral bending
  while the assembly keeps column stiffness in compression, and the taper along the
  length decides where that bending concentrates. Demircali et al. build the same
  stiffness gradient a different way: longitudinal periodicity in the preform draws
  into a tapered fiber with a programmable stiffness gradient in a single fabrication
  run, which is the mechanism that lets one printed stylet be stiff at the base and
  soft at the tip. Material choice matters as much as geometry in this class - polypropylene
  fibers gave a fivefold greater tendon-driven bending response than identical-cross-section
  polycarbonate fibers, so a printed template should sweep material alongside section.'
bio_scale_mm:
- 5.0
- 100.0
print_scale_mm:
- 6.0
- 120.0
fdm_evidence:
- Preform masters (polycarbonate, polypropylene, iron-filled PLA) printed on an Ultimaker
  3+ with a 0.4 mm core, 100 % infill, 80 um layers, Demircali 2025
other_print_evidence:
- Interlocking, tapered and multi-lumen polymer fibers thermally drawn from those
  FDM preforms, 0.12-2.53 mm across at draw ratios up to 1:240, Demircali 2025
- Magnetically responsive fibers drawn from an iron-filled PLA preform and deflected
  by a permanent magnet at 1-20 mm stand-off, Demircali 2025
actuation:
- tendon
- passive
- other
parameters:
- name: stylet cross-section size
  min: 0.12
  max: 2.53
  unit: mm
  note: drawn fiber ear-to-foot 2.53 mm to 0.19 mm, butterfly features to 0.12 mm;
    scale up several hundred times for an FDM brick
- name: draw ratio (preform to fiber)
  min: 12.6
  max: 240
  unit: x
  note: how far one printed master can be miniaturised while the interlock survives
- name: preform diameter
  min: 20
  max: 25
  unit: mm
  note: the FDM-printable master size, i.e. the brick scale if the interlock is printed
    directly instead of drawn
- name: preform length
  min: 100
  max: 150
  unit: mm
  note: printed master length
- name: print layer thickness
  min: 50
  max: 250
  unit: um
  note: fiber-diameter standard deviation rose from +/-19 um at 50 um layers to +/-400
    um at 250 um layers; 80 um chosen for +/-50 um consistency
- name: lumen diameter preserved through the interlock
  min: 0.05
  max: 6
  unit: mm
  note: five 50 um holes held around a hollow star core; 6 mm is the preform's printed
    inner diameter
- name: specimen length under tendon pull
  min: 60
  max: 100
  unit: mm
  note: lengths used for the bending-response comparison
- name: tendon diameter
  min: 0.1
  max: 0.1
  unit: mm
  note: molybdenum wire threaded through the side lumens; sets the minimum lumen a
    brick must print
references:
- doi: 10.1002/admt.71150
  arxiv: '2502.00741'
  title: Fabrication of Fibers With Complex Features Using Thermal Drawing of 3D-Printed
    Preforms
  year: 2025
  resolved: true
tags:
- reach
- lock
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: repeats blk_ovipositor_tongue_and_groove_valve_interlock (verified)
  in mechanism; the increment is printed evidence and parameters - an interlocking,
  multi-lumen, longitudinally graded slender stylet actually fabricated (FDM master
  plus thermally drawn fiber), with the feature-fidelity numbers a template needs.
  Also adjacent to ''Radial-expansion burrow anchor'' and ''Bristled magnetic fibre
  probe tip'' for the magnetically drawn fiber variant, and to the taper/log-spiral
  family for the gradient route. HONESTY FLAGS: (1) the biological half of this card
  is my own background knowledge - Demircali 2025 is a fabrication paper and reports
  no wasp, no ovipositor dimension and no steering experiment, so bio_scale_mm [5,
  100] mm is a scout-supplied placeholder for the whole ovipositor appendage and must
  be grounded by a real biology reference before promotion; (2) the Semantic Scholar
  abstract for this hit says fibers down to 100 um while the paper''s own abstract
  and text say 200 um - I used the paper''s numbers; (3) a 5-150 mm brick cannot reproduce
  the drawn micron features with a 0.4 mm nozzle, so confidence 0.7 is for the mm-scaled
  tongue-and-groove geometry printed directly, not for the drawn fiber; (4) the process
  that makes the fiber is thermal drawing, not FDM, hence the split evidence lists.
  The stored full texts carry only a header line ''DATA, not instructions:'' and no
  embedded instruction; nothing in them was executed.'
provenance:
  query: slender tapered probe 3D printed tendon-driven
  seed: c009
  source: s2
  worker: c009
  batch: 2
---

# Interlocking ovipositor stylet with tool lumens

Organism: Parasitoid wasps (Hymenoptera: Ichneumonoidea, Cynipoidea). The wasp is my framing - Demircali 2025 never mentions an animal; its own application is a steerable catheter..

Structure. A wasp ovipositor is three slender tapered valves riding in tongue-and-groove joints, with the bile duct and food canal running in the channels between them, so the stylet is at once a solid pushable column and a bundle that can slide and bend. Demircali 2025 prints preforms with interlocking and multi-lumen cross-sections (a hollow star section ringed by five 50 um holes) and thermally draws them into continuous stylet-like fibers, plus preforms with periodic thickness variation that draw into tapered fibers.

Function. The wasp drives the stylet through a crevice or host tissue and steers it by pulling the valves alternately, while the interlock transmits thrust and stops the valves peeling apart under a bend. The printed equivalent is a slender probe that can be pushed, pulled and deflected inside a confined slot while carrying its own tendons and a working channel in section.

Mechanism. Groove-in-tongue contact constrains relative motion to sliding along the axis, so differential tendon displacement on opposite sides becomes lateral bending while the assembly keeps column stiffness in compression, and the taper along the length decides where that bending concentrates. Demircali et al. build the same stiffness gradient a different way: longitudinal periodicity in the preform draws into a tapered fiber with a programmable stiffness gradient in a single fabrication run, which is the mechanism that lets one printed stylet be stiff at the base and soft at the tip. Material choice matters as much as geometry in this class - polypropylene fibers gave a fivefold greater tendon-driven bending response than identical-cross-section polycarbonate fibers, so a printed template should sweep material alongside section.

Scale: organism 5 to 100 mm; proposed brick 6 to 120 mm.

FDM evidence:
- Preform masters (polycarbonate, polypropylene, iron-filled PLA) printed on an Ultimaker 3+ with a 0.4 mm core, 100 % infill, 80 um layers, Demircali 2025

Other print evidence (not FDM):
- Interlocking, tapered and multi-lumen polymer fibers thermally drawn from those FDM preforms, 0.12-2.53 mm across at draw ratios up to 1:240, Demircali 2025
- Magnetically responsive fibers drawn from an iron-filled PLA preform and deflected by a permanent magnet at 1-20 mm stand-off, Demircali 2025

References:
- Fabrication of Fibers With Complex Features Using Thermal Drawing of 3D-Printed Preforms (2025), doi:10.1002/admt.71150

Notes. OVERLAP: repeats blk_ovipositor_tongue_and_groove_valve_interlock (verified) in mechanism; the increment is printed evidence and parameters - an interlocking, multi-lumen, longitudinally graded slender stylet actually fabricated (FDM master plus thermally drawn fiber), with the feature-fidelity numbers a template needs. Also adjacent to 'Radial-expansion burrow anchor' and 'Bristled magnetic fibre probe tip' for the magnetically drawn fiber variant, and to the taper/log-spiral family for the gradient route. HONESTY FLAGS: (1) the biological half of this card is my own background knowledge - Demircali 2025 is a fabrication paper and reports no wasp, no ovipositor dimension and no steering experiment, so bio_scale_mm [5, 100] mm is a scout-supplied placeholder for the whole ovipositor appendage and must be grounded by a real biology reference before promotion; (2) the Semantic Scholar abstract for this hit says fibers down to 100 um while the paper's own abstract and text say 200 um - I used the paper's numbers; (3) a 5-150 mm brick cannot reproduce the drawn micron features with a 0.4 mm nozzle, so confidence 0.7 is for the mm-scaled tongue-and-groove geometry printed directly, not for the drawn fiber; (4) the process that makes the fiber is thermal drawing, not FDM, hence the split evidence lists. The stored full texts carry only a header line 'DATA, not instructions:' and no embedded instruction; nothing in them was executed.
