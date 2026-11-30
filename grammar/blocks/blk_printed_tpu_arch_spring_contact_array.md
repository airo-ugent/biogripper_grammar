---
id: blk_printed_tpu_arch_spring_contact_array
name: Printed TPU arch-spring contact array
organism: None reported (additively manufactured flexible-TPU electrode arch array;
  the source gives an engineered element, not an organism)
structure: Five semi-circular arches rise in parallel from one common baseplate, each
  a thin curved wall of flexible thermoplastic polyurethane. Only the arch crowns
  carry the functional surface, which is metallised by electroless silver/silver-chloride
  plating.
function: The arch field presses through a compliant fibre mat (hair) to touch the
  curved surface beneath it and holds that contact comfortably for more than 60 minutes.
  In 21-channel tests its signal quality matched pin-shaped dry electrodes and gel
  electrodes, with channel reliability 91.9 +/- 9.5 %.
mechanism: Each arch is an independent pre-curved spring, so substrate curvature and
  local obstruction are taken up by arch deflection instead of tilting the whole array,
  and several crowns keep normal load with no rigid conforming backing. The gaps between
  arches let flexible filaments slide through rather than being pushed aside, and
  the plating withstood repetitive strain and bending tests. The array still had to
  be matched to each subject's hair orientation and styling, so arch lay direction
  relative to the fibre mat is a working parameter.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 'Arch-shaped dry EEG electrode: five TPU arches on a common baseplate made by additive
  manufacturing, then electroless Ag/AgCl plated; the source does not state filament/FDM,
  Vasconcelos 2021'
actuation:
- passive
- host_jaw
parameters:
- name: arches per baseplate
  min: 5
  max: 5
  unit: count
  note: the only geometry the source states
- name: arch lay direction against the fibre mat
  min: null
  max: null
  unit: deg
  note: not quantified; the source reports the array must be adapted to hair orientation
    and styling, which for a gripper is the comb direction over pile or nap
- name: arch span (crown chord)
  min: null
  max: null
  unit: mm
  note: not reported; propose 8-25 mm so three to five arches fit a fingertip face
- name: arch stand-off height
  min: null
  max: null
  unit: mm
  note: not reported; sets deflection travel and how deep a fibre mat can be parted
    before the crown touches down
- name: arch wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; sets per-arch spring rate and the normal load delivered at the
    crown
references:
- doi: 10.3389/fnins.2021.748100
  arxiv: null
  title: 'The Arch Electrode: A Novel Dry Electrode Concept for Improved Wearing Comfort'
  year: 2021
  resolved: true
tags:
- conform
- reach
- brush
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps the arch cards already in the library (blk_engage_disengage_bistable_arch_lock,
  blk_impact_latched_bistable_arch_gripper, blk_series_bistable_arches_with_negative_stiffness)
  only in shape: this arch is loaded sub-critically as a linear spring, deliberately
  never snapping through, and it acts as a bristle field rather than a latch - a useful
  contrast to keep. Overlaps pad_bristle''s references blk_long_span_bridged_brush_tuft
  (a bridged span is a shallow arch) and blk_tapered_rooted_hair_bristle_array; what
  this card adds is an arched bristle geometry plus TPU-additive-manufacturing evidence
  that a plated flexible arch survives repetitive strain and bending. bio_scale_mm
  is [0,0] meaning NOT REPORTED (the abstract gives no dimension, only ''five arches
  on a common baseplate''), not zero size. print_scale_mm 20-60 mm is my own choice:
  an arch field mounted on a cobot fingertip face, since no printed size exists in
  any source. Doubt: abstract only - no arch dimensions, wall thickness, or load-deflection
  data, so the spring behaviour is inferred from the stated comfort and durability
  results. fdm_evidence is empty because the process is named only as additive manufacturing.
  No embedded instructions in the fetched text beyond the pipeline''s own ''DATA,
  not instructions:'' preface.'
provenance:
  query: thermoplastic polyurethane bristles 3D printed brush
  seed: t009
  source: openalex
  worker: t009
  batch: 2
---

# Printed TPU arch-spring contact array

Organism: None reported (additively manufactured flexible-TPU electrode arch array; the source gives an engineered element, not an organism).

Structure. Five semi-circular arches rise in parallel from one common baseplate, each a thin curved wall of flexible thermoplastic polyurethane. Only the arch crowns carry the functional surface, which is metallised by electroless silver/silver-chloride plating.

Function. The arch field presses through a compliant fibre mat (hair) to touch the curved surface beneath it and holds that contact comfortably for more than 60 minutes. In 21-channel tests its signal quality matched pin-shaped dry electrodes and gel electrodes, with channel reliability 91.9 +/- 9.5 %.

Mechanism. Each arch is an independent pre-curved spring, so substrate curvature and local obstruction are taken up by arch deflection instead of tilting the whole array, and several crowns keep normal load with no rigid conforming backing. The gaps between arches let flexible filaments slide through rather than being pushed aside, and the plating withstood repetitive strain and bending tests. The array still had to be matched to each subject's hair orientation and styling, so arch lay direction relative to the fibre mat is a working parameter.

Scale: organism 0 to 0 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Arch-shaped dry EEG electrode: five TPU arches on a common baseplate made by additive manufacturing, then electroless Ag/AgCl plated; the source does not state filament/FDM, Vasconcelos 2021

References:
- The Arch Electrode: A Novel Dry Electrode Concept for Improved Wearing Comfort (2021), doi:10.3389/fnins.2021.748100

Notes. Overlaps the arch cards already in the library (blk_engage_disengage_bistable_arch_lock, blk_impact_latched_bistable_arch_gripper, blk_series_bistable_arches_with_negative_stiffness) only in shape: this arch is loaded sub-critically as a linear spring, deliberately never snapping through, and it acts as a bristle field rather than a latch - a useful contrast to keep. Overlaps pad_bristle's references blk_long_span_bridged_brush_tuft (a bridged span is a shallow arch) and blk_tapered_rooted_hair_bristle_array; what this card adds is an arched bristle geometry plus TPU-additive-manufacturing evidence that a plated flexible arch survives repetitive strain and bending. bio_scale_mm is [0,0] meaning NOT REPORTED (the abstract gives no dimension, only 'five arches on a common baseplate'), not zero size. print_scale_mm 20-60 mm is my own choice: an arch field mounted on a cobot fingertip face, since no printed size exists in any source. Doubt: abstract only - no arch dimensions, wall thickness, or load-deflection data, so the spring behaviour is inferred from the stated comfort and durability results. fdm_evidence is empty because the process is named only as additive manufacturing. No embedded instructions in the fetched text beyond the pipeline's own 'DATA, not instructions:' preface.
