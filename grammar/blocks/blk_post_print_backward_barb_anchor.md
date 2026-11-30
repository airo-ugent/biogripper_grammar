---
id: blk_post_print_backward_barb_anchor
name: Post-print backward barb anchor
organism: Apis mellifera (honeybee) barbed sting, with parasitic microhooks and porcupine
  quill hooklets named as companion models
structure: A shaft carrying rows of curved barbs that face backwards; the printed
  copy is a needle or anchor whose barbs are printed lying horizontally and then curl
  into the backward-facing shape after the print, with barb thickness and bend curvature
  set by print parameters and material composition.
function: 'Anchoring: the bee''s sting embeds and cannot be pulled straight back out,
  and the printed barbed needle holds in tissue for sustained delivery where a barbless
  one detaches - adhesion 18 times that of a barbless needle.'
mechanism: 'The barb overhang bears against the surrounding material under pull-out
  but deflects flat during insertion, so the device enters easily and locks on withdrawal.
  The lock is switched on after fabrication by a programmed shape change - desolvation-induced
  bending across a crosslink-density gradient in the photocurable polymer, triggered
  by post-print UV exposure - so the geometry that resists withdrawal never has to
  be printed in its engaged state. The same switch-by-shape-change works wet: anisotropically
  swelling hydrogel microhook arrays reconfigure on water contact, and their interlocked
  shear adhesion rises monotonically with exposure time.'
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Backward-facing curved barb microneedle array (tissue adhesion 18x a barbless needle),
  digital light processing of a photocurable polymer with a crosslink-density gradient,
  UV-triggered post-print bending of horizontally printed barbs, Han / Mariani 2020
- The same horizontally printed barbs curling into backward barbs under UV, given
  as an example of 4D printing; resin named, no filament process, Khan 2021 review
actuation:
- passive
- other
parameters:
- name: barb_thickness_mm
  min: null
  max: null
  unit: mm
  note: the source says barb thickness is controlled by printing parameters and material
    composition but gives no value
- name: barb_curvature_radius_mm
  min: 0.3
  max: 2.0
  unit: mm
  note: bend curvature is the lock knob; proposed FDM range, the printed originals
    are hundreds of micrometres
- name: anchor_shaft_mm
  min: 0.5
  max: 5.0
  unit: mm
  note: proposed scale-up from the hundreds-of-micrometres needle to a foam or cloth
    anchor
- name: barb_row_pitch_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: proposed spacing of backward barb rows along the shaft
- name: barb_rows
  min: 2
  max: 12
  unit: count
  note: proposed; pull-out resistance accumulates over rows
- name: flat_print_bend_angle_deg
  min: 0
  max: 120
  unit: deg
  note: print the barb flat then set it backward; the resin reaches the bend by desolvation
    under UV, an FDM build needs a heat-set crease or a dual-duro hinge
- name: insertion_depth_mm
  min: 2
  max: 15
  unit: mm
  note: depth into open-cell foam or a looped face decides how many barbs engage
references:
- doi: 10.1002/adfm.201909197
  arxiv: null
  title: 4D Printing of a Bioinspired Microneedle Array with Backward‐Facing Barbs
    for Enhanced Tissue Adhesion
  year: 2020
  resolved: true
- doi: 10.22270/jddt.v11i5-s.5068
  arxiv: null
  title: '4D Printing: The Dawn of “Smart” Drug Delivery Systems and Biomedical Applications'
  year: 2021
  resolved: true
- doi: 10.1021/acsmacrolett.7b00829
  arxiv: null
  title: Flexible and Shape-Reconfigurable Hydrogel Interlocking Adhesives for High
    Adhesion in Wet Environments Based on Anisotropic Swelling of Hydrogel Microstructures
  year: 2017
  resolved: true
