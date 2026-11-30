---
id: blk_punch_needle_loop_pile_snag_and_release
name: Punch-needle loop-pile snag and release
organism: none (punch needle and loop-pile base cloth; soft-circuit prototyping tool)
structure: A hollow needle pushes a length of thread through a ground cloth so that
  standing loops appear on the reverse face, a loop pile held only by friction where
  the thread passes the cloth, with no knot and no adhesive.
function: Lets a thread circuit be laid, used and then pulled straight back out without
  cutting the thread or damaging the cloth, so the same textile can be reused across
  prototypes; it is the everyday loop-pile fastening of terry and microfibre.
mechanism: 'Retention comes from the bend in the loop and the through-thickness friction
  of the ground cloth: loading across the cloth plane tightens the loop on whatever
  catches it and locks, while sliding along the thread axis lets the loop walk off
  intact. For a gripper this is a direction-dependent engage/release pair, so a hook
  field can drag or lift a cloth and then be freed by reversing into the sliding direction
  instead of peeling normal to the pile.'
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook_height_mm
  min: 1.5
  max: 4
  unit: mm
  note: proposed; must exceed the standing-loop height to catch
- name: hook_tip_radius_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed; a printed tip is far blunter than a drawn metal hook, which is what
    limits pile engagement
- name: hook_pitch_mm
  min: 2
  max: 5
  unit: mm
  note: proposed
- name: hook_rake_deg
  min: 30
  max: 60
  unit: deg
  note: proposed, matches pad_microspine brick
- name: pile_loop_length_mm
  min: 2
  max: 6
  unit: mm
  note: terry/microfibre pile depth to engage; proposed, paper gives no dimension
- name: ground_cloth_thickness_mm
  min: 0.5
  max: 2
  unit: mm
  note: proposed; friction grip scales with this
references:
- doi: 10.1145/3430524.3440640
  arxiv: null
  title: Punch-Sketching E-textiles
  year: 2021
  resolved: true
tags:
- grasp
- lock
- capture
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: pad_microspine (hook lock, tpu95a|steel_insert hooks) and pad_bristle;
  the new content is not the hook but the release path, an engage-lock across the
  cloth plane versus free-release by sliding along the loop axis, which a hook-on-terry
  wiping pad needs to change stroke direction without stripping itself. Source is
  a CHI design-study paper (three studies: 2 fibre artists, 4 beginners, 10 occupational
  therapists) about a prototyping technique, so the anchoring mechanism is described
  qualitatively and no peel, shear or retention force is measured; nothing to record
  under the measured-value rule and no print evidence of any kind. bio_scale_mm [0.5,
  5] mm is the loop-pile feature scale as inferred from the device (thread through
  a ground cloth), the paper reports no dimensions. print_scale_mm [20, 40] mm is
  a fingertip hook patch that a 0.4 mm nozzle can print in TPU 95A in one pass. Confidence
  reflects that a printed hook at this scale reliably catches terry and microfibre
  pile, not that this paper measured it.'
provenance:
  query: needle gripper textile
  seed: h006
  source: openalex
  worker: h006
  batch: 4
---

# Punch-needle loop-pile snag and release

Organism: none (punch needle and loop-pile base cloth; soft-circuit prototyping tool).

Structure. A hollow needle pushes a length of thread through a ground cloth so that standing loops appear on the reverse face, a loop pile held only by friction where the thread passes the cloth, with no knot and no adhesive.

Function. Lets a thread circuit be laid, used and then pulled straight back out without cutting the thread or damaging the cloth, so the same textile can be reused across prototypes; it is the everyday loop-pile fastening of terry and microfibre.

Mechanism. Retention comes from the bend in the loop and the through-thickness friction of the ground cloth: loading across the cloth plane tightens the loop on whatever catches it and locks, while sliding along the thread axis lets the loop walk off intact. For a gripper this is a direction-dependent engage/release pair, so a hook field can drag or lift a cloth and then be freed by reversing into the sliding direction instead of peeling normal to the pile.

Scale: organism 0.5 to 5 mm; proposed brick 20 to 40 mm.

References:
- Punch-Sketching E-textiles (2021), doi:10.1145/3430524.3440640

Notes. Overlap: pad_microspine (hook lock, tpu95a|steel_insert hooks) and pad_bristle; the new content is not the hook but the release path, an engage-lock across the cloth plane versus free-release by sliding along the loop axis, which a hook-on-terry wiping pad needs to change stroke direction without stripping itself. Source is a CHI design-study paper (three studies: 2 fibre artists, 4 beginners, 10 occupational therapists) about a prototyping technique, so the anchoring mechanism is described qualitatively and no peel, shear or retention force is measured; nothing to record under the measured-value rule and no print evidence of any kind. bio_scale_mm [0.5, 5] mm is the loop-pile feature scale as inferred from the device (thread through a ground cloth), the paper reports no dimensions. print_scale_mm [20, 40] mm is a fingertip hook patch that a 0.4 mm nozzle can print in TPU 95A in one pass. Confidence reflects that a printed hook at this scale reliably catches terry and microfibre pile, not that this paper measured it.
