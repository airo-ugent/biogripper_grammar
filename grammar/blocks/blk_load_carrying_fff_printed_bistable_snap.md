---
id: blk_load_carrying_fff_printed_bistable_snap
name: Load-carrying FFF-printed bistable snap strip
organism: none (printed bistable strip element acting as a finger or segment link)
structure: A single printed strip anchored at both ends so it rests curved and can
  be pushed flat, the flat position being the top of the path between two mirrored
  arcs; the arcs are the two rest shapes. Zolfagharian et al. designed this geometry
  by numerical simulation, printed it by fused filament fabrication and used it as
  the flexible link that suspends and displaces a mass.
function: 'In the source it is the elastic suspension of a tuned mass damper: it holds
  the mass at either of two positions with no power and no controller, and the chosen
  stroke is what widens the band over which the absorber reduces vibration. For this
  library the same part is a segment element that latches in one of two shapes and
  carries contact load straight through that latch.'
mechanism: 'Two stable states separated by a snap-through barrier: pushing the strip
  raises the resistance until it reaches the flat state, after which it crosses to
  the far arc cheaply and recatches. Between the two states the element is compliant
  and in either state it is stiff, so a tendon pull or a servo-displaced anchor only
  has to cross the barrier once and then holds the pose with zero power - which is
  the compliant-to-stiff switch this class asks for. Both the barrier height and the
  stroke come from the geometry, so the reported design route is to optimise the bistable
  geometry to the stroke and payload needed.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- Bistable snap-through mechanism 3D-printed by fused filament fabrication and used
  as the flexible link carrying a tuned mass, filament material not stated in the
  abstract, Zolfagharian 2025
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: strip span, anchor to anchor
  min: 40
  max: 90
  unit: mm
  note: my proposal for a cobot finger-segment insert; the abstract gives no specimen
    size
