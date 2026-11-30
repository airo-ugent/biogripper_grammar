---
id: blk_constant_ratio_servo_winch_cable_drum
name: Constant-ratio servo winch cable drum
organism: Vertebrata (muscle-tendon unit pulling across a limb joint, abstracted;
  the source is an engineering survey with no organism)
structure: A rotational motor driving a take-up drum whose effective radius does not
  change as cable pays out, so the motor-to-cable transmission ratio stays fixed over
  the whole stroke.
function: No biological function; it supplies the actuator-side condition for accurate
  pose control - cable length inside the workspace, and hence fingertip pose, can
  be inferred from motor angle alone, with no cable sensor left in the hand.
mechanism: With a constant ratio, cable displacement is a linear map of shaft angle
  and the model-based controller stays valid; on a plain cylindrical spool the radius
  grows as layers build and the inference breaks, which is what the survey identifies
  as the bottleneck of standard crane-derived winches. Its proposed concept holds
  the ratio constant while answering the same design requirements, and it is the same
  requirement a printed tendon spool faces when winding 1-2 mm line in finger-sized
  turns.
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: effective_radius_constancy
  min: null
  max: null
  unit: null
  note: the organising requirement of the survey; no numeric geometry in the abstract
- name: winding_layers
  min: 1
  max: 1
  unit: layer
  note: single-layer winding is the practical way to hold the ratio constant on a
    printed drum, and it caps travel at pi x drum diameter
- name: drum_diameter
  min: 25
  max: 60
  unit: mm
  note: not from the source (its winches are crane-scale); set from the brick scale
    implied by an AX-12 class servo hub, see the TPU-skinned servo hand card
- name: cable_diameter
  min: null
  max: null
  unit: mm
  note: not reported; governs ratio drift with layering
- name: backdrivability
  min: null
  max: null
  unit: null
  note: opposite of what a gripper finger wants - pair this drum with the existing
    ratchet or clutch-spool brick rather than rely on the winch alone
references:
- doi: 10.3390/act11100290
  arxiv: null
  title: 'Cable-Driven Parallel Robot Actuators: State of the Art and Novel Servo-Winch
    Concept'
  year: 2022
  resolved: true
tags:
- grasp
- wrap
confidence: 0.4
status: merged
restricted: false
notes: 'Overlap: the spool brick (family actuator, biology none), blk_ratcheting_tendon_tensioning_spool,
  blk_clutch_spool_soft_synergy_drive, and the route brick for tendon routing. Included
  as a design constraint rather than a specimen: it says a cylindrical printed tendon
  spool is open-loop only, and that any tendon brick claiming joint-angle-from-motor-angle
  accuracy needs a constant-ratio drum (single layer, shaped profile, or planetary
  take-up). Weakest card here - no organism, no print evidence, no dimensions - and
  confidence reflects the metre-scale crane context, not printability (a PLA/PETG
  drum prints easily at 25-60 mm). If the orchestrator wants only specimens with printed
  evidence, park this one.'
provenance:
  query: AX-12 servo robot hand
  seed: v048
  source: openalex
  worker: v048
  batch: 2
---

# Constant-ratio servo winch cable drum

Organism: Vertebrata (muscle-tendon unit pulling across a limb joint, abstracted; the source is an engineering survey with no organism).

Structure. A rotational motor driving a take-up drum whose effective radius does not change as cable pays out, so the motor-to-cable transmission ratio stays fixed over the whole stroke.

Function. No biological function; it supplies the actuator-side condition for accurate pose control - cable length inside the workspace, and hence fingertip pose, can be inferred from motor angle alone, with no cable sensor left in the hand.

Mechanism. With a constant ratio, cable displacement is a linear map of shaft angle and the model-based controller stays valid; on a plain cylindrical spool the radius grows as layers build and the inference breaks, which is what the survey identifies as the bottleneck of standard crane-derived winches. Its proposed concept holds the ratio constant while answering the same design requirements, and it is the same requirement a printed tendon spool faces when winding 1-2 mm line in finger-sized turns.

Scale: organism 30 to 120 mm; proposed brick 25 to 60 mm.

References:
- Cable-Driven Parallel Robot Actuators: State of the Art and Novel Servo-Winch Concept (2022), doi:10.3390/act11100290

Notes. Overlap: the spool brick (family actuator, biology none), blk_ratcheting_tendon_tensioning_spool, blk_clutch_spool_soft_synergy_drive, and the route brick for tendon routing. Included as a design constraint rather than a specimen: it says a cylindrical printed tendon spool is open-loop only, and that any tendon brick claiming joint-angle-from-motor-angle accuracy needs a constant-ratio drum (single layer, shaped profile, or planetary take-up). Weakest card here - no organism, no print evidence, no dimensions - and confidence reflects the metre-scale crane context, not printability (a PLA/PETG drum prints easily at 25-60 mm). If the orchestrator wants only specimens with printed evidence, park this one.
