---
id: blk_probe_and_tug_fibre_engagement_test
name: Probe-and-tug fibre engagement test
organism: Ploceus philippinus (baya weaver); Taeniopygia guttata for the tug action
structure: A closed bill is pushed into a woven wall and then drawn back along the
  insertion axis, in the baya weaver after poking into the wall and pulling a fibre
  out, and in finches given material that has been tied down and can only be tugged.
  The functional unit is a slender probe loaded in line with its own withdrawal.
function: 'It answers what only a tug can answer: is this strand actually engaged,
  or does it merely look placed. The weaver female uses it as a building-standard
  test that decides mate choice, and nest-building birds do it to tied-down material
  as a repeated action in its own right.'
mechanism: 'Engagement is a pull-out force: an interlaced or hooked strand resists
  and loads the neck, a free end slides out almost unloaded, so the same stroke reads
  as a success or a failure signal. Resisting is done by fibre-on-fibre friction in
  the mat, not by the probe, so the probe only needs to hold one fibre firmly while
  pulling axially. The probe face must therefore grip across a pull direction it also
  has to enter against.'
bio_scale_mm:
- 12.0
- 20.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
- tendon
- passive
parameters:
- name: probe tip radius
  min: 0.5
  max: 3
  unit: mm
  note: proposed; small enough to part a woven or pile face without tearing it.
- name: one-way hook pitch on the probe
  min: 1
  max: 5
  unit: mm
  note: proposed; must match the loop pitch of the cloth being tested.
- name: hook depth into the media
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; shallow enough to release on reversal.
- name: axial tug travel
  min: 5
  max: 40
  unit: mm
  note: proposed; the stroke that turns engagement into a measured force.
- name: probe shank wall thickness
  min: 1.2
  max: 3
  unit: mm
  note: proposed; stiff enough that tug load reads at the joint current rather than
    bending the shank away.
- name: engagement force threshold
  min: null
  max: null
  unit: N
  note: no source quantifies it; set empirically per media once the brick is mounted.
references:
- doi: 10.59467/jebs.2024.38.75
  arxiv: null
  title: Selection of Nesting Platform and Architectural Design Significantly Impact
    on Mate Choice in Baya Weaver Bird, Ploceus philippinus Linnaeus 1766
  year: 2024
  resolved: true
- doi: 10.1093/icb/icaa108
  arxiv: null
  title: Neural circuits underlying nest building in male zebra finches.
  year: 2020
  resolved: true
- doi: 10.1098/rspb.2020.3184
  arxiv: null
  title: Object manipulation without hands
  year: 2021
  resolved: true
tags:
- grasp
- lock
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'For cloth and sponge holding this is the verification step rather than the
  holding step: after a pad clamps a wipe face, a short tug with slip force read at
  the joint answers whether the media is engaged, and Edwards 2020 scores tugging
  at tied-down material as a counted behaviour alongside carrying, deposition and
  tucking, so the tug is a discrete natural action, not noise. Sugasawa 2021 supports
  reading force instead of looking: in parrots bill-tip receptors let a grip be set
  on a trunk the bird cannot see because of bill curvature, which is the blind-probe
  case for a tip-mounted gripper. Overlap: the hook geometry itself repeats blk_knit_loop_pitched_compliant_hook_array,
  blk_downward_oriented_prickle_hook_array and blk_burdock_burr_hook_on_a_fibre_loop,
  and the force readout is adjacent to blk_current_limited_servo_grip_load_gate; the
  pull-out-force acceptance criterion is the new content. The baya weaver source is
  a low-citation descriptive field study with no measurements, so the poke-and-pull
  description is the only thing taken from it. bio_scale_mm estimated for a weaver
  bill; no source reports mm.'
provenance:
  query: bird beak manipulation nest material
  seed: m012
  source: s2
  worker: m012
  batch: 3
---

# Probe-and-tug fibre engagement test

Organism: Ploceus philippinus (baya weaver); Taeniopygia guttata for the tug action.

Structure. A closed bill is pushed into a woven wall and then drawn back along the insertion axis, in the baya weaver after poking into the wall and pulling a fibre out, and in finches given material that has been tied down and can only be tugged. The functional unit is a slender probe loaded in line with its own withdrawal.

Function. It answers what only a tug can answer: is this strand actually engaged, or does it merely look placed. The weaver female uses it as a building-standard test that decides mate choice, and nest-building birds do it to tied-down material as a repeated action in its own right.

Mechanism. Engagement is a pull-out force: an interlaced or hooked strand resists and loads the neck, a free end slides out almost unloaded, so the same stroke reads as a success or a failure signal. Resisting is done by fibre-on-fibre friction in the mat, not by the probe, so the probe only needs to hold one fibre firmly while pulling axially. The probe face must therefore grip across a pull direction it also has to enter against.

Scale: organism 12 to 20 mm; proposed brick 40 to 100 mm.

References:
- Selection of Nesting Platform and Architectural Design Significantly Impact on Mate Choice in Baya Weaver Bird, Ploceus philippinus Linnaeus 1766 (2024), doi:10.59467/jebs.2024.38.75
- Neural circuits underlying nest building in male zebra finches. (2020), doi:10.1093/icb/icaa108
- Object manipulation without hands (2021), doi:10.1098/rspb.2020.3184

Notes. For cloth and sponge holding this is the verification step rather than the holding step: after a pad clamps a wipe face, a short tug with slip force read at the joint answers whether the media is engaged, and Edwards 2020 scores tugging at tied-down material as a counted behaviour alongside carrying, deposition and tucking, so the tug is a discrete natural action, not noise. Sugasawa 2021 supports reading force instead of looking: in parrots bill-tip receptors let a grip be set on a trunk the bird cannot see because of bill curvature, which is the blind-probe case for a tip-mounted gripper. Overlap: the hook geometry itself repeats blk_knit_loop_pitched_compliant_hook_array, blk_downward_oriented_prickle_hook_array and blk_burdock_burr_hook_on_a_fibre_loop, and the force readout is adjacent to blk_current_limited_servo_grip_load_gate; the pull-out-force acceptance criterion is the new content. The baya weaver source is a low-citation descriptive field study with no measurements, so the poke-and-pull description is the only thing taken from it. bio_scale_mm estimated for a weaver bill; no source reports mm.
