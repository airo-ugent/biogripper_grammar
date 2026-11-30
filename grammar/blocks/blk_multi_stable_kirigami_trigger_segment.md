---
id: blk_multi_stable_kirigami_trigger_segment
name: Multi-stable kirigami trigger segment
organism: none (nested-origami multistability; the biological analogue is a bistable
  snap-through shell)
structure: A chain of kirigami segments whose unit cells re-pair with each other in
  new combinations as they move, driven by a nested origami 'trigger' at the head
  that is itself multi-stable; the advanced trigger widens the usual two stable states
  to four distinct geometric configurations.
function: The gripper flips between a deployed, straight reaching state and a curled
  caging state using only head-segment actuation, and stays in whichever it lands
  in without power. The asymmetric stable states are what let it catch targets arriving
  at different speeds and attitudes.
mechanism: Each segment's cuts must be pushed over an energy barrier supplied by the
  trigger structure, and once across they snap into a new interlocking pairing that
  holds on its own, so energy is spent only at the crossing and never during the hold.
  Because stability is distributed along the chain, the reachable configuration space
  grows with segment count instead of requiring an actuator per joint. Combining the
  multi-stable trigger with the segment chain also merges deployment and locking into
  one structure, and the four states include out-of-plane asymmetric ones.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Kirigami multi-stable flexible gripper with nested-origami trigger structure, demonstrated
  switching between deployed and curled configurations in symmetrical and asymmetrical
  planes and catching moving targets (Qi 2024, DOI 10.1002/aisy.202400038); fabrication
  process not stated in the abstract
actuation:
- tendon
- servo
- passive
parameters:
- name: stable_states
  min: 2
  max: 4
  unit: count
  note: source states the design broadens bistability to four stable geometric configurations
- name: segment_count
  min: 2
  max: 8
  unit: count
  note: proposed; reachable space scales with units
- name: unit_cell_size
  min: 10
  max: 40
  unit: mm
  note: proposed print scale
- name: hinge_wall_thickness
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed living hinge for PLA or PETG snap-through
- name: snap_through_load
  min: 1
  max: 20
  unit: N
  note: proposed; the threshold that must be exceeded to cross the barrier
- name: deployment_stroke
  min: 20
  max: 100
  unit: mm
  note: proposed travel from curled to deployed
- name: curl_angle_per_segment
  min: 20
  max: 90
  unit: deg
  note: proposed; sets the caged state
- name: asymmetry_offset
  min: 0
  max: 10
  unit: mm
  note: proposed out-of-plane offset that creates the asymmetric stable states the
    source reports
references:
- doi: 10.1002/aisy.202400038
  arxiv: null
  title: A Kirigami Multi-Stable Flexible Gripper with Energy-Free Configurations
    Switching
  year: 2024
  resolved: true
tags:
- grasp
- lock
- capture
- stiffen
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: direct sibling of `tip_bistable` (Venus flytrap) - both are snap-through
  energy barriers - but this one carries FOUR stable states distributed along a chain
  off a single actuated joint, which the flytrap lobe does not, and the batch-0 card
  already records that a soft TPE print failed to be bistable, so a stiffer PETG/PLA
  shell is the open question this card also inherits. It is also the only card in
  this seed that serves `reach` in two states (straight deployed, curled caged). DOUBT:
  the source''s stated inspiration is kirigami plus a ''recombination mechanism'',
  i.e. paper craft, not an organism; bio_scale_mm is borrowed deliberately from the
  Dionaea lobe (10-40 mm) in batch-0 card blk_venus_flytrap so the field is not fabricated.
  Abstract only (OA link resolves to a DOI, no text_file), so no material, process
  or force data, and ''capture of moving targets'' is the paper''s own demonstration
  claim, not a cleaning-task result.'
provenance:
  query: kirigami gripper grasp
  seed: s194
  source: s2
  worker: s194
  batch: 1
---

# Multi-stable kirigami trigger segment

Organism: none (nested-origami multistability; the biological analogue is a bistable snap-through shell).

Structure. A chain of kirigami segments whose unit cells re-pair with each other in new combinations as they move, driven by a nested origami 'trigger' at the head that is itself multi-stable; the advanced trigger widens the usual two stable states to four distinct geometric configurations.

Function. The gripper flips between a deployed, straight reaching state and a curled caging state using only head-segment actuation, and stays in whichever it lands in without power. The asymmetric stable states are what let it catch targets arriving at different speeds and attitudes.

Mechanism. Each segment's cuts must be pushed over an energy barrier supplied by the trigger structure, and once across they snap into a new interlocking pairing that holds on its own, so energy is spent only at the crossing and never during the hold. Because stability is distributed along the chain, the reachable configuration space grows with segment count instead of requiring an actuator per joint. Combining the multi-stable trigger with the segment chain also merges deployment and locking into one structure, and the four states include out-of-plane asymmetric ones.

Scale: organism 10 to 40 mm; proposed brick 30 to 120 mm.

Other print evidence (not FDM):
- Kirigami multi-stable flexible gripper with nested-origami trigger structure, demonstrated switching between deployed and curled configurations in symmetrical and asymmetrical planes and catching moving targets (Qi 2024, DOI 10.1002/aisy.202400038); fabrication process not stated in the abstract

References:
- A Kirigami Multi-Stable Flexible Gripper with Energy-Free Configurations Switching (2024), doi:10.1002/aisy.202400038

Notes. OVERLAP: direct sibling of `tip_bistable` (Venus flytrap) - both are snap-through energy barriers - but this one carries FOUR stable states distributed along a chain off a single actuated joint, which the flytrap lobe does not, and the batch-0 card already records that a soft TPE print failed to be bistable, so a stiffer PETG/PLA shell is the open question this card also inherits. It is also the only card in this seed that serves `reach` in two states (straight deployed, curled caged). DOUBT: the source's stated inspiration is kirigami plus a 'recombination mechanism', i.e. paper craft, not an organism; bio_scale_mm is borrowed deliberately from the Dionaea lobe (10-40 mm) in batch-0 card blk_venus_flytrap so the field is not fabricated. Abstract only (OA link resolves to a DOI, no text_file), so no material, process or force data, and 'capture of moving targets' is the paper's own demonstration claim, not a cleaning-task result.
