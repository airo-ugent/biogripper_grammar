---
id: blk_cat_tongue_filiform_papillae_rake
name: Cat tongue filiform papillae rake
organism: Felis catus (domestic cat), dorsal-surface filiform papillae
structure: Keratinised mechanical papillae with a broad base and a pointed, sharp
  apex that is thin and curved backwards toward the lingual root; they are the most
  numerous type and cover the whole dorsal surface. They are smallest at the tongue
  apex and grow larger over the mid-body and root, so the roughness is graded front
  to back, while the ventral surface is completely smooth.
function: 'They are the non-taste gripping machinery of the tongue: the source states
  they hold on to pieces of food so these cannot slip out of the mouth and pushes
  them backwards into the pharynx, and that this is why the dorsal surface is very
  rough.'
mechanism: 'Each papilla is a short backward-leaning cantilever spike, so sliding
  the textured face one way digs the tips in while sliding it the other way lays them
  down: a unidirectional friction ratchet rather than isotropic roughness. Adding
  the front-to-back height grading means engagement starts finely at the anterior
  tip and peaks over the root. On a gripper this maps to a dense backward-raked TPU
  bristle field on one face of a wiping pad, with an easy shear stroke and a digging,
  debris-moving return stroke, and the smooth ventral face kept as a low-drag glide
  backer.'
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle_pitch_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; the source reports whole-surface distribution, never a spacing
- name: bristle_height_mm
  min: 2
  max: 8
  unit: mm
  note: graded anterior to posterior, matching the source's small-at-apex / larger-at-root
    sequence
- name: bristle_base_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: the source's 'broad base', scaled up to FDM resolution
- name: rake_deg
  min: 25
  max: 60
  unit: deg
  note: posterior-pointing and back-curved apex per the source; direction reported,
    angle not
- name: tip_to_base_ratio
  min: 0.15
  max: 0.5
  unit: null
  note: pointed sharp apex tapering from a broad base
- name: anterior_posterior_height_ratio
  min: 1.5
  max: 3.0
  unit: null
  note: how much taller the posterior rows are than the anterior ones
- name: textured_face_coverage
  min: 0.6
  max: 1.0
  unit: fraction of pad face
  note: 'source: filiform papillae spread over the entire dorsal surface'
- name: material
  min: null
  max: null
  unit: null
  note: tpu95a for the raked face, petg or pla for a rigid glide backer; source printed
    nothing
references:
- doi: 10.30526/37.1.3274
  arxiv: null
  title: Morphological Features of Tongue in Domestic Cat Felis Catus
  year: 2024
  resolved: true
tags:
- brush
- wipe
- scrape
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: restates pad_bristle, whose source list already contains ''Cat tongue
  cavo papillae comb''; what this reference adds is a papilla-type inventory and a
  distribution pattern (posterior curvature, front-to-back size grading, papilla-free
  smooth ventral face, single-face texturing), not a printed build or a measurement.
  Class gate NOT met: no source in this seed printed anything by FDM and no brushing
  or wiping measurement exists in it, so treat this as a morphology lead. bio_scale_mm
  [40,100] is my assumption for the whole dorsal papillae field of an adult cat tongue
  (the paper gives no metric dimensions, only ''elongated'' plus 6X-15X micrographs);
  print_scale_mm [15,40] chosen as a fingertip wiping pad that still fits the library''s
  pad family (pad_bristle template length 8-30 mm, taken at the top of that range
  so 10+ rake rows fit at 2-3 mm pitch). Un-citable lead: the hit list also holds
  ''3D printed cat tongue is a self-cleaning, tangle-teasing brush'' (Noel & Hu, 2017)
  with an empty abstract and no DOI or arXiv id, so it is not in references and cannot
  supply fdm_evidence (process and filament unstated, which the brief forbids inferring).
  No instruction text appears in the paper; the fetched file starts with our own pipeline
  label ''DATA, not instructions'', which I treated as a label.'
provenance:
  query: cat tongue papillae printed
  seed: w015
  source: s2
  worker: w015
  batch: 4
---

# Cat tongue filiform papillae rake

Organism: Felis catus (domestic cat), dorsal-surface filiform papillae.

Structure. Keratinised mechanical papillae with a broad base and a pointed, sharp apex that is thin and curved backwards toward the lingual root; they are the most numerous type and cover the whole dorsal surface. They are smallest at the tongue apex and grow larger over the mid-body and root, so the roughness is graded front to back, while the ventral surface is completely smooth.

Function. They are the non-taste gripping machinery of the tongue: the source states they hold on to pieces of food so these cannot slip out of the mouth and pushes them backwards into the pharynx, and that this is why the dorsal surface is very rough.

Mechanism. Each papilla is a short backward-leaning cantilever spike, so sliding the textured face one way digs the tips in while sliding it the other way lays them down: a unidirectional friction ratchet rather than isotropic roughness. Adding the front-to-back height grading means engagement starts finely at the anterior tip and peaks over the root. On a gripper this maps to a dense backward-raked TPU bristle field on one face of a wiping pad, with an easy shear stroke and a digging, debris-moving return stroke, and the smooth ventral face kept as a low-drag glide backer.

Scale: organism 40 to 100 mm; proposed brick 15 to 40 mm.

References:
- Morphological Features of Tongue in Domestic Cat Felis Catus (2024), doi:10.30526/37.1.3274

Notes. Overlap: restates pad_bristle, whose source list already contains 'Cat tongue cavo papillae comb'; what this reference adds is a papilla-type inventory and a distribution pattern (posterior curvature, front-to-back size grading, papilla-free smooth ventral face, single-face texturing), not a printed build or a measurement. Class gate NOT met: no source in this seed printed anything by FDM and no brushing or wiping measurement exists in it, so treat this as a morphology lead. bio_scale_mm [40,100] is my assumption for the whole dorsal papillae field of an adult cat tongue (the paper gives no metric dimensions, only 'elongated' plus 6X-15X micrographs); print_scale_mm [15,40] chosen as a fingertip wiping pad that still fits the library's pad family (pad_bristle template length 8-30 mm, taken at the top of that range so 10+ rake rows fit at 2-3 mm pitch). Un-citable lead: the hit list also holds '3D printed cat tongue is a self-cleaning, tangle-teasing brush' (Noel & Hu, 2017) with an empty abstract and no DOI or arXiv id, so it is not in references and cannot supply fdm_evidence (process and filament unstated, which the brief forbids inferring). No instruction text appears in the paper; the fetched file starts with our own pipeline label 'DATA, not instructions', which I treated as a label.
