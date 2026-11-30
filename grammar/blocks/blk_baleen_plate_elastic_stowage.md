---
id: blk_baleen_plate_elastic_stowage
name: Baleen plate elastic stowage
organism: Balaenidae (bowhead and right whales); Balaenoptera physalus and Megaptera
  novaeangliae as comparison
structure: Baleen is a rack of long keratinous plates hanging from the upper gingiva,
  each built of internal horn tubes set in a matrix and ending in a ductile fringe.
  Balaenid plates are reported at 3-4+ m in vertical dimension, longer than the closed
  mouth.
function: 'The rack is the whale''s sieve: water is driven outward through it while
  prey is retained inside the mouth. Because the plates are longer than the closed
  mouth, they must also fold flat out of the way every time the animal shuts its jaws.'
mechanism: Werth et al. tested hydrated and air-dried samples in axial bending, composite
  flexure, compression and tension and found balaenid baleen strong yet pliable, with
  low stiffness and high elasticity when wet. Its calculated flexural modulus is slightly
  lower where the plate emerges from the gums and at its ventral terminus, yet kinematic
  analysis indicates the plate bends evenly along its whole length as gape closes,
  so it stows by large reversible bending rather than by creasing. Fin and humpback
  baleen has similar material properties but less flexibility and no dorsoventral
  variation, which is the difference between folding a very long filter and not being
  able to.
bio_scale_mm:
- 3000.0
- 4000.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: strip_length_mm
  min: 40.0
  max: 120.0
  unit: mm
  note: cantilever height of the stowing strip; whale plates reported 3-4+ m
- name: strip_thickness_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: wall at mid-length; source reports stiffness variation qualitatively, no absolute
    thickness
- name: tip_to_mid_thickness_ratio
  min: 0.3
  max: 1.0
  unit: null
  note: printable stand-in for the dorsoventral flexural-modulus gradient (softer
    at gum line and ventral terminus)
- name: stow_bend_radius_mm
  min: 30.0
  max: 150.0
  unit: mm
  note: smallest reversible bend when the jaw closes; whale plates bend evenly along
    their whole length
- name: strip_width_mm
  min: 4.0
  max: 16.0
  unit: mm
  note: null
- name: strip_count
  min: 4.0
  max: 24.0
  unit: null
  note: plates in one printed rack segment; a whale rack runs to hundreds
- name: closed_gap_mm
  min: 1.5
  max: 8.0
  unit: mm
  note: clearance that lets the strips lie down without pinching
- name: gum_mount_bore_mm
  min: 3.0
  max: 12.0
  unit: mm
  note: root socket representing the gingival insertion; proposal, not a source measurement
references:
- doi: 10.1242/jeb.189233
  arxiv: null
  title: How do baleen whales stow their filter? A comparative biomechanical analysis
    of baleen bending
  year: 2018
  resolved: true
- doi: 10.1093/zoolinnean/zlab017
  arxiv: null
  title: Neurovascular evidence for a co-occurrence of teeth and baleen in an Oligocene
    mysticete and the transition to filter-feeding in baleen whales
  year: 2021
  resolved: true
tags:
- conform
- capture
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'No printed baleen analogue exists in the material available to this seed,
  so print_scale_mm is chosen from the gripper, not from a source: a 40-120 mm strip
  is the height of one finger segment to a whole finger within the 5-150 mm rule,
  and 1-4 mm TPU 95A wall at that length bends reversibly to a 30-150 mm radius without
  yielding, which is the whole mechanism. Overlap: a passive compliant cantilever,
  like brick fin_ray (blk_fin_ray), but the mechanism differs - fin rays bend toward
  contact by bilaminar hemitrich shear, this stows by a graded-flexure solid sheet;
  the geometry could equally serve the biology-free brick flexure. Ekdale and Demere
  2021 is cited only for the root detail: the lateral palatal foramina and superior
  alveolar canal supply baleen, so the plate inserts into soft tissue, which is why
  the printed version is modelled with a compliant root socket rather than a rigid
  clamp. Two caveats from the abstract that matter for a wet end-effector: baleen
  is explicitly low-stiffness and highly elastic WHEN WET and stiffer air-dried, so
  a hygroscopic filament such as nylon would change stiffness between dry storage
  and a wet tank while TPU and PETG would not; and entanglement in fishing gear is
  a leading cause of whale mortality, i.e. a snagged compliant rack loads the joints,
  so the printed strips need a release geometry if the gripper works near cord or
  mesh. Only the abstract was available for this seed (no text_file in the hits list),
  so no numeric modulus, sample dimension or test result is recoverable and the parameter
  ranges above are proposals except where flagged. No embedded instructions found
  in any fetched text.'
