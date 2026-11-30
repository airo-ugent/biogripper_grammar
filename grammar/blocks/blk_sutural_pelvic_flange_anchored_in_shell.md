---
id: blk_sutural_pelvic_flange_anchored_in_shell
name: Sutural pelvic flange anchored in shell
organism: 'Proterochersis robusta (stem turtle) and Pleurodira (side-necked turtles);
  body part: ilium, pubis and ischium where they meet the carapace and plastron'
structure: 'The pelvic bones end in distally expanded, flattened processes that sit
  against the inside of the shell over a broad contact: a rounded sutural face on
  the ilium with a thickened descending process on the carapace, a rounded pubic end
  seated in a shallow plastral depression, and triangular-section ischial laminar
  processes.'
function: It ties the hindlimb girdle to a rigid box so hip reaction loads pass straight
  into the shell; the pubic contact is described as intermediate between the fully
  sutured pleurodire condition and the loose cryptodire one.
mechanism: Load crosses a wide, low-curvature area, which keeps the stress low, while
  the expanded flange profile resists peel and pull-out. Compliance comes from the
  joint's own fibrous tissue and from bending of the flange, not from a hinge. Grading
  the interlock depth therefore grades the same joint from fused-rigid to free.
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: struts per side anchored to the shell
  min: 3
  max: 3
  unit: count
  note: ilium, pubis, ischium, all expanded distally (source)
- name: broad sutural contact radius
  min: 5
  max: 20
  unit: mm
  note: print estimate sized to the load peak under a finger root
- name: flange thickness at the contact
  min: 1.5
  max: 5
  unit: mm
  note: print estimate; thickened descending process is qualitative in the source
- name: edge interlock depth
  min: 0.5
  max: 3
  unit: mm
  note: the knob that resists peel; graded 0 (loose facet) to full (fused suture)
- name: epipubic process length / pubic body length
  min: 0.8
  max: 1.2
  unit: ratio
  note: '''about as long as the remaining pubic body'' (source value, made dimensionless)'
- name: process cross-section
  min: null
  max: null
  unit: shape
  note: rounded for the ilium, triangular for the ischium — use the section to bias
    which way the mount bends
references:
- doi: 10.1186/1471-2148-13-266
  arxiv: null
  title: The girdles of the oldest fossil turtle, Proterochersis robusta, and the
    age of the turtle crown
  year: 2013
  resolved: true
tags:
- lock
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Read in full text. Deliberately kept separate from the pinless-pivot card:
  there the two tethers permit rotation, here the broad flange suppresses it while
  resisting pull-out from the inside of a rigid shell — the mounting problem for a
  finger root or a tendon anchor that must not peel off its shell palm. Overlap: blk_adductor_aponeurosis_band_keeper
  and blk_apodeme_integrated_joint_bearing_shell both carry ''soft load spreader bonded
  to a hard shell'', and blk_thumb_index_snap_pinch family mounts are pin-based, so
  this is a zoology-grounded alternative to a bolted mount. All quantitative values
  except the epipubic ratio and the three-strut count are estimates and flagged; the
  source is descriptive palaeontology with no mechanics or measurements. Scales: no
  size given for the pelvis, so estimated from the 140-230 mm shells reported elsewhere
  in this seed; print scale sized to a finger-root bracket. No FDM or other print
  evidence in this seed, which is why confidence sits at 0.45.'
provenance:
  query: turtle shell scute suture flexibility
  seed: b032
  source: openalex
  worker: b032
  batch: 3
---

# Sutural pelvic flange anchored in shell

Organism: Proterochersis robusta (stem turtle) and Pleurodira (side-necked turtles); body part: ilium, pubis and ischium where they meet the carapace and plastron.

Structure. The pelvic bones end in distally expanded, flattened processes that sit against the inside of the shell over a broad contact: a rounded sutural face on the ilium with a thickened descending process on the carapace, a rounded pubic end seated in a shallow plastral depression, and triangular-section ischial laminar processes.

Function. It ties the hindlimb girdle to a rigid box so hip reaction loads pass straight into the shell; the pubic contact is described as intermediate between the fully sutured pleurodire condition and the loose cryptodire one.

Mechanism. Load crosses a wide, low-curvature area, which keeps the stress low, while the expanded flange profile resists peel and pull-out. Compliance comes from the joint's own fibrous tissue and from bending of the flange, not from a hinge. Grading the interlock depth therefore grades the same joint from fused-rigid to free.

Scale: organism 25 to 60 mm; proposed brick 20 to 50 mm.

References:
- The girdles of the oldest fossil turtle, Proterochersis robusta, and the age of the turtle crown (2013), doi:10.1186/1471-2148-13-266

Notes. Read in full text. Deliberately kept separate from the pinless-pivot card: there the two tethers permit rotation, here the broad flange suppresses it while resisting pull-out from the inside of a rigid shell — the mounting problem for a finger root or a tendon anchor that must not peel off its shell palm. Overlap: blk_adductor_aponeurosis_band_keeper and blk_apodeme_integrated_joint_bearing_shell both carry 'soft load spreader bonded to a hard shell', and blk_thumb_index_snap_pinch family mounts are pin-based, so this is a zoology-grounded alternative to a bolted mount. All quantitative values except the epipubic ratio and the three-strut count are estimates and flagged; the source is descriptive palaeontology with no mechanics or measurements. Scales: no size given for the pelvis, so estimated from the 140-230 mm shells reported elsewhere in this seed; print scale sized to a finger-root bracket. No FDM or other print evidence in this seed, which is why confidence sits at 0.45.
