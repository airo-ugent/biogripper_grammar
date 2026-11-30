---
id: blk_bistable_arch_engage_disengage_link_lock
name: Bistable arch engage-disengage link lock
organism: None (engineered compliant mechanism; the source names no organism)
structure: A short in-line segment containing a central bistable arch carrying a clip,
  plus two bistable side arches mounted perpendicular to it with rigid arms at their
  mid-spans, all held in a frame. It is spliced between two points of an existing
  compliant link rather than being a finger by itself.
function: 'It transfers or withholds deformation between the two points it is inserted
  between: engaged it behaves as a rigid member, disengaged it behaves as if absent,
  so the parent compliant finger can curl freely and then hold without any continuous
  energy input.'
mechanism: Flipping the two side arches inward brings their arms up under the clip,
  so the central arch's midspan can no longer move and the segment becomes rigid;
  leaving zero clearance between clip and arms is what makes the locked state stiff.
  Flipping the side arches away releases the clip and the central arch can then snap
  through and back with a low switching force. The bistable arches hold either state
  without power, giving the two states very large and very small stiffness.
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- Engaging-disengaging compliant mechanism with bistable central and side arches plus
  clip and holder, Onyx filament on a Markforged 2 material-extrusion printer, Srivastava
  et al. 2025
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: central arch span
  min: null
  max: null
  unit: mm
  note: one of the three free dimensions of the switching arch; the number is a math
    placeholder in the extracted text
- name: central arch mid-rise
  min: null
  max: null
  unit: mm
  note: sets the two stable profiles together with span; value lost in extraction
- name: arch depth (out-of-plane)
  min: null
  max: null
  unit: mm
  note: the source picks this first, to keep the arch easy to 3D-print; value lost
    in extraction, and it is the knob that maps onto nozzle diameter and layer count
- name: arch width
  min: null
  max: null
  unit: mm
  note: enters the second moment of area and therefore the switching force; value
    lost in extraction
- name: switching force locked to unlocked
  min: null
  max: null
  unit: N
  note: a design target in the source, obtained from the arch equations; the magnitude
    did not survive extraction
- name: travel between the two stable states
  min: null
  max: null
  unit: mm
  note: design target from the same equations; the side-arch travel must exceed the
    clip engagement clearance
- name: locked-state resisting load
  min: 50
  max: 50
  unit: N
  note: 'FEA: with the side arches engaged, the central-arch midspan did not add deflection
    while the load ramped from 0 to 50 N, far above the arch switching force'
- name: switching units per segment
  min: 1
  max: 4
  unit: count
  note: the paper's closing figure shows a segment assembled from four of these units
references:
- doi: 10.1007/978-981-97-5423-6_14
  arxiv: '2511.06039'
  title: Design of an engaging-disengaging compliant mechanism by using bistable arches
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- reach
confidence: 0.75
status: parked
restricted: false
notes: 'New capability for the library: an insert that switches an EXISTING compliant
  link between rigid and free, which none of the current bistable bricks offer (blk_bird_tendon_lock
  and blk_impact_latched_bistable_arch_gripper lock a whole jaw; blk_fdm_small_scale_bistable_arch_latch
  and blk_series_bistable_arches_with_negative are arch latches/negative-stiffness
  stages, not an in-line engage/disengage coupler). Overlaps blk_route/blk_spool tendon
  routing in that the toggle could be a tether stitched to a side-arch midspan. Caveats:
  the paper says only ''Markforged 2 printer and Onyx material'', so the FDM classification
  rests on that machine being a filament-extrusion printer, not on the words FDM/filament;
  Onyx is a chopped-fibre nylon, not TPU/PETG/PLA, so a soft-material print needs
  a thicker arch and will have lower locked-state stiffness than the 50 N shown. bio_scale_mm
  is not an organism: there is none in this source, so it is set equal to the printed
  switching unit. actuation: the paper toggles the arches by direct displacement,
  tendon and servo are our proposed route, passive is the state-holding. No embedded
  instructions in the fetched text (it carries only the launcher''s ''DATA, not instructions''
  header).'
provenance:
  query: printed bistable mechanism
  seed: j007
  source: arxiv
  worker: j007
  batch: 3
---

# Bistable arch engage-disengage link lock

Organism: None (engineered compliant mechanism; the source names no organism).

Structure. A short in-line segment containing a central bistable arch carrying a clip, plus two bistable side arches mounted perpendicular to it with rigid arms at their mid-spans, all held in a frame. It is spliced between two points of an existing compliant link rather than being a finger by itself.

Function. It transfers or withholds deformation between the two points it is inserted between: engaged it behaves as a rigid member, disengaged it behaves as if absent, so the parent compliant finger can curl freely and then hold without any continuous energy input.

Mechanism. Flipping the two side arches inward brings their arms up under the clip, so the central arch's midspan can no longer move and the segment becomes rigid; leaving zero clearance between clip and arms is what makes the locked state stiff. Flipping the side arches away releases the clip and the central arch can then snap through and back with a low switching force. The bistable arches hold either state without power, giving the two states very large and very small stiffness.

Scale: organism 25 to 60 mm; proposed brick 25 to 60 mm.

FDM evidence:
- Engaging-disengaging compliant mechanism with bistable central and side arches plus clip and holder, Onyx filament on a Markforged 2 material-extrusion printer, Srivastava et al. 2025

References:
- Design of an engaging-disengaging compliant mechanism by using bistable arches (2025), doi:10.1007/978-981-97-5423-6_14

Notes. New capability for the library: an insert that switches an EXISTING compliant link between rigid and free, which none of the current bistable bricks offer (blk_bird_tendon_lock and blk_impact_latched_bistable_arch_gripper lock a whole jaw; blk_fdm_small_scale_bistable_arch_latch and blk_series_bistable_arches_with_negative are arch latches/negative-stiffness stages, not an in-line engage/disengage coupler). Overlaps blk_route/blk_spool tendon routing in that the toggle could be a tether stitched to a side-arch midspan. Caveats: the paper says only 'Markforged 2 printer and Onyx material', so the FDM classification rests on that machine being a filament-extrusion printer, not on the words FDM/filament; Onyx is a chopped-fibre nylon, not TPU/PETG/PLA, so a soft-material print needs a thicker arch and will have lower locked-state stiffness than the 50 N shown. bio_scale_mm is not an organism: there is none in this source, so it is set equal to the printed switching unit. actuation: the paper toggles the arches by direct displacement, tendon and servo are our proposed route, passive is the state-holding. No embedded instructions in the fetched text (it carries only the launcher's 'DATA, not instructions' header).
