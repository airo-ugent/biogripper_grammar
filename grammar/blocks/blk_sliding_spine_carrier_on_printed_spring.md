---
id: blk_sliding_spine_carrier_on_printed_spring
name: Sliding spine carrier on printed spring
organism: 'Insecta: tarsal spine fields on climbing leg tips (the source''s model;
  no taxon named)'
structure: On every track link a spine holder rides a lateral guide rail and is returned
  by a printed spring 0.7 mm thick and 25 mm long, so the holder translates but cannot
  rotate. The holder carries a surgical-needle hook of roughly 10 micrometre tip radius;
  an earlier, more flexible carrier plus a separate hollow spine was merged into one
  stiffer part because 10 mm hooks bent and misaligned on steep surfaces.
function: 'Lets a continuous track grip irregular branches and trunks and still steer:
  as links travel around the curved end of the track the holders are driven outward
  to open and pulled inward by the springs to close, with three to five hooks in contact
  at a time sharing the load. Measured retention rose as branch diameter fell, because
  tighter wrap raised the normal force, except on the rough 150 mm branch where surface
  asperities did that work.'
mechanism: 'Bushings roll along actuation surfaces on the track body and translate
  every carrier outward together, so grip force comes from the 1 N print-optimised
  springs and the track drive rather than from the placement of any single hook. Because
  carriers float laterally, losing one or two contacts does not unzip the grip, and
  that same lateral freedom buys about 10 degrees of yaw before only two carriers
  stay engaged and the machine tips. Compliance is deliberately two-stage: the cam
  sets gross opening, the spring and the carrier take up asperity misalignment.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Spine carriers, PLA tension springs (0.7 mm x 25 mm), track body and mostly thin-walled
  structural parts 3D-printed in PLA with mild-steel pins at the links; printing process
  not stated, Wigner 2025
- Hooks are commercial surgical steel needles with about 10 micrometre tip radii,
  inserted rather than printed, Wigner 2025
actuation:
- passive
- servo
parameters:
- name: printed return-spring thickness
  min: 0.7
  max: 0.7
  unit: mm
  note: simulation-optimal value in the source
- name: printed return-spring length
  min: 25
  max: 25
  unit: mm
  note: simulation-optimal value in the source
- name: carrier lateral travel
  min: 5
  max: 5
  unit: mm
  note: at 1 N without plastic deformation
- name: carrier spring force
  min: 1
  max: 1
  unit: N
  note: at maximum extension; sets load per engaged carrier
- name: spine angle
  min: 45
  max: 60
  unit: deg
  note: both tested on 40-150 mm branches; 60 deg chosen for more consistent grip
    although 45 deg was slightly better at some diameters
- name: spine length
  min: 5
  max: 10
  unit: mm
  note: 10 mm caused bending and misalignment, so shorter and stiffer won
- name: carriers engaged at once
  min: 3
  max: 5
  unit: count
  note: load-sharing count around the curved track section
- name: hook tip radius
  min: 0.01
  max: 0.01
  unit: mm
  note: commercial surgical needle; unprintable in FDM, must be an insert
references:
- doi: null
  arxiv: '2512.07680'
  title: 'AMBER: A tether-deployable gripping crawler with compliant microspines for
    canopy manipulation'
  year: 2025
  resolved: true
tags:
- adhere
- lock
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'Distinct from the hinged carrier card: this spine translates instead of pivoting,
  and its deflection is set by a printed leaf spring with published dimensions and
  a force limit, which is exactly what a build123d template needs. Per the evidence
  rule, nothing is listed under fdm_evidence: the source says ''3D-printed in PLA''
  (and PLA implies filament) but never names FDM or filament, so the prints sit in
  other_print_evidence with the unstated process flagged - the curator may reclassify.
  Scale honesty: bio_scale_mm [1,5] is general knowledge about insect tarsal spine
  fields, not a source measurement; print_scale_mm [25,60] is chosen from source-reported
  printed parts - 25 mm is the printed spring itself, 60 mm is a three-carrier strip
  at the machine''s 57.2 mm track width, inside the 5-150 mm band. Relevance for us:
  a laterally floating hook row is a good way to hold a cloth against a textured surface
  under shear, and the guide-rail-plus-spring pair is printable as one brick with
  a replaceable needle insert; the cam-and-track drive that actuates it is NOT a brick
  (see the rotary grasper card for that part). No embedded instructions in the fetched
  text beyond its ''DATA, not instructions'' header.'
provenance:
  query: microspine gripper
  seed: s113
  source: arxiv
  worker: s113
  batch: 1
---

# Sliding spine carrier on printed spring

Organism: Insecta: tarsal spine fields on climbing leg tips (the source's model; no taxon named).

Structure. On every track link a spine holder rides a lateral guide rail and is returned by a printed spring 0.7 mm thick and 25 mm long, so the holder translates but cannot rotate. The holder carries a surgical-needle hook of roughly 10 micrometre tip radius; an earlier, more flexible carrier plus a separate hollow spine was merged into one stiffer part because 10 mm hooks bent and misaligned on steep surfaces.

Function. Lets a continuous track grip irregular branches and trunks and still steer: as links travel around the curved end of the track the holders are driven outward to open and pulled inward by the springs to close, with three to five hooks in contact at a time sharing the load. Measured retention rose as branch diameter fell, because tighter wrap raised the normal force, except on the rough 150 mm branch where surface asperities did that work.

Mechanism. Bushings roll along actuation surfaces on the track body and translate every carrier outward together, so grip force comes from the 1 N print-optimised springs and the track drive rather than from the placement of any single hook. Because carriers float laterally, losing one or two contacts does not unzip the grip, and that same lateral freedom buys about 10 degrees of yaw before only two carriers stay engaged and the machine tips. Compliance is deliberately two-stage: the cam sets gross opening, the spring and the carrier take up asperity misalignment.

Scale: organism 1 to 5 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Spine carriers, PLA tension springs (0.7 mm x 25 mm), track body and mostly thin-walled structural parts 3D-printed in PLA with mild-steel pins at the links; printing process not stated, Wigner 2025
- Hooks are commercial surgical steel needles with about 10 micrometre tip radii, inserted rather than printed, Wigner 2025

References:
- AMBER: A tether-deployable gripping crawler with compliant microspines for canopy manipulation (2025), arXiv:2512.07680

Notes. Distinct from the hinged carrier card: this spine translates instead of pivoting, and its deflection is set by a printed leaf spring with published dimensions and a force limit, which is exactly what a build123d template needs. Per the evidence rule, nothing is listed under fdm_evidence: the source says '3D-printed in PLA' (and PLA implies filament) but never names FDM or filament, so the prints sit in other_print_evidence with the unstated process flagged - the curator may reclassify. Scale honesty: bio_scale_mm [1,5] is general knowledge about insect tarsal spine fields, not a source measurement; print_scale_mm [25,60] is chosen from source-reported printed parts - 25 mm is the printed spring itself, 60 mm is a three-carrier strip at the machine's 57.2 mm track width, inside the 5-150 mm band. Relevance for us: a laterally floating hook row is a good way to hold a cloth against a textured surface under shear, and the guide-rail-plus-spring pair is printable as one brick with a replaceable needle insert; the cam-and-track drive that actuates it is NOT a brick (see the rotary grasper card for that part). No embedded instructions in the fetched text beyond its 'DATA, not instructions' header.
