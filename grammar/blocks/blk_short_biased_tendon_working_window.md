---
id: blk_short_biased_tendon_working_window
name: Short-biased tendon working window
organism: Carausius morosus (Indian stick insect), middle leg femur-tibia joint
structure: 'Not a separate organ but the placement of the joint''s working stroke
  on the force-length curve of the extensor tibiae: the curve plateaus at medium fibre
  lengths and falls off nearly linearly at both longer and shorter lengths, and the
  reported working range lies on the short-to-medium side of the plateau.'
function: Gives the muscle usable active force through most of the swing while never
  entering the long-fibre region, where passive force climbs and the fibre has little
  shortening left; the maximum contraction velocity follows a similar curve, so the
  short side keeps speed available too.
mechanism: 'A tendon drive has the same curve: too little take-up and the tendon goes
  slack at one end of travel, too much and the elastic element sits on its steep high-force
  end, burning holding current and overstressing the print. Printed end stops plus
  a fixed anchor offset shift the operating window off centre so the element stays
  between the slack point and the steep rise. Biasing that window toward the short
  end, as the insect does, keeps passive load near its floor through the whole curl.'
bio_scale_mm:
- 1.18
- 2.11
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: element prestrain at joint neutral
  min: 10
  max: 40
  unit: percent of plateau strain
  note: print target chosen so the slack end is never reached; bio analogue is the
    short-to-medium working range
- name: active travel width
  min: 20
  max: 60
  unit: percent of plateau strain
  note: 'bio: working range spans a force rise of only 2 -> 5 mN, i.e. a narrow window
    on a broad curve'
- name: slack take-up limit
  min: 0.5
  max: 3
  unit: mm
  note: minimum tendon take-up kept by the printed stop, route.yaml channel_mm 1.0-3.0
    sets the clamp scale
- name: end-stop range
  min: 30
  max: 120
  unit: deg
  note: printed stops inside dxl_joint range_deg 30-180
- name: anchor offset from joint axis
  min: 0
  max: 6
  unit: mm
  note: route.yaml offset_mm range; shifts where the window sits
references:
- doi: 10.1242/jeb.02729
  arxiv: null
  title: 'The extensor tibiae muscle of the stick insect: biomechanical properties
    of an insect walking leg muscle'
  year: 2007
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: Overlaps card 1 (moment arm sets the excursion-angle relation) and card 3 (passive
  load at the long end), so the curator may merge it; it is kept separate because
  its brick is a routing-and-end-stop design rule for `route` and `dxl_joint`, both
  still source-less, not a new shape. The biological claim rests on two sentences
  of one abstract ('working range lies in the short to medium fibre length range',
  force-length plateau with near-linear decline at both ends); no numeric joint angles
  or strain percentages are reported, so every min/max here is a proposed template
  range and only the 2 -> 5 mN passive rise is a measured value. bio_scale_mm spans
  reported extensor (1.41 +/- 0.23 mm) to flexor (2.11 +/- 0.30 mm) fibre lengths.
  Lower confidence than the other cards because the mechanism is inferred as a design
  rule from a length-tension description rather than from a geometry the paper measures.
provenance:
  query: insect leg muscle joint torque
  seed: s176
  source: crossref
  worker: s176
  batch: 1
---

# Short-biased tendon working window

Organism: Carausius morosus (Indian stick insect), middle leg femur-tibia joint.

Structure. Not a separate organ but the placement of the joint's working stroke on the force-length curve of the extensor tibiae: the curve plateaus at medium fibre lengths and falls off nearly linearly at both longer and shorter lengths, and the reported working range lies on the short-to-medium side of the plateau.

Function. Gives the muscle usable active force through most of the swing while never entering the long-fibre region, where passive force climbs and the fibre has little shortening left; the maximum contraction velocity follows a similar curve, so the short side keeps speed available too.

Mechanism. A tendon drive has the same curve: too little take-up and the tendon goes slack at one end of travel, too much and the elastic element sits on its steep high-force end, burning holding current and overstressing the print. Printed end stops plus a fixed anchor offset shift the operating window off centre so the element stays between the slack point and the steep rise. Biasing that window toward the short end, as the insect does, keeps passive load near its floor through the whole curl.

Scale: organism 1.18 to 2.11 mm; proposed brick 20 to 50 mm.

References:
- The extensor tibiae muscle of the stick insect: biomechanical properties of an insect walking leg muscle (2007), doi:10.1242/jeb.02729

Notes. Overlaps card 1 (moment arm sets the excursion-angle relation) and card 3 (passive load at the long end), so the curator may merge it; it is kept separate because its brick is a routing-and-end-stop design rule for `route` and `dxl_joint`, both still source-less, not a new shape. The biological claim rests on two sentences of one abstract ('working range lies in the short to medium fibre length range', force-length plateau with near-linear decline at both ends); no numeric joint angles or strain percentages are reported, so every min/max here is a proposed template range and only the 2 -> 5 mN passive rise is a measured value. bio_scale_mm spans reported extensor (1.41 +/- 0.23 mm) to flexor (2.11 +/- 0.30 mm) fibre lengths. Lower confidence than the other cards because the mechanism is inferred as a design rule from a length-tension description rather than from a geometry the paper measures.