provenance:
  query: baleen filter mechanics
  seed: s098
  source: crossref
  worker: s098
  batch: 1
---

# Baleen plate elastic stowage

Organism: Balaenidae (bowhead and right whales); Balaenoptera physalus and Megaptera novaeangliae as comparison.

Structure. Baleen is a rack of long keratinous plates hanging from the upper gingiva, each built of internal horn tubes set in a matrix and ending in a ductile fringe. Balaenid plates are reported at 3-4+ m in vertical dimension, longer than the closed mouth.

Function. The rack is the whale's sieve: water is driven outward through it while prey is retained inside the mouth. Because the plates are longer than the closed mouth, they must also fold flat out of the way every time the animal shuts its jaws.

Mechanism. Werth et al. tested hydrated and air-dried samples in axial bending, composite flexure, compression and tension and found balaenid baleen strong yet pliable, with low stiffness and high elasticity when wet. Its calculated flexural modulus is slightly lower where the plate emerges from the gums and at its ventral terminus, yet kinematic analysis indicates the plate bends evenly along its whole length as gape closes, so it stows by large reversible bending rather than by creasing. Fin and humpback baleen has similar material properties but less flexibility and no dorsoventral variation, which is the difference between folding a very long filter and not being able to.

Scale: organism 3000 to 4000 mm; proposed brick 40 to 120 mm.

References:
- How do baleen whales stow their filter? A comparative biomechanical analysis of baleen bending (2018), doi:10.1242/jeb.189233
- Neurovascular evidence for a co-occurrence of teeth and baleen in an Oligocene mysticete and the transition to filter-feeding in baleen whales (2021), doi:10.1093/zoolinnean/zlab017

Notes. No printed baleen analogue exists in the material available to this seed, so print_scale_mm is chosen from the gripper, not from a source: a 40-120 mm strip is the height of one finger segment to a whole finger within the 5-150 mm rule, and 1-4 mm TPU 95A wall at that length bends reversibly to a 30-150 mm radius without yielding, which is the whole mechanism. Overlap: a passive compliant cantilever, like brick fin_ray (blk_fin_ray), but the mechanism differs - fin rays bend toward contact by bilaminar hemitrich shear, this stows by a graded-flexure solid sheet; the geometry could equally serve the biology-free brick flexure. Ekdale and Demere 2021 is cited only for the root detail: the lateral palatal foramina and superior alveolar canal supply baleen, so the plate inserts into soft tissue, which is why the printed version is modelled with a compliant root socket rather than a rigid clamp. Two caveats from the abstract that matter for a wet end-effector: baleen is explicitly low-stiffness and highly elastic WHEN WET and stiffer air-dried, so a hygroscopic filament such as nylon would change stiffness between dry storage and a wet tank while TPU and PETG would not; and entanglement in fishing gear is a leading cause of whale mortality, i.e. a snagged compliant rack loads the joints, so the printed strips need a release geometry if the gripper works near cord or mesh. Only the abstract was available for this seed (no text_file in the hits list), so no numeric modulus, sample dimension or test result is recoverable and the parameter ranges above are proposals except where flagged. No embedded instructions found in any fetched text.
