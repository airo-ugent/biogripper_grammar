---
id: blk_stink_bug_claw_hooking_of_leaf_hair_pile
name: Stink-bug claw hooking of leaf-hair pile
organism: 'Nezara viridula (southern green stink bug, Heteroptera: Pentatomidae)'
structure: Adult tarsal attachment apparatus - pretarsal claws and tenent setae -
  tested on host-plant leaf surfaces classed as smooth, hairy (erect or helicoidal)
  or waxy, with the devices imaged in a cryo-SEM before and after walking on them.
function: Holds a generalist feeder to whichever host it lands on, including densely
  hairy and wax-coated leaves where a pad cannot reach the cuticle, and keeps working
  after the devices are fouled by wax and debris.
mechanism: On hairy surfaces the claws and setal tips catch individual trichomes,
  so the leaf pile acts as the loop side of a fastener and attachment is interlocking
  rather than area adhesion; measured friction tracks surface morphology, with strong
  reduction where hair and wax geometry defeats the devices (Phaseolus vulgaris).
  Fouling is temporary - after 24 h the damaged, loaded devices had recovered most
  attachment, i.e. the hooked field sheds contaminant during use. The design lesson
  is a hooked rim sized to straddle hairs and foam cells, plus tolerance for intermittent
  loss of grip.
bio_scale_mm:
- 0.3
- 2.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: counterface_surface_class
  min: null
  max: null
  unit: classes
  note: smooth, hairy, waxy (plus two P. vulgaris cultivars differing in hair morphology)
    are the tested variable; read across to plain weave, terry pile and open-cell
    foam
- name: recovery_time_after_fouling
  min: 24
  max: 24
  unit: h
  note: 'the source''s only temporal datum: recovery evaluated after 24 h of rest'
- name: printed_hook_span_vs_pile_height
  min: 2
  max: 6
  unit: mm
  note: 'proposal: spikes must reach past the hair/loop layer to the backing, mirroring
    claw-vs-trichome geometry'
- name: hook_tip_radius
  min: 0.2
  max: 0.8
  unit: mm
  note: proposal for a printed claw tip; source gives cryo-SEM images, no measured
    tip radius
- name: normal_load
  min: null
  max: null
  unit: N
  note: load-cell friction experiments are reported but magnitudes are not in the
    abstract
references:
- doi: 10.1038/s41598-018-29175-2
  arxiv: null
  title: 'Attachment ability of the polyphagous bug Nezara viridula (Heteroptera:
    Pentatomidae) to different host plant surfaces'
  year: 2018
  resolved: true
tags:
- adhere
- capture
- clean
- conform
confidence: 0.55
status: verified
restricted: false
notes: Overlaps blk_beetle_hairy_tarsal_adhesive_pad, blk_self_cleaning_beetle_hairy_pad,
  blk_asymmetric_claw_pulvillus_fur_grip and blk_dentate_claw_slot_for_soft_fibres.
  What it adds is a Heteroptera record (the library's hairy-surface pad cards are
  coleopteran) and, more relevant for a cleaning gripper, evidence that a hooked attachment
  field gets progressively disabled by the substrate's own hairs and wax and then
  recovers after 24 h - a fouling duty cycle that argues for a coarse, open, self-shedding
  hook layout and for replaceable hook faces rather than a dense array. Abstract-only
  read (no text_file supplied for this hit), so no force or dimensional values and
  bio_scale_mm is inferred for a bug tarsus, not source-reported. No print evidence
  of any kind in this source.
provenance:
  query: hooked microstructure attachment
  seed: ro020
  source: openalex
  worker: ro020
  batch: 3
---

# Stink-bug claw hooking of leaf-hair pile

Organism: Nezara viridula (southern green stink bug, Heteroptera: Pentatomidae).

Structure. Adult tarsal attachment apparatus - pretarsal claws and tenent setae - tested on host-plant leaf surfaces classed as smooth, hairy (erect or helicoidal) or waxy, with the devices imaged in a cryo-SEM before and after walking on them.

Function. Holds a generalist feeder to whichever host it lands on, including densely hairy and wax-coated leaves where a pad cannot reach the cuticle, and keeps working after the devices are fouled by wax and debris.

Mechanism. On hairy surfaces the claws and setal tips catch individual trichomes, so the leaf pile acts as the loop side of a fastener and attachment is interlocking rather than area adhesion; measured friction tracks surface morphology, with strong reduction where hair and wax geometry defeats the devices (Phaseolus vulgaris). Fouling is temporary - after 24 h the damaged, loaded devices had recovered most attachment, i.e. the hooked field sheds contaminant during use. The design lesson is a hooked rim sized to straddle hairs and foam cells, plus tolerance for intermittent loss of grip.

Scale: organism 0.3 to 2 mm; proposed brick 12 to 40 mm.

References:
- Attachment ability of the polyphagous bug Nezara viridula (Heteroptera: Pentatomidae) to different host plant surfaces (2018), doi:10.1038/s41598-018-29175-2

Notes. Overlaps blk_beetle_hairy_tarsal_adhesive_pad, blk_self_cleaning_beetle_hairy_pad, blk_asymmetric_claw_pulvillus_fur_grip and blk_dentate_claw_slot_for_soft_fibres. What it adds is a Heteroptera record (the library's hairy-surface pad cards are coleopteran) and, more relevant for a cleaning gripper, evidence that a hooked attachment field gets progressively disabled by the substrate's own hairs and wax and then recovers after 24 h - a fouling duty cycle that argues for a coarse, open, self-shedding hook layout and for replaceable hook faces rather than a dense array. Abstract-only read (no text_file supplied for this hit), so no force or dimensional values and bio_scale_mm is inferred for a bug tarsus, not source-reported. No print evidence of any kind in this source.
