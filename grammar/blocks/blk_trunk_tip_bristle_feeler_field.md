---
id: blk_trunk_tip_bristle_feeler_field
name: Trunk-tip bristle feeler field
organism: Loxodonta africana and Elephas maximus (trunk-tip vibrissae)
structure: Thick, cylindrical, barely tapered vibrissae seated in very large follicles,
  protruding from skin folds rather than from flat skin, and arranged in high-density
  arrays on the trunk tip and along the ventral trunk ridge. Follicles contain only
  a cavernous sinus crossed by connective-tissue trabeculae, reach into the trunk
  musculature, and have no capsular muscle.
function: They mark contact and edge before the soft tip itself arrives, and because
  the animal does not whisk, contact is produced by trunk movement, so the field reads
  the surface the tip is being pushed across; items balanced on the ventral trunk
  are held against the ridge arrays.
mechanism: Bending a thick, non-tapered shaft transmits load to follicle walls densely
  supplied by lanceolate endings, with 49-190 axons (mean 87) per follicle, giving
  high gain for a shaft that does not need to move on its own. Length is set by abrasion,
  not growth, which trims the field to a working length and makes it lateralised on
  the dominant-use side. Density peaks on the frontal tip and in the pinching zone
  but drops sharply on the most distal finger, leaving the precision contact facet
  nearly bristle-free.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: tip bristle count
  min: 367
  max: 621
  unit: bristles per trunk tip
  note: 'mean +/- sd: Asian 367 +/- 44, African 621 +/- 91 (Deiringer 2023); the printed
    brick takes a fraction of this'
- name: bristle density
  min: null
  max: null
  unit: per cm2
  note: the paper maps density in whiskers per cm2 and states higher frontal-tip than
    lateral density, but gives no numeric density inside the excerpt I have
- name: bristle-free distal facet
  min: null
  max: null
  unit: null
  note: the most distal part of the finger is a zone of markedly low density in both
    species - keep the friction facet clean and ring it with bristles
- name: shaft taper
  min: 0
  max: 0.1
  unit: fraction per unit length
  note: elephant vibrissae show very little tapering compared with a conical rat whisker;
    print the bristle as a cylinder, not a cone
- name: bristle diameter, regional
  min: null
  max: null
  unit: mm
  note: lateral trunk-tip bristles are notably thicker than every other tip region,
    and African thicker than Asian; absolute diameters fall outside the 20,000-character
    excerpt
- name: working length set by abrasion
  min: null
  max: null
  unit: mm
  note: 'length is determined by use, not growth: a TPU bristle collar should be printed
    long and allowed to wear in, or be replaceable'
- name: sensing gain per element
  min: 49
  max: 190
  unit: axons per follicle
  note: mean 87 (newborn Asian elephant); only a rationale for giving a few elements
    Hall or piezo readout rather than all of them
- name: 'mounting: follicle in a fold'
  min: null
  max: null
  unit: null
  note: bristles emerge from skin folds and the follicle reaches into muscle - print
    each bristle rooted in a groove, potting it in a soft overhang
references:
- doi: 10.1038/s42003-023-04945-5
  arxiv: null
  title: The functional anatomy of elephant trunk whiskers
  year: 2023
  resolved: true
- doi: 10.1101/2023.11.15.567239
  arxiv: null
  title: A Myelin Map of Trunk Folds in the Elephant Trigeminal Nucleus
  year: 2023
  resolved: true
tags:
- brush
- clean
- capture
- wipe
- conform
- reach
confidence: 0.72
status: verified
restricted: false
notes: 'OVERLAP: the pad_bristle family (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft,
  blk_thin_wall_pla_bristle_beats_soft_resin) plus blk_artificial_bristle_contact_whisker,
  blk_follicle_potted_sensing_bristle, blk_follicle_mounted_vibrissa_edge_feeler and
  blk_elephant_trunk_graded_skin_papillae cover bristle arrays and follicle-potted
  feelers; the genuinely new material is an elephant-specific density and layout dataset
  for a manipulator tip, and two design rules: leave the distal contact facet bristle-free,
  and set bristle length by abrasion. Also relevant to the class as a debris and pile
  feeler in front of a wiping pad, so the operator learns contact before the pad is
  loaded. The bioRxiv record is the same study as the two eLife records in this seed
  (10.7554/elife.94142.1 and .2); I cite it here only for trunk-fold and fingertip
  magnification context. DOUBT: the excerpt cuts off before any absolute whisker or
  follicle length in mm, so three of my parameters carry null values rather than invented
  numbers; no source printed this mechanism, so fdm_evidence is empty and print_scale_mm
  20-50 mm is my choice for a bristled pad collar around a pinch tip.'
provenance:
  query: elephant trunk tip pinching
  seed: m018
  source: openalex
  worker: m018
  batch: 3
---

# Trunk-tip bristle feeler field

Organism: Loxodonta africana and Elephas maximus (trunk-tip vibrissae).

Structure. Thick, cylindrical, barely tapered vibrissae seated in very large follicles, protruding from skin folds rather than from flat skin, and arranged in high-density arrays on the trunk tip and along the ventral trunk ridge. Follicles contain only a cavernous sinus crossed by connective-tissue trabeculae, reach into the trunk musculature, and have no capsular muscle.

Function. They mark contact and edge before the soft tip itself arrives, and because the animal does not whisk, contact is produced by trunk movement, so the field reads the surface the tip is being pushed across; items balanced on the ventral trunk are held against the ridge arrays.

Mechanism. Bending a thick, non-tapered shaft transmits load to follicle walls densely supplied by lanceolate endings, with 49-190 axons (mean 87) per follicle, giving high gain for a shaft that does not need to move on its own. Length is set by abrasion, not growth, which trims the field to a working length and makes it lateralised on the dominant-use side. Density peaks on the frontal tip and in the pinching zone but drops sharply on the most distal finger, leaving the precision contact facet nearly bristle-free.

Scale: organism 10 to 40 mm; proposed brick 20 to 50 mm.

References:
- The functional anatomy of elephant trunk whiskers (2023), doi:10.1038/s42003-023-04945-5
- A Myelin Map of Trunk Folds in the Elephant Trigeminal Nucleus (2023), doi:10.1101/2023.11.15.567239

Notes. OVERLAP: the pad_bristle family (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft, blk_thin_wall_pla_bristle_beats_soft_resin) plus blk_artificial_bristle_contact_whisker, blk_follicle_potted_sensing_bristle, blk_follicle_mounted_vibrissa_edge_feeler and blk_elephant_trunk_graded_skin_papillae cover bristle arrays and follicle-potted feelers; the genuinely new material is an elephant-specific density and layout dataset for a manipulator tip, and two design rules: leave the distal contact facet bristle-free, and set bristle length by abrasion. Also relevant to the class as a debris and pile feeler in front of a wiping pad, so the operator learns contact before the pad is loaded. The bioRxiv record is the same study as the two eLife records in this seed (10.7554/elife.94142.1 and .2); I cite it here only for trunk-fold and fingertip magnification context. DOUBT: the excerpt cuts off before any absolute whisker or follicle length in mm, so three of my parameters carry null values rather than invented numbers; no source printed this mechanism, so fdm_evidence is empty and print_scale_mm 20-50 mm is my choice for a bristled pad collar around a pinch tip.
