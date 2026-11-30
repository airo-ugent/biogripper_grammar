---
id: blk_porcupinefish_inflation_erected_spine
name: Porcupinefish inflation-erected spine lock
organism: Diodon holocanthus (long-spined porcupinefish, Diodontidae)
structure: Long spines are set into the body skin and lie folded flat over the animal
  when it is relaxed. Each spine sits in a socket formed by arrays of collagen fibres
  that wrap around its base, and the spines are laterally linked by the same skin.
function: Swallowing or biting pressure makes the fish take in water and inflate,
  raising the spine field into a rigid defensive brush that a predator cannot get
  a grip on. Deflated, the animal is smooth again and can slip into crevices.
mechanism: Inflation stretches the skin, and the fibre sleeve at each base turns that
  stretch into a moment that drives the spine to full erection, so one global input
  switches the whole field at once. Once erect, the same wrap restrains sideways bending,
  so the spine carries flexural and penetrating load instead of flopping, and the
  linked field behaves as one stiff shell. Retracted, the spines offer almost no penetration
  or friction.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: spine length
  min: 10
  max: 40
  unit: mm
  note: NOT reported by Naleway 2016; estimated from the Diodon holocanthus micro-CT
    in its fig. 24
- name: erection angle
  min: 0
  max: 90
  unit: deg
  note: flat-folded to fully erect, per the review's description of erection on inflation
- name: base sleeve wall thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: printed analogue of the collagen fibre wrap; no biological value in the source
- name: spine pitch
  min: 2
  max: 8
  unit: mm
  note: not in source; set so neighbouring spines touch and brace each other when
    erect
- name: pad footprint
  min: 25
  max: 60
  unit: mm
  note: fingertip-pad size for a cobot gripper
- name: inflation-chamber wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: printable membrane that stands in for the body wall; not in source
- name: tip sharpness (tip/base diameter ratio)
  min: 0.05
  max: 0.35
  unit: ratio
  note: not in source; conical spine drawn to a point
references:
- doi: 10.1016/j.msec.2015.10.033
  arxiv: null
  title: Structure and mechanical properties of selected protective systems in marine
    organisms
  year: 2016
  resolved: true
tags:
- grasp
- capture
- lock
- stiffen
confidence: 0.55
status: rejected
restricted: false
notes: 'Overlap: pad_microspine (hinged microspine array in soft pad, caterpillar/cockroach),
  blk_actively_retractable_setae_friction_gate, ''Dual-track rotary microspine grasper'',
  ''Filefish reversed-hook spine skin'' (a relative in the same order, but a passive
  reversed hook with no erection), and for the inflation route ''Pressurized thin
  shell, incompressible core'' and ''Slider-group radial anchor by mechanical inflation''.
  What this card adds is a single-pressure-input erection of an interlocking spine
  field with a fibre collar that locks the erect posture. Weak evidence: the review
  says outright that there is a current lack of knowledge on the mechanical and material
  properties of these spines, and gives no dimension, no angle and no pressure, so
  every bio_scale_mm value here is my estimate and the mechanism is qualitative. print_scale_mm
  [25, 60] is a fingertip-pad footprint (one pad with a 20-40 spine field on a 25-60
  mm square), chosen from our gripper''s pad size, not from the animal. Primary source
  is the review''s ref [178] (Brainerd, J. Morphol. 220 (1994) 243-261, ''Puffer inflation:
  functional morphology of postcranial structures in Diodon holocanthus''), which
  I did not read, so it is not listed in references. No print evidence of any kind
  in the text.'
provenance:
  query: Structure and mechanical properties of selected protective systems in marine
    organisms
  seed: h03
  source: human
  worker: h03
  batch: 2
---

# Porcupinefish inflation-erected spine lock

Organism: Diodon holocanthus (long-spined porcupinefish, Diodontidae).

Structure. Long spines are set into the body skin and lie folded flat over the animal when it is relaxed. Each spine sits in a socket formed by arrays of collagen fibres that wrap around its base, and the spines are laterally linked by the same skin.

Function. Swallowing or biting pressure makes the fish take in water and inflate, raising the spine field into a rigid defensive brush that a predator cannot get a grip on. Deflated, the animal is smooth again and can slip into crevices.

Mechanism. Inflation stretches the skin, and the fibre sleeve at each base turns that stretch into a moment that drives the spine to full erection, so one global input switches the whole field at once. Once erect, the same wrap restrains sideways bending, so the spine carries flexural and penetrating load instead of flopping, and the linked field behaves as one stiff shell. Retracted, the spines offer almost no penetration or friction.

Scale: organism 10 to 40 mm; proposed brick 25 to 60 mm.

References:
- Structure and mechanical properties of selected protective systems in marine organisms (2016), doi:10.1016/j.msec.2015.10.033

Notes. Overlap: pad_microspine (hinged microspine array in soft pad, caterpillar/cockroach), blk_actively_retractable_setae_friction_gate, 'Dual-track rotary microspine grasper', 'Filefish reversed-hook spine skin' (a relative in the same order, but a passive reversed hook with no erection), and for the inflation route 'Pressurized thin shell, incompressible core' and 'Slider-group radial anchor by mechanical inflation'. What this card adds is a single-pressure-input erection of an interlocking spine field with a fibre collar that locks the erect posture. Weak evidence: the review says outright that there is a current lack of knowledge on the mechanical and material properties of these spines, and gives no dimension, no angle and no pressure, so every bio_scale_mm value here is my estimate and the mechanism is qualitative. print_scale_mm [25, 60] is a fingertip-pad footprint (one pad with a 20-40 spine field on a 25-60 mm square), chosen from our gripper's pad size, not from the animal. Primary source is the review's ref [178] (Brainerd, J. Morphol. 220 (1994) 243-261, 'Puffer inflation: functional morphology of postcranial structures in Diodon holocanthus'), which I did not read, so it is not listed in references. No print evidence of any kind in the text.
