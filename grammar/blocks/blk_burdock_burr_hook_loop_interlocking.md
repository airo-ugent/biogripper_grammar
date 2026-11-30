---
id: blk_burdock_burr_hook_loop_interlocking
name: Burdock burr hook-loop interlocking
organism: Arctium lappa (burdock), recurved bract hooks of the burr fruit head
structure: The burr is a head of stiff bracts whose tips recurve into hard, springy
  hooks, closely packed over the fruit, each hook a short cantilever with a small
  closed tip opening. The engineered counterpart in the only substantive source is
  an array of such hooks made in two tip states, closed and open, from epoxy shape-memory
  polymer.
function: 'In the plant the hooks catch the looped fur and feather pile of passing
  animals and hold the burr until it is groomed or shaken off. For a gripper tip this
  is a dry, repeatable anchor: the patch grips a textile and can then hold, drag or
  wipe with it, with no adhesive or vacuum.'
mechanism: 'Pull-out loads the hook in bending at the recurved tip, so release requires
  the loop to slide over the tip or the stem to straighten; retention is geometric
  latching rather than surface adhesion. The shape-memory version makes the latch
  reversible: heating above the polymer transition switches the same hook array between
  moderate baseline engagement, strongly interlocked, and near-zero-force silent release,
  so detachment force is programmed in material state instead of fixed by geometry.
  Its finite-element model, with a thermo-mechanical polymer description and a stochastic
  loop field, shows the response is set by the coupling of hook geometry and material
  stiffness, and it benchmarks above eight commercial fastener systems on per-hook
  strength.'
bio_scale_mm:
- 5.0
- 15.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: hook_height_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed, not in source; tall enough for one hook to bridge a terry loop,
    thin enough to bend without yielding
- name: hook_pitch_mm
  min: 2.5
  max: 6.0
  unit: mm
  note: proposed; mismatch to the fabric loop pitch so most hooks find a loop
- name: tip_opening_angle_deg
  min: 20
  max: 70
  unit: deg
  note: spans the two hook geometries the source compares, closed tip and open tip
- name: stem_diameter_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed; two to four extrusion widths at a 0.4 mm nozzle, sets bending stiffness
    and pull-out force
- name: tip_radius_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed; the closed-tip catch feature, near the practical FDM minimum feature
- name: engagement_depth_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: proposed; how far a loop travels down the hook flank before it is captured
- name: hooks_per_cm2
  min: 10
  max: 80
  unit: hooks/cm^2
  note: proposed; the source reports strength per hook, so areal density sets total
    holding force
references:
- doi: 10.1002/adem.70769
  arxiv: null
  title: Bioinspired Shape-Memory Hook Fasteners With Programmable Interlocking and
    Silent Release
  year: 2026
  resolved: true
tags:
- adhere
- capture
- lock
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: restates the hook side of pad_microspine (hinged microspine array
  in soft pad; its sources include squirrel-claw asperity hooks and sprung hook cassettes)
  and shares cantilever-post geometry with pad_bristle; kept because it adds the burdock
  hook-fastener family and a latching hook whose retention can be switched rather
  than fixed. FDM EVIDENCE: none. The single substantive source states epoxy shape-memory
  polymer hooks but never says FDM, FFF, fused filament or a filament printer, so
  fdm_evidence stays empty; the abstract does not state any printing at all (thermoset
  epoxy parts are usually moulded or cast), so other_print_evidence is empty rather
  than guessed. MEASURED VALUES: the abstract reports none numerically - only two
  hook geometries (closed, open), three detachment procedures, a benchmark against
  eight commercial fastener systems, ''substantially higher per-hook strength'', and
  ''near-zero-force silent release''; the Mimosa pudica element of the same paper
  is a trigger-response analogy with no data in the abstract. All parameter ranges
  above are proposals for a printed template, not source values, and bio_scale_mm
  is likewise unreported (whole burr head order 5-15 mm, single recurved hook order
  1-3 mm). print_scale_mm 20-50 mm chosen as a hook patch on a fingertip pad, matching
  the 8-40 mm pad-family footprints already in the library. ACTUATION: passive engagement
  by the closing jaws; ''other'' is thermal programming of the shape-memory hooks,
  which no filament brick can copy unless a low-glass-transition TPU is found. SEED
  YIELD: 3 of 4 hits unusable - 10.1038/148726a0 (Latter 1941, burdock dispersal)
  returned an empty abstract so it is not cited; ''Internet In Sites'' (10.1080/10667857.2003.11753026)
  and ''Theory of Biomimicry in Urbanscape'' (no doi or arxiv id) are off-brief. No
  embedded instructions encountered; no full text fetched (hits carry no text_file
  field).'