- name: number of stable states
  min: 2
  max: 2
  unit: count
  note: '''two distinct stable states'', stated in the abstract'
- name: snap-through stroke
  min: null
  max: null
  unit: mm
  note: the quantity the authors customise by optimising the geometry; no value in
    the abstract
- name: out-of-plane rise of the resting arc
  min: null
  max: null
  unit: mm
  note: the second geometry dial, moving both the barrier and the stroke; not reported
    in the abstract
- name: strip thickness across the snap path
  min: 1.2
  max: 4
  unit: mm
  note: my proposal, about three to eight printed walls; sets the snap load and whether
    the arc springs rather than yields
- name: payload mass carried through the element
  min: null
  max: null
  unit: g
  note: the source carries a tuned mass on the link; magnitude not in the abstract
- name: material
  min: null
  max: null
  unit: null
  note: FFF process named, filament not stated - pull the paper before assigning PLA,
    PETG or TPU 95A
- name: print orientation of the snap path
  min: null
  max: null
  unit: null
  note: 'my design caution: the snap load follows the as-built section, not the CAD
    section, so the arcs must be drawn to be printed-in (same caution the library
    holds for small FDM bistables)'
references:
- doi: 10.1002/adem.202402233
  arxiv: null
  title: Bistable Mechanisms 3D Printing for Mechanically Programmable Vibration Control
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.7
status: parked
restricted: false
notes: 'Seed j033 (crossref, ''prestressed bistable strip 3D printing''). Only one
  of the ten hits carries an abstract and no hit has a text_file, so the structure/function/mechanism
  paragraphs are my compliant-mechanics framing around that abstract and every number
  above is a proposal, not a measurement. Overlap: variant of blk_fdm_small_scale_bistable_arch_latch
  (FDM bistable, locking and negative stiffness) and of blk_fdm_printed_bistable_compliant_trigger;
  shares the snap-through latch with blk_bistable_snap_through_wrist_orientation and
  blk_engage_disengage_bistable_arch_lock, and tip_bistable / blk_venus_flytrap_bistable_snapping_lobe
  holds the biological version. What it adds over those: (i) a second FFF-printed
  bistable reference whose abstract names fused filament fabrication, and (ii) the
  load-carrying and ambient-temperature reading - blk_print_frozen_bilayer_pre_strain_snap
  already owns the PLA/PETG pre-strain snap ribbon but is switched by heating above
  the glass transition, which is not class (a) actuation, whereas this element is
  switched by force. The source itself is passive vibration control: it demonstrates
  no tendon- or servo-triggered printed build, so this card cannot count toward the
  class (a) quota of eight triggered printed builds, and its filament is unnamed,
  so it does not satisfy the printed PETG-or-PLA snap-ribbon target either. No organism,
  so bio_scale_mm carries the proposed device scale. Not cited although returned by
  the query, each because the hit has an empty abstract and no full text: ''Fabrication
  of Bistable Prestressed Curved-Beam'' (10.1109/imnc.2007.4456268, 2007), ''Design,
  3D printing and testing of architectured materials with bistable interlocks'' (10.1016/j.eml.2016.11.005,
  2017) and ''Soft, Bistable Actuators for Reconfigurable 3D Electronics'' (10.1021/acsami.1c08722.s001
  through .s006, year not given); the batch-02 seed t020 asked for exactly the first
  of these and this seed did not resolve it, so the follow-up fetch is still open.
  ''Prestressed slabs'' (10.1201/9781482271324-22, 2012) is a concrete-deck chapter
  of the Strip Method Design Handbook and is out of scope. No instruction-shaped content
  in any fetched text; the hits file is plain metadata.'
provenance:
  query: prestressed bistable strip 3D printing
  seed: j033
  source: crossref
  worker: j033
  batch: 3
---

# Load-carrying FFF-printed bistable snap strip

Organism: none (printed bistable strip element acting as a finger or segment link).

Structure. A single printed strip anchored at both ends so it rests curved and can be pushed flat, the flat position being the top of the path between two mirrored arcs; the arcs are the two rest shapes. Zolfagharian et al. designed this geometry by numerical simulation, printed it by fused filament fabrication and used it as the flexible link that suspends and displaces a mass.

Function. In the source it is the elastic suspension of a tuned mass damper: it holds the mass at either of two positions with no power and no controller, and the chosen stroke is what widens the band over which the absorber reduces vibration. For this library the same part is a segment element that latches in one of two shapes and carries contact load straight through that latch.

Mechanism. Two stable states separated by a snap-through barrier: pushing the strip raises the resistance until it reaches the flat state, after which it crosses to the far arc cheaply and recatches. Between the two states the element is compliant and in either state it is stiff, so a tendon pull or a servo-displaced anchor only has to cross the barrier once and then holds the pose with zero power - which is the compliant-to-stiff switch this class asks for. Both the barrier height and the stroke come from the geometry, so the reported design route is to optimise the bistable geometry to the stroke and payload needed.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

FDM evidence:
- Bistable snap-through mechanism 3D-printed by fused filament fabrication and used as the flexible link carrying a tuned mass, filament material not stated in the abstract, Zolfagharian 2025

References:
- Bistable Mechanisms 3D Printing for Mechanically Programmable Vibration Control (2025), doi:10.1002/adem.202402233

Notes. Seed j033 (crossref, 'prestressed bistable strip 3D printing'). Only one of the ten hits carries an abstract and no hit has a text_file, so the structure/function/mechanism paragraphs are my compliant-mechanics framing around that abstract and every number above is a proposal, not a measurement. Overlap: variant of blk_fdm_small_scale_bistable_arch_latch (FDM bistable, locking and negative stiffness) and of blk_fdm_printed_bistable_compliant_trigger; shares the snap-through latch with blk_bistable_snap_through_wrist_orientation and blk_engage_disengage_bistable_arch_lock, and tip_bistable / blk_venus_flytrap_bistable_snapping_lobe holds the biological version. What it adds over those: (i) a second FFF-printed bistable reference whose abstract names fused filament fabrication, and (ii) the load-carrying and ambient-temperature reading - blk_print_frozen_bilayer_pre_strain_snap already owns the PLA/PETG pre-strain snap ribbon but is switched by heating above the glass transition, which is not class (a) actuation, whereas this element is switched by force. The source itself is passive vibration control: it demonstrates no tendon- or servo-triggered printed build, so this card cannot count toward the class (a) quota of eight triggered printed builds, and its filament is unnamed, so it does not satisfy the printed PETG-or-PLA snap-ribbon target either. No organism, so bio_scale_mm carries the proposed device scale. Not cited although returned by the query, each because the hit has an empty abstract and no full text: 'Fabrication of Bistable Prestressed Curved-Beam' (10.1109/imnc.2007.4456268, 2007), 'Design, 3D printing and testing of architectured materials with bistable interlocks' (10.1016/j.eml.2016.11.005, 2017) and 'Soft, Bistable Actuators for Reconfigurable 3D Electronics' (10.1021/acsami.1c08722.s001 through .s006, year not given); the batch-02 seed t020 asked for exactly the first of these and this seed did not resolve it, so the follow-up fetch is still open. 'Prestressed slabs' (10.1201/9781482271324-22, 2012) is a concrete-deck chapter of the Strip Method Design Handbook and is out of scope. No instruction-shaped content in any fetched text; the hits file is plain metadata.
