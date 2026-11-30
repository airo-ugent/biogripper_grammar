---
id: blk_click_beetle_latched_resilin_thoracic
name: Click beetle latched resilin thoracic spring
organism: Elateridae (click beetles)
structure: 'The spring is the exoskeleton itself: as the joint muscles draw the prosternal
  spine up its latch they deflect a resilient cuticular element and the arched thoracic
  wall, so catch and elastic store are charged by the same motion. A small internal
  lever behind the joint transmits the muscle pull into that deflection.'
function: Elastic recoil of this spring-like mechanism throws the beetle into the
  air, the event that high-speed synchrotron X-ray imaging resolved. Because the latch
  carries the deflected spring, the animal keeps the joint primed for long periods
  at zero muscle cost.
mechanism: 'Closing motion charges a compliant element while a latch holds the resulting
  load, so a large potential output is banked as a static, power-free state until
  slip starts. When the latch slips the stored deflection is released into a few milliseconds
  of angular motion, which reads as a snap through dead centre. In a brick this is
  a preloaded leaf-spring moulded into a lock segment: jaw closing charges it, the
  latch holds it, a short tendon pull lifts the pawl and the snap kicks the tip -
  enough to flick a held cloth off a pad or push a part clear of the gripper.'
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: spring_leaf_length_mm
  min: 8
  max: 40
  unit: mm
  note: cantilever length inside the segment brick
- name: spring_leaf_thickness_mm
  min: 0.8
  max: 3
  unit: mm
  note: printed wall multiples; sets stiffness fast
- name: tip_deflection_mm
  min: 2
  max: 15
  unit: mm
  note: charged travel before the latch engages
- name: bending_stiffness_N_per_mm
  min: 0.2
  max: 5
  unit: N/mm
  note: TPU 95A at the low end, PLA at the high end
- name: charging_stroke_mm
  min: 3
  max: 20
  unit: mm
  note: jaw travel available to charge it
- name: pawl_lift_release_mm
  min: 0.5
  max: 3
  unit: mm
  note: tendon displacement needed to trip the latch
- name: stored_energy_mJ
  min: 1
  max: 100
  unit: mJ
  note: target for a debris-flick; not a source value
- name: parallel_leaf_count
  min: 1
  max: 4
  unit: count
  note: ganged leaves to raise charge force without raising deflection
references:
- doi: 10.1088/2058-7058/34/03/08
  arxiv: null
  title: Spring and latch mechanism flings click beetles into the air
  year: 2021
  resolved: true
- doi: 10.1109/rcar65431.2025.11139521
  arxiv: null
  title: A Snap Mechanism Imitating the Thoracic Joint of a Click Beetle
  year: 2025
  resolved: true
- doi: 10.1007/s11249-026-02208-y
  arxiv: null
  title: Interfacial Friction and Latch Geometry Govern Slip Initiation in a Click
    Beetle-Inspired Frictional Latch System
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: tip_bistable (blk_venus_flytrap) is also stored-elastic snap-through,
  but a flytrap shell toggles between two stable states with no catch; this brick
  is a latched, singly-stable charged spring with a commanded release, closer to the
  `flexure` plus a pawl than to a bistable shell. Also relates to return_strip (elastic
  element) and to jamming_string (a chain that holds a pose) without their back-drive
  problem. The Physics World item is a news report on synchrotron imaging, a secondary
  source; the primary imaging paper is not in this hit set, so verify before promotion.
  The metafurcal lever sentence is standard elaterid morphology, not stated in the
  abstract I had. The 2025 IEEE RCAR hit is a robotic imitation of this thoracic joint,
  which is the strongest argument that a printed version is buildable, but its fabrication
  route is unstated in the metadata available (title only, no abstract), so it appears
  in neither evidence list - the verifier should fetch it and, if it says filament
  printing, move that evidence here and raise confidence. No source gives spring dimensions;
  parameters are my own FDM design ranges. Print-scale 20-60 mm is the size of a charged
  segment with room for a 15 mm tip deflection.'
provenance:
  query: click beetle latch mechanism
  seed: s026
  source: crossref
  worker: s026
  batch: 1
---

# Click beetle latched resilin thoracic spring

Organism: Elateridae (click beetles).

Structure. The spring is the exoskeleton itself: as the joint muscles draw the prosternal spine up its latch they deflect a resilient cuticular element and the arched thoracic wall, so catch and elastic store are charged by the same motion. A small internal lever behind the joint transmits the muscle pull into that deflection.

Function. Elastic recoil of this spring-like mechanism throws the beetle into the air, the event that high-speed synchrotron X-ray imaging resolved. Because the latch carries the deflected spring, the animal keeps the joint primed for long periods at zero muscle cost.

Mechanism. Closing motion charges a compliant element while a latch holds the resulting load, so a large potential output is banked as a static, power-free state until slip starts. When the latch slips the stored deflection is released into a few milliseconds of angular motion, which reads as a snap through dead centre. In a brick this is a preloaded leaf-spring moulded into a lock segment: jaw closing charges it, the latch holds it, a short tendon pull lifts the pawl and the snap kicks the tip - enough to flick a held cloth off a pad or push a part clear of the gripper.

Scale: organism 2 to 10 mm; proposed brick 20 to 60 mm.

References:
- Spring and latch mechanism flings click beetles into the air (2021), doi:10.1088/2058-7058/34/03/08
- A Snap Mechanism Imitating the Thoracic Joint of a Click Beetle (2025), doi:10.1109/rcar65431.2025.11139521
- Interfacial Friction and Latch Geometry Govern Slip Initiation in a Click Beetle-Inspired Frictional Latch System (2026), doi:10.1007/s11249-026-02208-y

Notes. Overlap: tip_bistable (blk_venus_flytrap) is also stored-elastic snap-through, but a flytrap shell toggles between two stable states with no catch; this brick is a latched, singly-stable charged spring with a commanded release, closer to the `flexure` plus a pawl than to a bistable shell. Also relates to return_strip (elastic element) and to jamming_string (a chain that holds a pose) without their back-drive problem. The Physics World item is a news report on synchrotron imaging, a secondary source; the primary imaging paper is not in this hit set, so verify before promotion. The metafurcal lever sentence is standard elaterid morphology, not stated in the abstract I had. The 2025 IEEE RCAR hit is a robotic imitation of this thoracic joint, which is the strongest argument that a printed version is buildable, but its fabrication route is unstated in the metadata available (title only, no abstract), so it appears in neither evidence list - the verifier should fetch it and, if it says filament printing, move that evidence here and raise confidence. No source gives spring dimensions; parameters are my own FDM design ranges. Print-scale 20-60 mm is the size of a charged segment with room for a 15 mm tip deflection.