tags:
- adhere
- lock
- capture
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'MEASURED VALUES: backward-facing barbed microneedle tissue adhesion 18 times
  that of a barbless microneedle (Han 2020, DLP); barb thickness and bending curvature
  controlled by printing parameters and material composition, with no numerals; microneedle
  length scale hundreds of micrometres. Hydrogel microhook array (Park 2017): maximum
  shear adhesion 79.9 N/cm^2 after 20 h of swelling versus 9.6 N/cm^2 dry, i.e. a
  732.3% increase, rising monotonically with water-exposure time, from reversible
  interlocking between anisotropically swelling, shape-reconfigurable microhook arrays
  - the wet version of switching a hook lock on after fabrication. Khan 2021 additionally
  describes a pH-triggered tri-layer that changes shape to anchor to the intestinal
  wall at pH 6.5 in porcine small intestine. WHY THIS CARD: the transferable idea
  for a cleaning gripper is print the barb flat and set it backward afterwards (heat-set
  crease, dual-duro TPU/PETG hinge, or moisture response) so a brick anchors into
  open-cell foam or a looped face that a rigid hook would tear; no source builds this
  on a filament printer, hence empty fdm_evidence. OVERLAP: pad_microspine (hook lock
  with steel-insert option); this adds the post-print shape change and the 18x and
  79.9 N/cm^2 numbers. Scales: bio unit is the bee sting apparatus; neither source
  reports organism dimensions or the printed needle''s absolute size beyond ''hundreds
  of micrometres'', so that range is an assumption flagged here.'
provenance:
  query: bioinspired microhook 3D printing
  seed: h015
  source: openalex
  worker: h015
  batch: 4
---

# Post-print backward barb anchor

Organism: Apis mellifera (honeybee) barbed sting, with parasitic microhooks and porcupine quill hooklets named as companion models.

Structure. A shaft carrying rows of curved barbs that face backwards; the printed copy is a needle or anchor whose barbs are printed lying horizontally and then curl into the backward-facing shape after the print, with barb thickness and bend curvature set by print parameters and material composition.

Function. Anchoring: the bee's sting embeds and cannot be pulled straight back out, and the printed barbed needle holds in tissue for sustained delivery where a barbless one detaches - adhesion 18 times that of a barbless needle.

Mechanism. The barb overhang bears against the surrounding material under pull-out but deflects flat during insertion, so the device enters easily and locks on withdrawal. The lock is switched on after fabrication by a programmed shape change - desolvation-induced bending across a crosslink-density gradient in the photocurable polymer, triggered by post-print UV exposure - so the geometry that resists withdrawal never has to be printed in its engaged state. The same switch-by-shape-change works wet: anisotropically swelling hydrogel microhook arrays reconfigure on water contact, and their interlocked shear adhesion rises monotonically with exposure time.

Scale: organism 1 to 3 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Backward-facing curved barb microneedle array (tissue adhesion 18x a barbless needle), digital light processing of a photocurable polymer with a crosslink-density gradient, UV-triggered post-print bending of horizontally printed barbs, Han / Mariani 2020
- The same horizontally printed barbs curling into backward barbs under UV, given as an example of 4D printing; resin named, no filament process, Khan 2021 review

References:
- 4D Printing of a Bioinspired Microneedle Array with Backward‐Facing Barbs for Enhanced Tissue Adhesion (2020), doi:10.1002/adfm.201909197
- 4D Printing: The Dawn of “Smart” Drug Delivery Systems and Biomedical Applications (2021), doi:10.22270/jddt.v11i5-s.5068
- Flexible and Shape-Reconfigurable Hydrogel Interlocking Adhesives for High Adhesion in Wet Environments Based on Anisotropic Swelling of Hydrogel Microstructures (2017), doi:10.1021/acsmacrolett.7b00829

Notes. MEASURED VALUES: backward-facing barbed microneedle tissue adhesion 18 times that of a barbless microneedle (Han 2020, DLP); barb thickness and bending curvature controlled by printing parameters and material composition, with no numerals; microneedle length scale hundreds of micrometres. Hydrogel microhook array (Park 2017): maximum shear adhesion 79.9 N/cm^2 after 20 h of swelling versus 9.6 N/cm^2 dry, i.e. a 732.3% increase, rising monotonically with water-exposure time, from reversible interlocking between anisotropically swelling, shape-reconfigurable microhook arrays - the wet version of switching a hook lock on after fabrication. Khan 2021 additionally describes a pH-triggered tri-layer that changes shape to anchor to the intestinal wall at pH 6.5 in porcine small intestine. WHY THIS CARD: the transferable idea for a cleaning gripper is print the barb flat and set it backward afterwards (heat-set crease, dual-duro TPU/PETG hinge, or moisture response) so a brick anchors into open-cell foam or a looped face that a rigid hook would tear; no source builds this on a filament printer, hence empty fdm_evidence. OVERLAP: pad_microspine (hook lock with steel-insert option); this adds the post-print shape change and the 18x and 79.9 N/cm^2 numbers. Scales: bio unit is the bee sting apparatus; neither source reports organism dimensions or the printed needle's absolute size beyond 'hundreds of micrometres', so that range is an assumption flagged here.
