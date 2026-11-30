---
id: blk_air_jet_lift_of_porous_cloth
name: Air-jet lift of porous cloth
organism: None reported (Bernoulli air-jet handling of medical cotton cloth; the source
  names no organism)
structure: A handling head carrying four Bernoulli elements, i.e. small annular air
  orifices arranged as pick points on one plate, mounted on a collaborative robot.
function: It lifts one porous cotton cloth sheet out of a matched stack and moves
  it, one layer at a time, without leaving wrinkles or marks before packaging; reported
  at 100% success and about 6.5 s per sheet on a production line.
mechanism: According to the source, air blown through the elements lifts the top sheet
  without the tool touching it, so no layer is dragged along and nothing presses a
  mark into the fabric. Contact grippers of every kind it compares, suction cups and
  fingers alike, press the cloth and pull several layers or leave a wrinkle. The abstract
  names only the Bernoulli principle and gives no orifice geometry, stand-off or supply
  pressure.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
parameters:
- name: number of pick elements
  min: 4
  max: 4
  unit: count
  note: the source specifies four Bernoulli points on the tool
- name: head footprint
  min: 30
  max: 70
  unit: mm
  note: my proposal; the source gives no dimensions
- name: element orifice diameter
  min: null
  max: null
  unit: mm
  note: not reported; this is the parameter a printed template most needs and the
    one missing
- name: stand-off to cloth
  min: null
  max: null
  unit: mm
  note: not reported; Bernoulli pickup force is strongly stand-off dependent
- name: supply pressure
  min: null
  max: null
  unit: kPa
  note: not reported
- name: cycle time per sheet
  min: 6.5
  max: 6.5
  unit: s
  note: reported for the production-line trial
references:
- doi: 10.1109/icma61710.2024.10633165
  arxiv: null
  title: Handling Collaborative Robot System for Grasping Medical Cotton Cloth Porous
    with Bernoulli Gripper
  year: 2024
  resolved: true
tags:
- capture
- grasp
- clean
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps: this is a second non-contact air element for ''Vortex ring tip for
  breathable fabric'', and it is adjacent to ''Elongated hexagonal wet drainage pockets''
  only in that porosity matters. Its real value to the cloth-holding class is the
  constraint it documents: with stacked limp cloth, any contacting pick point either
  takes several layers or marks the surface, so layer separation is the hard sub-problem
  and an air element is one answer that needs no printed geometry. It is NOT a holding-during-wiping
  mechanism (an air cushion cannot press a wipe into a curved surface), so I rate
  it low and would not promote it as a brick on this evidence. bio_scale_mm is deliberately
  [0,0]: there is no organism and the abstract reports no dimensions, so do not read
  any scale from that pair. No FDM evidence and no stated process at all, so both
  evidence lists are empty even though a four-orifice pickup plate is an obvious PLA
  print; that claim needs its own source. Abstract-only source (no oa_url, no text_file).'
provenance:
  query: gripper tool holding wiping task robot
  seed: m027
  source: s2
  worker: m027
  batch: 3
---

# Air-jet lift of porous cloth

Organism: None reported (Bernoulli air-jet handling of medical cotton cloth; the source names no organism).

Structure. A handling head carrying four Bernoulli elements, i.e. small annular air orifices arranged as pick points on one plate, mounted on a collaborative robot.

Function. It lifts one porous cotton cloth sheet out of a matched stack and moves it, one layer at a time, without leaving wrinkles or marks before packaging; reported at 100% success and about 6.5 s per sheet on a production line.

Mechanism. According to the source, air blown through the elements lifts the top sheet without the tool touching it, so no layer is dragged along and nothing presses a mark into the fabric. Contact grippers of every kind it compares, suction cups and fingers alike, press the cloth and pull several layers or leave a wrinkle. The abstract names only the Bernoulli principle and gives no orifice geometry, stand-off or supply pressure.

Scale: organism 0 to 0 mm; proposed brick 30 to 70 mm.

References:
- Handling Collaborative Robot System for Grasping Medical Cotton Cloth Porous with Bernoulli Gripper (2024), doi:10.1109/icma61710.2024.10633165

Notes. Overlaps: this is a second non-contact air element for 'Vortex ring tip for breathable fabric', and it is adjacent to 'Elongated hexagonal wet drainage pockets' only in that porosity matters. Its real value to the cloth-holding class is the constraint it documents: with stacked limp cloth, any contacting pick point either takes several layers or marks the surface, so layer separation is the hard sub-problem and an air element is one answer that needs no printed geometry. It is NOT a holding-during-wiping mechanism (an air cushion cannot press a wipe into a curved surface), so I rate it low and would not promote it as a brick on this evidence. bio_scale_mm is deliberately [0,0]: there is no organism and the abstract reports no dimensions, so do not read any scale from that pair. No FDM evidence and no stated process at all, so both evidence lists are empty even though a four-orifice pickup plate is an obvious PLA print; that claim needs its own source. Abstract-only source (no oa_url, no text_file).
