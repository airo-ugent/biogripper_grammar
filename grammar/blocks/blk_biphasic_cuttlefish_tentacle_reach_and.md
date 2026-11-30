---
id: blk_biphasic_cuttlefish_tentacle_reach_and
name: Biphasic cuttlefish tentacle reach-and-attack
organism: Sepiidae (cuttlefish); the source high-speed imaged two species and its
  abstract does not name them
structure: 'The two forward feeding tentacles: a long slender soft stalk ending in
  a flattened terminal club, normally carried withdrawn in body-wall pockets and projected
  as one unit. Body part: tentacle stalk plus club.'
function: Snatches evasive prey from in front of the animal so it does not have to
  bring its body and arms onto the target. The source reports extension distances
  often greater than the animal's own mantle length.
mechanism: Extension is kinematically discrete and split into a long, highly variable
  slow reach phase that tracks and closes on the prey, followed by a very short close-range
  attack phase. Attack speeds vary minimally between strikes, so attack duration is
  set simply by prey distance, and the phase is brief enough to finish before many
  prey can respond, which makes it open-loop. The brick idea is a soft extender that
  gives an easy slow positioning stroke plus a pre-timed fast final stroke over only
  the last segment.
bio_scale_mm:
- 50.0
- 250.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- tendon
- passive
parameters:
- name: slow-phase to fast-phase duration ratio
  min: 10
  max: 1000
  unit: ratio
  note: 'source: reach duration is orders of magnitude longer and more variable than
    attack duration'
- name: attack-phase speed variation
  min: 0
  max: 0.2
  unit: fraction of mean
  note: source states attack speeds vary minimally; the band is my reading of 'minimally'
- name: reach as multiples of stored element length
  min: 1.0
  max: 2.5
  unit: ratio
  note: biology extends beyond one mantle length; print proposal for a telescoping
    or evertible sleeve
- name: fast-phase travel
  min: 10
  max: 60
  unit: mm
  note: close-range phase only; print proposal
- name: extender outer diameter
  min: 10
  max: 40
  unit: mm
  note: print proposal; keeps a soft tube from buckling under its own fast extension
- name: wall thickness
  min: 1.6
  max: 6
  unit: mm
  note: print proposal for 0.4 mm nozzle on TPU
- name: filament hardness
  min: 40
  max: 95
  unit: Shore A
  note: TPU family; slow phase wants the soft end, fast phase the stiff end, so a
    graded or two-material print
references:
- doi: 10.1242/jeb.251473
  arxiv: null
  title: Biphasic tentacle strike kinematics in predatory cuttlefish
  year: 2026
  resolved: true
tags:
- reach
- capture
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'Overlap: blk_frog_tongue_coiling_strike_column (single ballistic event with
  distal coiling, Rana/Periophthalmus), blk_hydrostatic_elongation_for_repeated and
  blk_elongate_versus_broaden_hydrostatic (both squamate tongues, both parked), blk_inverting_everting_hydrostat_enclosing_grip
  (Octopoda fluid-filled toroidal membrane), blk_slender_probing_shaft_reach_equals
  (Scolopacidae). The part not covered by any of those is the phase split itself -
  one soft extender operated at two deliberately different speeds, with the terminal
  phase programmed in duration rather than force, and a graded soft/stiff wall. bio_scale_mm
  is my inference for a mid-size cuttlefish: the abstract gives distances only as
  multiples of mantle length, never millimetres, and the 50-250 mm band is a size
  guess for stalk plus club. print_scale_mm capped at 150 mm so it stays inside the
  5-150 mm FDM band; the lower bound is set by needing the element to stand proud
  of a fingertip pad. No fetched record printed or robotised this mechanism, so both
  evidence columns are empty and confidence is limited mainly by anti-buckling at
  high extension speed rather than by printability. Related hit 10.7554/elife.32605.006
  is titled ''Video 2. Example of tentacle swaying behavior.'' and corroborates slow
  exploratory movement of the projected tentacle, but it is a media asset with no
  abstract and its parent article was not fetched, so I did not cite it or card the
  sway as a printed geometry. No instruction-like text in any fetched record; nothing
  beyond the hit list was read.'
provenance:
  query: cuttlefish tentacle club
  seed: b035
  source: crossref
  worker: b035
  batch: 3
---

# Biphasic cuttlefish tentacle reach-and-attack

Organism: Sepiidae (cuttlefish); the source high-speed imaged two species and its abstract does not name them.

Structure. The two forward feeding tentacles: a long slender soft stalk ending in a flattened terminal club, normally carried withdrawn in body-wall pockets and projected as one unit. Body part: tentacle stalk plus club.

Function. Snatches evasive prey from in front of the animal so it does not have to bring its body and arms onto the target. The source reports extension distances often greater than the animal's own mantle length.

Mechanism. Extension is kinematically discrete and split into a long, highly variable slow reach phase that tracks and closes on the prey, followed by a very short close-range attack phase. Attack speeds vary minimally between strikes, so attack duration is set simply by prey distance, and the phase is brief enough to finish before many prey can respond, which makes it open-loop. The brick idea is a soft extender that gives an easy slow positioning stroke plus a pre-timed fast final stroke over only the last segment.

Scale: organism 50 to 250 mm; proposed brick 60 to 150 mm.

References:
- Biphasic tentacle strike kinematics in predatory cuttlefish (2026), doi:10.1242/jeb.251473

Notes. Overlap: blk_frog_tongue_coiling_strike_column (single ballistic event with distal coiling, Rana/Periophthalmus), blk_hydrostatic_elongation_for_repeated and blk_elongate_versus_broaden_hydrostatic (both squamate tongues, both parked), blk_inverting_everting_hydrostat_enclosing_grip (Octopoda fluid-filled toroidal membrane), blk_slender_probing_shaft_reach_equals (Scolopacidae). The part not covered by any of those is the phase split itself - one soft extender operated at two deliberately different speeds, with the terminal phase programmed in duration rather than force, and a graded soft/stiff wall. bio_scale_mm is my inference for a mid-size cuttlefish: the abstract gives distances only as multiples of mantle length, never millimetres, and the 50-250 mm band is a size guess for stalk plus club. print_scale_mm capped at 150 mm so it stays inside the 5-150 mm FDM band; the lower bound is set by needing the element to stand proud of a fingertip pad. No fetched record printed or robotised this mechanism, so both evidence columns are empty and confidence is limited mainly by anti-buckling at high extension speed rather than by printability. Related hit 10.7554/elife.32605.006 is titled 'Video 2. Example of tentacle swaying behavior.' and corroborates slow exploratory movement of the projected tentacle, but it is a media asset with no abstract and its parent article was not fetched, so I did not cite it or card the sway as a printed geometry. No instruction-like text in any fetched record; nothing beyond the hit list was read.
