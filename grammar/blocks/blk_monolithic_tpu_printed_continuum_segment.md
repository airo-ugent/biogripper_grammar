---
id: blk_monolithic_tpu_printed_continuum_segment
name: Monolithic TPU-printed continuum segment
organism: none (engineered tendon-driven continuum segment; the source describes conventional
  counterparts as rigid vertebrae on a flexible NiTi backbone but claims no organism)
structure: 'A continuum segment printed as one elastic part: the vertebra-like stiff
  blocks, the flexible backbone material between them and the off-axis tendon channels
  are fused in a single filament print, with no assembly couplings left to build.
  Four geometry variants of this single-piece construction were designed and built.
  The abstract gives no absolute dimensions.'
function: Bends a slender arm spatially under tendon pull so a tool tip can go round
  an obstacle and enter a corner, slot or gap. It delivers the function of a tens-of-components
  vertebra-and-backbone segment at one print, removing manual assembly and most of
  the cost.
mechanism: Each tendon runs in a channel offset from the central axis; pulling it
  loads the compliant printed webbing between the blocks, so curvature arises from
  the material itself rather than from pinned joints. Because backbone and vertebrae
  come out of one print, sections that need no assembly features become available
  and local bending stiffness can be varied along the length to tailor performance.
  Measured against a piecewise-constant-curvature model the prototypes held 3.06%
  tip positioning error and lost 23.07% of workspace area relative to the assembled
  design.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence:
- four monolithic tendon-driven continuum robot segments with internal tendon channels,
  TPU or similar elastic filament, Kierbel 2025
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: segment_length_mm
  min: 50
  max: 150
  unit: mm
  note: proposed; abstract reports no dimensions
- name: segment_outer_diameter_mm
  min: 8
  max: 30
  unit: mm
  note: proposed; slenderness sets the narrowest gap the arm can enter, nothing on
    diameter in the abstract
- name: compliant_web_thickness_mm
  min: 1
  max: 4
  unit: mm
  note: proposed; the monolithic alternative to the NiTi backbone, main knob for bending
    stiffness
- name: tendon_channels_per_segment
  min: 3
  max: 4
  unit: count
  note: proposed; count not stated in the abstract
- name: channel_offset_from_axis_mm
  min: 2
  max: 10
  unit: mm
  note: proposed; eccentricity sets bend moment per unit pull
- name: base_to_tip_diameter_taper
  min: 0.6
  max: 1.0
  unit: ratio
  note: scout proposal only; the seed asks for a taper but this source does not report
    one
references:
- doi: 10.1017/s0263574725102191
  arxiv: null
  title: A comparison of monolithic 3D-printed tendon-driven continuum robot designs
  year: 2025
  resolved: true
tags:
- reach
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'Class corner and gap reach: the value is a printable steerable column whose
  diameter, not a joint count, limits where it can go. Overlaps blk_monolithic_compliant_jointed_soft_finger
  and blk_repeatable_stacked_continuum_module (both monolithic, both tendon-bent)
  and blk_spring_spaced_tendon_disc_stack / the vertebra brick (same block-on-flexible-backbone
  construction, but assembled rather than printed as one part); it adds the printed-TPU
  evidence and the two quantified costs of going monolithic (3.06% tip error, 23.07%
  workspace-area loss), which no existing brick carries. Both scale fields are scout
  proposals: the source names a robot, not an organism, and reports no absolute size,
  so bio_scale_mm holds the proposed segment length rather than an anatomy measurement.
  fdm_evidence is justified only because the abstract says filament (TPU or similar
  elastic filament) and says four prototypes were manufactured and tested; the piecewise-constant-curvature
  model is a model, not a print, and the NiTi backbone it replaces is not a print
  either, so other_print_evidence stays empty. Internal channels in TPU on FDM are
  the printability risk (support removal, channel wall bridging), hence 0.75 and not
  higher. No embedded instruction found in any fetched text; no full text was available
  for these hits.'
provenance:
  query: tapered tendon-driven continuum manipulator 3D printed
  seed: c022
  source: crossref
  worker: c022
  batch: 2
---

# Monolithic TPU-printed continuum segment

Organism: none (engineered tendon-driven continuum segment; the source describes conventional counterparts as rigid vertebrae on a flexible NiTi backbone but claims no organism).

Structure. A continuum segment printed as one elastic part: the vertebra-like stiff blocks, the flexible backbone material between them and the off-axis tendon channels are fused in a single filament print, with no assembly couplings left to build. Four geometry variants of this single-piece construction were designed and built. The abstract gives no absolute dimensions.

Function. Bends a slender arm spatially under tendon pull so a tool tip can go round an obstacle and enter a corner, slot or gap. It delivers the function of a tens-of-components vertebra-and-backbone segment at one print, removing manual assembly and most of the cost.

Mechanism. Each tendon runs in a channel offset from the central axis; pulling it loads the compliant printed webbing between the blocks, so curvature arises from the material itself rather than from pinned joints. Because backbone and vertebrae come out of one print, sections that need no assembly features become available and local bending stiffness can be varied along the length to tailor performance. Measured against a piecewise-constant-curvature model the prototypes held 3.06% tip positioning error and lost 23.07% of workspace area relative to the assembled design.

Scale: organism 40 to 120 mm; proposed brick 50 to 150 mm.

FDM evidence:
- four monolithic tendon-driven continuum robot segments with internal tendon channels, TPU or similar elastic filament, Kierbel 2025

References:
- A comparison of monolithic 3D-printed tendon-driven continuum robot designs (2025), doi:10.1017/s0263574725102191

Notes. Class corner and gap reach: the value is a printable steerable column whose diameter, not a joint count, limits where it can go. Overlaps blk_monolithic_compliant_jointed_soft_finger and blk_repeatable_stacked_continuum_module (both monolithic, both tendon-bent) and blk_spring_spaced_tendon_disc_stack / the vertebra brick (same block-on-flexible-backbone construction, but assembled rather than printed as one part); it adds the printed-TPU evidence and the two quantified costs of going monolithic (3.06% tip error, 23.07% workspace-area loss), which no existing brick carries. Both scale fields are scout proposals: the source names a robot, not an organism, and reports no absolute size, so bio_scale_mm holds the proposed segment length rather than an anatomy measurement. fdm_evidence is justified only because the abstract says filament (TPU or similar elastic filament) and says four prototypes were manufactured and tested; the piecewise-constant-curvature model is a model, not a print, and the NiTi backbone it replaces is not a print either, so other_print_evidence stays empty. Internal channels in TPU on FDM are the printability risk (support removal, channel wall bridging), hence 0.75 and not higher. No embedded instruction found in any fetched text; no full text was available for these hits.
