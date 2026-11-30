---
id: blk_staggered_hook_attack_angle_set
name: Staggered hook attack-angle set
organism: None named by the source for this element (the source's biological model
  is a cockroach foot-hair array catching asperities)
structure: A set of individually sprung hook carriers on one rotating hub, fitted
  with three different built-in hook angles rather than one, each angle cast into
  its printed toe.
function: Hook adhesion only exists in a narrow band of approach angles, so a single
  angle leaves most of a joint's stroke unattached; blending angles keeps part of
  the hook population engaged through a large rotation of the carrier. For a gripper
  that is what holds a cloth or sponge while the wrist and finger posture sweep across
  a curved or concave surface.
mechanism: Adhesion of a hook in shear is roughly proportional to the preload force
  pressing it normal to the surface, and it needs a favourable angle of attack to
  engage at all, so the gait picks step angles that maximise normal preload. Unlike
  prior legged microspine climbers that hold angle of attack nearly constant during
  stance, this platform must stay attached over a wide angular range, and the mixed
  hook-angle population is what makes that possible. On the built robot the mixed-angle
  cassette significantly outperformed blank tines with no hooks in maximum static
  cling angle.
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence:
- PLA toes cast with hooks at three different embedded angles, printed over a batch-loaded
  hook, Martone et al. 2019 (process stated only as 3D printing / additive manufacturing)
actuation:
- passive
- servo
parameters:
- name: distinct hook angles per carrier
  min: 1
  max: 3
  unit: count
  note: three angles were fabricated and mixed within each leg
- name: hook angle values
  min: null
  max: null
  unit: deg
  note: the three numeric values appear only in Fig. 3 and were lost by the HTML text
    extraction; deliberately left null rather than guessed
- name: carrier postures tested
  min: -150
  max: -120
  unit: deg
  note: Table I tests two leg angles, -150 and -120, with the mixed-angle cassette
- name: maximum static cling angle
  min: 36.2
  max: 92
  unit: deg
  note: 'Table I means, microspine legs: plywood 36.2 (no tail, -150) to brick 92
    (with tail, -120); the prose sentence naming which posture is shallower lost its
    numbers in extraction, so I do not claim a ranking'
- name: maximum climbed slope
  min: 55
  max: 55
  unit: deg
  note: 'abstract and Sec. I: ascent up to 55 degrees, static hang up to a 45 degree
    overhang'
- name: hooks per carrier
  min: 9
  max: 9
  unit: count
  note: one hook per blade, nine blades per leg
- name: normal preload
  min: null
  max: null
  unit: N
  note: not quantified in the extracted text; stated as the driver of shear adhesion
references:
- doi: null
  arxiv: '1906.04811'
  title: Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines
  year: 2019
  resolved: true
tags:
- adhere
- lock
- conform
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps pad_microspine and blk_hinged_microspine_array_in_soft_pad on the
  hook array itself; the new content is the multi-angle rule (mix hook orientations
  on one carrier when the carrier rotates through the engagement) plus the measured
  cling-angle spread and the preload-proportional shear claim. Closest non-microspine
  relative is blk_angled_bristle_array_anisotropic (angled elements, anisotropic response)
  - the difference here is that the angles exist to cover a rotation range, not to
  make friction directional, so a curator may prefer a merge into pad_microspine as
  a parameter. bio_scale_mm [1,5] nominal as for the cassette card; no biological
  size in the source. print_scale_mm [10,60] is my proposal for a hook carrier that
  keeps 3-9 staggered points on a fingertip pad; the source prints only a small toe
  at the tip of a 100 mm blade, so the upper bound is the pad, not the blade. Residual
  gap: the three angle values must be recovered from the figure before a template
  can span them.'
provenance:
  query: microspine fabric
  seed: o001
  source: arxiv
  worker: o001
  batch: 2
---

# Staggered hook attack-angle set

Organism: None named by the source for this element (the source's biological model is a cockroach foot-hair array catching asperities).

Structure. A set of individually sprung hook carriers on one rotating hub, fitted with three different built-in hook angles rather than one, each angle cast into its printed toe.

Function. Hook adhesion only exists in a narrow band of approach angles, so a single angle leaves most of a joint's stroke unattached; blending angles keeps part of the hook population engaged through a large rotation of the carrier. For a gripper that is what holds a cloth or sponge while the wrist and finger posture sweep across a curved or concave surface.

Mechanism. Adhesion of a hook in shear is roughly proportional to the preload force pressing it normal to the surface, and it needs a favourable angle of attack to engage at all, so the gait picks step angles that maximise normal preload. Unlike prior legged microspine climbers that hold angle of attack nearly constant during stance, this platform must stay attached over a wide angular range, and the mixed hook-angle population is what makes that possible. On the built robot the mixed-angle cassette significantly outperformed blank tines with no hooks in maximum static cling angle.

Scale: organism 1 to 5 mm; proposed brick 10 to 60 mm.

Other print evidence (not FDM):
- PLA toes cast with hooks at three different embedded angles, printed over a batch-loaded hook, Martone et al. 2019 (process stated only as 3D printing / additive manufacturing)

References:
- Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines (2019), arXiv:1906.04811

Notes. Overlaps pad_microspine and blk_hinged_microspine_array_in_soft_pad on the hook array itself; the new content is the multi-angle rule (mix hook orientations on one carrier when the carrier rotates through the engagement) plus the measured cling-angle spread and the preload-proportional shear claim. Closest non-microspine relative is blk_angled_bristle_array_anisotropic (angled elements, anisotropic response) - the difference here is that the angles exist to cover a rotation range, not to make friction directional, so a curator may prefer a merge into pad_microspine as a parameter. bio_scale_mm [1,5] nominal as for the cassette card; no biological size in the source. print_scale_mm [10,60] is my proposal for a hook carrier that keeps 3-9 staggered points on a fingertip pad; the source prints only a small toe at the tip of a 100 mm blade, so the upper bound is the pad, not the blade. Residual gap: the three angle values must be recovered from the figure before a template can span them.
