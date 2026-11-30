---
id: blk_shape_memory_hook_thermal_release
name: Shape-memory hook thermal release
organism: Diaspores of flowering plants (the source's stated inspiration; no taxon
  named in what I read)
structure: A hook patch whose micro-hooks are made of a shape memory polymer, printed
  by projection microstereolithography and replicated by moulding, presented as a
  three-dimensional hook-and-loop fastener rather than a coated web.
function: Bonds like an ordinary reusable fastener at room temperature and separates
  at a much lower force once it is warmed, so a hooked joint can be released without
  a hard peel. The hooks deformed during a separation straighten back on heating,
  so the patch keeps working over repeated cycles.
mechanism: Below its transition the polymer is stiff enough that a loaded loop cannot
  open the hook shoulder, so engagement is positive; above it the same hook softens
  and the loop pulls it open instead of catching, so bond strength becomes a temperature
  setting rather than a geometry one. That is also why the deformed hooks recover,
  which is the property the rigid-plant hook does not have. The paper's claim is tunable
  bond strength with on-demand release, demonstrated at room temperature bonding and
  heated release.
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- shape-memory polymer micro-hook patch printed by projection microstereolithography
  (resin) and produced by moulding, Yang 2025
actuation:
- other
- passive
parameters:
- name: hook feature scale
  min: null
  max: null
  unit: mm
  note: the source says micro-hooks made by projection microstereolithography; no
    number survived in the abstract, so treat as unresolved and below FDM capability
    at the original scale
- name: shape-memory transition temperature
  min: null
  max: null
  unit: C
  note: not stated in what I read; the whole mechanism hinges on this number and a
    template cannot be written without it
- name: separation force at room temperature
  min: null
  max: null
  unit: N
  note: reported only as robust bonding; no value in the abstract
- name: separation force after heating
  min: null
  max: null
  unit: N
  note: reported as a significant reduction, unnumbered in the abstract; the ratio
    to the room-temperature value is the parameter that matters
- name: recovery cycles of deformed hooks
  min: null
  max: null
  unit: count
  note: '''repeated uses'' only; no fatigue count in the abstract'
- name: hook array pitch
  min: null
  max: null
  unit: mm
  note: not reported; a printed brick would scale the pitch up to the 4-9 mm range
    used for TPU/PETG hook fields on cloth
references:
- doi: 10.1002/adem.202500114
  arxiv: null
  title: Shape Memory Polymer Based Hook and Loop Fastener for Robust Bonding and
    on Demand Easy Separation
  year: 2025
  resolved: true
tags:
- lock
- adhere
- capture
- stiffen
confidence: 0.35
status: verified
restricted: false
notes: 'WHY IT IS STILL CARDED despite thin evidence: it is the only mechanism in
  the seed that answers an objection the library has already written down against
  its own hook cards - blk_porcupine_quill_retrose_barb_array (''barbs that hold well
  are hard to withdraw, so a printed brick needs a stripper plate, a peel-off withdrawal,
  or a rotating release'') and the burdock cards'' reliance on slip or fibre break
  - and it proposes turning the hook stiffness itself up and down instead of fighting
  the withdrawal. OVERLAP: shares the hooked-skin mechanism with blk_stiffness_switchable_hooked_skin
  (filefish, stiffness switching) and the hook geometry with the three burdock cards;
  it adds a switchable-release route and a resin print of a hook array, which the
  burdock cards lack (both their evidence lists are empty). REASONS THIS IS LIKELY
  NOT PROMOTABLE: (1) promotion criterion 2 excludes thermal and shape-memory actuation,
  and the release here needs heat; (2) fdm_evidence is deliberately empty - the process
  named is projection microstereolithography plus moulding, and I will not call that
  filament; the shape-memory polymer is also outside the TPU 95A / PETG / PLA set,
  with annealing-grade PLA only a weak and unresearched analogue; (3) abstract only
  - the hit carries an OA pdfdirect url but no cached full text, and I cannot fetch,
  so five of six parameters are null and no force, temperature or geometry number
  exists. HONESTY FLAGS: bio_scale_mm [2,10] is my general-knowledge estimate of a
  burr-like diaspore, NOT a source figure, and the source names no taxon, so the biological
  framing is the paper''s one-line inspiration claim only; print_scale_mm [25,80]
  is a proposed fingertip patch. ''other'' actuation = thermal (heating above the
  transition), ''passive'' = ordinary room-temperature hook engagement.'
provenance:
  query: 3D printed hook and loop fastener
  seed: o014
  source: s2
  worker: o014
  batch: 2
---

# Shape-memory hook thermal release

Organism: Diaspores of flowering plants (the source's stated inspiration; no taxon named in what I read).

Structure. A hook patch whose micro-hooks are made of a shape memory polymer, printed by projection microstereolithography and replicated by moulding, presented as a three-dimensional hook-and-loop fastener rather than a coated web.

Function. Bonds like an ordinary reusable fastener at room temperature and separates at a much lower force once it is warmed, so a hooked joint can be released without a hard peel. The hooks deformed during a separation straighten back on heating, so the patch keeps working over repeated cycles.

Mechanism. Below its transition the polymer is stiff enough that a loaded loop cannot open the hook shoulder, so engagement is positive; above it the same hook softens and the loop pulls it open instead of catching, so bond strength becomes a temperature setting rather than a geometry one. That is also why the deformed hooks recover, which is the property the rigid-plant hook does not have. The paper's claim is tunable bond strength with on-demand release, demonstrated at room temperature bonding and heated release.

Scale: organism 2 to 10 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- shape-memory polymer micro-hook patch printed by projection microstereolithography (resin) and produced by moulding, Yang 2025

References:
- Shape Memory Polymer Based Hook and Loop Fastener for Robust Bonding and on Demand Easy Separation (2025), doi:10.1002/adem.202500114

Notes. WHY IT IS STILL CARDED despite thin evidence: it is the only mechanism in the seed that answers an objection the library has already written down against its own hook cards - blk_porcupine_quill_retrose_barb_array ('barbs that hold well are hard to withdraw, so a printed brick needs a stripper plate, a peel-off withdrawal, or a rotating release') and the burdock cards' reliance on slip or fibre break - and it proposes turning the hook stiffness itself up and down instead of fighting the withdrawal. OVERLAP: shares the hooked-skin mechanism with blk_stiffness_switchable_hooked_skin (filefish, stiffness switching) and the hook geometry with the three burdock cards; it adds a switchable-release route and a resin print of a hook array, which the burdock cards lack (both their evidence lists are empty). REASONS THIS IS LIKELY NOT PROMOTABLE: (1) promotion criterion 2 excludes thermal and shape-memory actuation, and the release here needs heat; (2) fdm_evidence is deliberately empty - the process named is projection microstereolithography plus moulding, and I will not call that filament; the shape-memory polymer is also outside the TPU 95A / PETG / PLA set, with annealing-grade PLA only a weak and unresearched analogue; (3) abstract only - the hit carries an OA pdfdirect url but no cached full text, and I cannot fetch, so five of six parameters are null and no force, temperature or geometry number exists. HONESTY FLAGS: bio_scale_mm [2,10] is my general-knowledge estimate of a burr-like diaspore, NOT a source figure, and the source names no taxon, so the biological framing is the paper's one-line inspiration claim only; print_scale_mm [25,80] is a proposed fingertip patch. 'other' actuation = thermal (heating above the transition), 'passive' = ordinary room-temperature hook engagement.
