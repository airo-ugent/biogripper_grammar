---
id: blk_impact_loaded_printed_clipper_guard_comb
name: Impact-loaded printed clipper guard comb
organism: none (electric-clipper guard comb tooth row)
structure: A rigid guard comb with a row of fine teeth in two body variants - solid
  body and shelled body - modelled from a commercial Philips clipper comb and printed
  in ABS and PLA, tested head-first and leg-first.
function: 'A tooth row that holds a fixed gap while being struck repeatedly: the teeth
  must keep their spacing and survive impact against a hard surface rather than flex.
  It is the stiff-tooth end of the brush family, where a compliant bristle would fail.'
mechanism: Under a drop load the tooth acts as a short cantilever and the failure
  is brittle at the root; a shelled body changes the stress path enough that ABS survives
  where solid PLA snaps, so impact resistance is set by the tooth root wall and the
  filament's ductility, not by tooth length. Freefall impact and explicit-dynamics
  FEA were matched for each material/design pair.
bio_scale_mm:
- 40.0
- 60.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- Customised hair-clipper comb fabricated by fused deposition modelling in ABS and
  PLA, solid-body and shell designs, four models impact-tested, Ali et al. 2022
other_print_evidence:
- Comb 3D model reconstructed with ONSHAPE scanning software and simulated in FEA
  explicit dynamics (modelling, not a print process), Ali et al. 2022
actuation:
- passive
- host_jaw
parameters:
- name: tooth_length_mm
  min: null
  max: null
  unit: mm
  note: not dimensioned in the abstract; taken from the scanned commercial comb
- name: tooth_pitch_mm
  min: null
  max: null
  unit: mm
  note: not reported; the guard gap of the commercial part is the only spacing datum
- name: tooth_root_wall_mm
  min: null
  max: null
  unit: mm
  note: not reported, but solid-versus-shell is the paper's main geometric variable
    and it is the root wall that controls impact survival
- name: body_design
  min: null
  max: null
  unit: categorical
  note: solid | shell; the shell ABS part was judged the most suitable of the four
- name: drop_height_mm
  min: 1524.0
  max: 1670.0
  unit: mm
  note: free-fall test height stated as '5 ft (1.67 m)'; 5 ft is 1524 mm, so the paper's
    own unit conversion is inconsistent
- name: impact_orientation
  min: null
  max: null
  unit: categorical
  note: head drop | leg drop, both simulated and physically dropped
references:
- doi: 10.3390/su14138071
  arxiv: null
  title: Investigation of the Impact Resistance Behavior of Customized Hair Clipper
    Comb Fabricated by Fused Deposition Modeling
  year: 2022
  resolved: true
tags:
- brush
- scrape
- clean
- conform
confidence: 0.7
status: parked
restricted: false
notes: 'Overlap: pad_bristle (blk_gap_sized_conical_bristle_interference, blk_thin_wall_pla_bristle_beats_soft_resin)
  - this is a stiff rake/comb, not a compliant bristle, but it is the only source
  in the seed with a mechanical test on printed teeth, so it bounds tooth-root durability.
  Measured/reported values: free-fall drop from 5 ft (written as 1.67 m, which contradicts
  1524 mm); PLA samples failed on impact, ABS samples sustained it without failure;
  shell ABS design selected as best of the four; maximum impact stresses from explicit-dynamics
  FEA validated against the physical drops; SEM fractography of the failed PLA part
  and the as-printed ABS surface. The abstract reports no numeric stress, force, tooth
  dimension, brushing force or cleaning fraction. No full text was available for this
  hit - abstract-level only. Confidence is high for printing the geometry (a comb
  is a trivial FDM part) and low for transferring its numbers to TPU, since neither
  material tested is in our TPU/PETG list except PLA, and PLA was the one that broke.'
provenance:
  query: 3D printed hair-like structures fused deposition
  seed: w017
  source: openalex
  worker: w017
  batch: 4
---

# Impact-loaded printed clipper guard comb

Organism: none (electric-clipper guard comb tooth row).

Structure. A rigid guard comb with a row of fine teeth in two body variants - solid body and shelled body - modelled from a commercial Philips clipper comb and printed in ABS and PLA, tested head-first and leg-first.

Function. A tooth row that holds a fixed gap while being struck repeatedly: the teeth must keep their spacing and survive impact against a hard surface rather than flex. It is the stiff-tooth end of the brush family, where a compliant bristle would fail.

Mechanism. Under a drop load the tooth acts as a short cantilever and the failure is brittle at the root; a shelled body changes the stress path enough that ABS survives where solid PLA snaps, so impact resistance is set by the tooth root wall and the filament's ductility, not by tooth length. Freefall impact and explicit-dynamics FEA were matched for each material/design pair.

Scale: organism 40 to 60 mm; proposed brick 30 to 60 mm.

FDM evidence:
- Customised hair-clipper comb fabricated by fused deposition modelling in ABS and PLA, solid-body and shell designs, four models impact-tested, Ali et al. 2022

Other print evidence (not FDM):
- Comb 3D model reconstructed with ONSHAPE scanning software and simulated in FEA explicit dynamics (modelling, not a print process), Ali et al. 2022

References:
- Investigation of the Impact Resistance Behavior of Customized Hair Clipper Comb Fabricated by Fused Deposition Modeling (2022), doi:10.3390/su14138071

Notes. Overlap: pad_bristle (blk_gap_sized_conical_bristle_interference, blk_thin_wall_pla_bristle_beats_soft_resin) - this is a stiff rake/comb, not a compliant bristle, but it is the only source in the seed with a mechanical test on printed teeth, so it bounds tooth-root durability. Measured/reported values: free-fall drop from 5 ft (written as 1.67 m, which contradicts 1524 mm); PLA samples failed on impact, ABS samples sustained it without failure; shell ABS design selected as best of the four; maximum impact stresses from explicit-dynamics FEA validated against the physical drops; SEM fractography of the failed PLA part and the as-printed ABS surface. The abstract reports no numeric stress, force, tooth dimension, brushing force or cleaning fraction. No full text was available for this hit - abstract-level only. Confidence is high for printing the geometry (a comb is a trivial FDM part) and low for transferring its numbers to TPU, since neither material tested is in our TPU/PETG list except PLA, and PLA was the one that broke.
