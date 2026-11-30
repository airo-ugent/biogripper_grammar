---
id: blk_damselfly_seta_backed_squeegee_lamina
name: Damselfly seta-backed squeegee lamina
organism: 'Ischnura elegans (blue-tailed damselfly, Odonata: Coenagrionidae)'
structure: Each foretibia carries a row of long setae from whose shafts a concave
  cuticular lamina develops toward the medial side of the leg, i.e. a brush whose
  bristles are joined into a curved blade. Every seta is a material gradient, resilin-rich
  and soft at the base and harder distally, with the same gradient running outward
  from seta into lamina.
function: 'The device grooms the compound eye and the antennae: the concave lamina
  sweeps the eye''s curved surface while the setae reach between the facets and into
  the gaps around them. Ablating the devices caused a strong increase in contaminated
  eye area after grooming, so the structure measurably removes particles.'
mechanism: 'The lamina is a compliant squeegee that spans asperities and keeps a continuous
  contact band, while the graded setae act as leaf springs that let the blade find
  local curvature and then snap back. Concentrating the elastic protein near the setal
  base makes the deflection almost loss-free, which is what survives thousands of
  short reciprocating strokes without plastic collapse of the bristles. Blade and
  bristles work in series: bristles penetrate grooves and corners, the blade skims
  the land and lifts the debris clear.'
bio_scale_mm:
- 0.4
- 1.5
print_scale_mm:
- 18.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lamina concave radius
  min: 8.0
  max: 30.0
  unit: mm
  note: bio lamina is concave toward the eye it wipes; match this radius to the curved
    surface being cleaned
- name: lamina lip thickness
  min: 0.4
  max: 1.6
  unit: mm
  note: thin edge for the squeegee line, thickening back into the bristle roots
- name: blade chord width
  min: 3.0
  max: 12.0
  unit: mm
  note: wiped band per stroke
- name: setal free length behind blade
  min: 4.0
  max: 12.0
  unit: mm
  note: governs how far the blade can conform before the spring bottoms out
- name: setal spacing
  min: 1.5
  max: 5.0
  unit: mm
  note: pitch of the spring row under the blade
- name: soft fraction of setal length
  min: 0.2
  max: 0.6
  unit: ratio
  note: 'analogue of the resilin gradient: soft base, stiff tip, achievable with dual-durometer
    parts or graded infill'
- name: setal inclination to blade normal
  min: 10
  max: 45
  unit: deg
  note: tilt for a directional wipe and low return drag
- name: stroke depth (normal deflection)
  min: 0.5
  max: 3.0
  unit: mm
  note: how much the gripper must over-press the blade to keep line contact
references:
- doi: 10.3762/bjnano.15.102
  arxiv: null
  title: Functional morphology of cleaning devices in the damselfly Ischnura elegans
    (Odonata, Coenagrionidae)
  year: 2024
  resolved: true
tags:
- wipe
- scrape
- clean
- conform
- brush
confidence: 0.68
status: verified
restricted: false
notes: 'Odonata rather than an ant, but it is the same foretibial grooming-device
  family as the strigil and the only hit in this seed with an ablation test of cleaning
  performance plus an explicit proposal of biomimetic cleaning tools. Strongest candidate
  of the batch for the concave-surface wiping brief: a bristle-sprung squeegee lip
  on a fingertip. Overlaps pad_bristle (biology line) and pad_plain (conforming contact).
  Only the abstract was available; bio_scale_mm is inferred from damselfly leg size,
  not reported. A single-material TPU print cannot reproduce the resilin gradient,
  so the graded-stiffness behaviour is approximate (dual-durometer, or thin-neck geometry).'
provenance:
  query: ant antenna cleaner strigil
  seed: s082
  source: openalex
  worker: s082
  batch: 1
---

# Damselfly seta-backed squeegee lamina

Organism: Ischnura elegans (blue-tailed damselfly, Odonata: Coenagrionidae).

Structure. Each foretibia carries a row of long setae from whose shafts a concave cuticular lamina develops toward the medial side of the leg, i.e. a brush whose bristles are joined into a curved blade. Every seta is a material gradient, resilin-rich and soft at the base and harder distally, with the same gradient running outward from seta into lamina.

Function. The device grooms the compound eye and the antennae: the concave lamina sweeps the eye's curved surface while the setae reach between the facets and into the gaps around them. Ablating the devices caused a strong increase in contaminated eye area after grooming, so the structure measurably removes particles.

Mechanism. The lamina is a compliant squeegee that spans asperities and keeps a continuous contact band, while the graded setae act as leaf springs that let the blade find local curvature and then snap back. Concentrating the elastic protein near the setal base makes the deflection almost loss-free, which is what survives thousands of short reciprocating strokes without plastic collapse of the bristles. Blade and bristles work in series: bristles penetrate grooves and corners, the blade skims the land and lifts the debris clear.

Scale: organism 0.4 to 1.5 mm; proposed brick 18 to 60 mm.

References:
- Functional morphology of cleaning devices in the damselfly Ischnura elegans (Odonata, Coenagrionidae) (2024), doi:10.3762/bjnano.15.102

Notes. Odonata rather than an ant, but it is the same foretibial grooming-device family as the strigil and the only hit in this seed with an ablation test of cleaning performance plus an explicit proposal of biomimetic cleaning tools. Strongest candidate of the batch for the concave-surface wiping brief: a bristle-sprung squeegee lip on a fingertip. Overlaps pad_bristle (biology line) and pad_plain (conforming contact). Only the abstract was available; bio_scale_mm is inferred from damselfly leg size, not reported. A single-material TPU print cannot reproduce the resilin gradient, so the graded-stiffness behaviour is approximate (dual-durometer, or thin-neck geometry).
