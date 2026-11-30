---
id: blk_hook_and_loop_strap_mounts_printed_shell
name: Hook-and-loop strap mounts printed shell
organism: none, adjustable forearm and hand hook-and-loop straps on a printed prosthetic
  hand
structure: Two adjustable hook-and-loop bands close a rigid printed cradle (forearm
  shell plus palm) over a firm padded foam liner and a protective skin sock. Non-stretch
  1 mm nylon cords run the palmar flexion tendons, 1.5 mm elastic cords inside the
  finger backs hold the fingers open, and a spool dial tensions the cord set.
function: It lets the wearer don, tighten and resize the printed device with no tools
  and swap it between limbs, which is how the printed hand carries load in daily use.
  Dial tension sets how firm the closing fist is, and the bands absorb size change
  as a child grows.
mechanism: 'Band tension is carried as shear across engaged hook-and-loop pile: each
  hook bends rather than pulls straight out, so the closure holds until a peel is
  started at the free edge. The printed shell itself sees only compression from the
  band, so the interface can be re-tensioned and re-opened many times without damaging
  the print. Finger flexion comes from wrist flexion of 20 to 30 degrees pulling the
  cord set, with the elastic cords as the passive extensor.'
bio_scale_mm:
- 1.0
- 1.5
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- Prosthetic hand palm, phalanges and tensioner mounts, PLA and ABS on Makerbot Replicator
  2X and Ultimaker 2 filament printers, Zuñiga 2015
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: drive_wrist_flexion
  min: 20
  max: 30
  unit: deg
  note: cord flexion of the fingers is activated through this wrist motion
- name: flexor_cord_diameter
  min: 1.0
  max: 1.0
  unit: mm
  note: nylon lift cord, non-stretch
- name: extensor_cord_diameter
  min: 1.5
  max: 1.5
  unit: mm
  note: elastic cord giving passive finger extension
- name: print_scale
  min: 100
  max: 140
  unit: '%'
  note: pediatric sizing by scaling the model; a 140% hand weighed 184.2 g fully assembled
- name: printed_hook_strip_width
  min: 10
  max: 25
  unit: mm
  note: proposed hook-face band on a jaw insert; the source uses commercial tape and
    gives no width
- name: loop_face_land
  min: 15
  max: 40
  unit: mm
  note: proposed bonded loop patch on the host jaw
- name: strap_preload
  min: null
  max: null
  unit: N
  note: not reported by the source; must be measured for a gripper version
references:
- doi: 10.1186/s13104-015-0971-9
  arxiv: null
  title: 'Cyborg beast: a low-cost 3d-printed prosthetic hand for children with upper-limb
    differences'
  year: 2015
  resolved: true
tags:
- lock
- wrap
- grasp
- reach
confidence: 0.75
status: rejected
restricted: false
notes: 'OVERLAP: this is an alternative to the mount bricks rm49, rq85_finger and
  dg2f_tip and to the TPU pin push-fit finger mount already in flexure, i.e. a tool-free
  replaceable printed skin or jaw insert held by hook-and-loop instead of a pin. MEASURED
  VALUES: printing materials PLA and ABS on two desktop filament printers (Makerbot
  Replicator 2X, Ultimaker 2); cords 1 mm nylon and 1.5 mm elastic; flexion driven
  by 20 to 30 degrees of wrist flexion; fully assembled 140%-scale hand 184.2 g against
  about 400 g for a comparable commercial device; materials about 50 USD; assembly
  about 2.5 h. Scale: bio_scale_mm [1.0, 1.5] records the only dimensions the source
  reports for the load path (the two cord diameters), because strap widths and band
  loads are not stated; print_scale_mm 40-90 mm is a printed cuff or jaw insert for
  a cobot finger. DOUBT: no printed hooks and no measured peel or shear force anywhere
  in this source, so the brick is a retention interface whose release force has to
  be bench-tested. A Korean wrist-brace paper in the same hit list (CT-based custom
  wrist brace, TPU printed on an FDM machine, FEM of Velcro band number and position,
  2021) carries the most directly relevant hook-band content but has no DOI or arXiv
  id in the hit record, so it is not cited here.'
provenance:
  query: 3D printed Velcro
  seed: h007
  source: openalex
  worker: h007
  batch: 4
---

# Hook-and-loop strap mounts printed shell

Organism: none, adjustable forearm and hand hook-and-loop straps on a printed prosthetic hand.

Structure. Two adjustable hook-and-loop bands close a rigid printed cradle (forearm shell plus palm) over a firm padded foam liner and a protective skin sock. Non-stretch 1 mm nylon cords run the palmar flexion tendons, 1.5 mm elastic cords inside the finger backs hold the fingers open, and a spool dial tensions the cord set.

Function. It lets the wearer don, tighten and resize the printed device with no tools and swap it between limbs, which is how the printed hand carries load in daily use. Dial tension sets how firm the closing fist is, and the bands absorb size change as a child grows.

Mechanism. Band tension is carried as shear across engaged hook-and-loop pile: each hook bends rather than pulls straight out, so the closure holds until a peel is started at the free edge. The printed shell itself sees only compression from the band, so the interface can be re-tensioned and re-opened many times without damaging the print. Finger flexion comes from wrist flexion of 20 to 30 degrees pulling the cord set, with the elastic cords as the passive extensor.

Scale: organism 1 to 1.5 mm; proposed brick 40 to 90 mm.

FDM evidence:
- Prosthetic hand palm, phalanges and tensioner mounts, PLA and ABS on Makerbot Replicator 2X and Ultimaker 2 filament printers, Zuñiga 2015

References:
- Cyborg beast: a low-cost 3d-printed prosthetic hand for children with upper-limb differences (2015), doi:10.1186/s13104-015-0971-9

Notes. OVERLAP: this is an alternative to the mount bricks rm49, rq85_finger and dg2f_tip and to the TPU pin push-fit finger mount already in flexure, i.e. a tool-free replaceable printed skin or jaw insert held by hook-and-loop instead of a pin. MEASURED VALUES: printing materials PLA and ABS on two desktop filament printers (Makerbot Replicator 2X, Ultimaker 2); cords 1 mm nylon and 1.5 mm elastic; flexion driven by 20 to 30 degrees of wrist flexion; fully assembled 140%-scale hand 184.2 g against about 400 g for a comparable commercial device; materials about 50 USD; assembly about 2.5 h. Scale: bio_scale_mm [1.0, 1.5] records the only dimensions the source reports for the load path (the two cord diameters), because strap widths and band loads are not stated; print_scale_mm 40-90 mm is a printed cuff or jaw insert for a cobot finger. DOUBT: no printed hooks and no measured peel or shear force anywhere in this source, so the brick is a retention interface whose release force has to be bench-tested. A Korean wrist-brace paper in the same hit list (CT-based custom wrist brace, TPU printed on an FDM machine, FEM of Velcro band number and position, 2021) carries the most directly relevant hook-band content but has no DOI or arXiv id in the hit record, so it is not cited here.