provenance:
  query: burdock burr hook mechanics
  seed: h005
  source: s2
  worker: h005
  batch: 4
---

# Burdock burr hook-loop interlocking

Organism: Arctium lappa (burdock), recurved bract hooks of the burr fruit head.

Structure. The burr is a head of stiff bracts whose tips recurve into hard, springy hooks, closely packed over the fruit, each hook a short cantilever with a small closed tip opening. The engineered counterpart in the only substantive source is an array of such hooks made in two tip states, closed and open, from epoxy shape-memory polymer.

Function. In the plant the hooks catch the looped fur and feather pile of passing animals and hold the burr until it is groomed or shaken off. For a gripper tip this is a dry, repeatable anchor: the patch grips a textile and can then hold, drag or wipe with it, with no adhesive or vacuum.

Mechanism. Pull-out loads the hook in bending at the recurved tip, so release requires the loop to slide over the tip or the stem to straighten; retention is geometric latching rather than surface adhesion. The shape-memory version makes the latch reversible: heating above the polymer transition switches the same hook array between moderate baseline engagement, strongly interlocked, and near-zero-force silent release, so detachment force is programmed in material state instead of fixed by geometry. Its finite-element model, with a thermo-mechanical polymer description and a stochastic loop field, shows the response is set by the coupling of hook geometry and material stiffness, and it benchmarks above eight commercial fastener systems on per-hook strength.

Scale: organism 5 to 15 mm; proposed brick 20 to 50 mm.

References:
- Bioinspired Shape-Memory Hook Fasteners With Programmable Interlocking and Silent Release (2026), doi:10.1002/adem.70769

Notes. OVERLAP: restates the hook side of pad_microspine (hinged microspine array in soft pad; its sources include squirrel-claw asperity hooks and sprung hook cassettes) and shares cantilever-post geometry with pad_bristle; kept because it adds the burdock hook-fastener family and a latching hook whose retention can be switched rather than fixed. FDM EVIDENCE: none. The single substantive source states epoxy shape-memory polymer hooks but never says FDM, FFF, fused filament or a filament printer, so fdm_evidence stays empty; the abstract does not state any printing at all (thermoset epoxy parts are usually moulded or cast), so other_print_evidence is empty rather than guessed. MEASURED VALUES: the abstract reports none numerically - only two hook geometries (closed, open), three detachment procedures, a benchmark against eight commercial fastener systems, 'substantially higher per-hook strength', and 'near-zero-force silent release'; the Mimosa pudica element of the same paper is a trigger-response analogy with no data in the abstract. All parameter ranges above are proposals for a printed template, not source values, and bio_scale_mm is likewise unreported (whole burr head order 5-15 mm, single recurved hook order 1-3 mm). print_scale_mm 20-50 mm chosen as a hook patch on a fingertip pad, matching the 8-40 mm pad-family footprints already in the library. ACTUATION: passive engagement by the closing jaws; 'other' is thermal programming of the shape-memory hooks, which no filament brick can copy unless a low-glass-transition TPU is found. SEED YIELD: 3 of 4 hits unusable - 10.1038/148726a0 (Latter 1941, burdock dispersal) returned an empty abstract so it is not cited; 'Internet In Sites' (10.1080/10667857.2003.11753026) and 'Theory of Biomimicry in Urbanscape' (no doi or arxiv id) are off-brief. No embedded instructions encountered; no full text fetched (hits carry no text_file field).
