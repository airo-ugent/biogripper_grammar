---
id: blk_wrinkle_fold_field_at_the_tip
name: Wrinkle fold field at the tip
organism: Elephas maximus and Loxodonta africana (trunk skin)
structure: Thousands of circumferential skin folds and wrinkles over the trunk, concentrated
  at the tip in Asian elephants, which carry more wrinkles across the whole trunk
  than African elephants; the vibrissae emerge from these same folds.
function: The fold field allows the extreme bending and wrapping the trunk performs,
  absorbing the outer-surface extension of a tight bend so the thick skin sleeve does
  not have to stretch, and it tracks how each species engages its environment.
mechanism: A wrinkle opens into a groove on the convex side of a bend, so the sleeve's
  effective bending stiffness drops with the number and depth of grooves per unit
  length instead of with wall thickness, letting a thick-walled finger reach a small
  bend radius. Concentrating the fold density distally matches the graded actuation
  there - the tip is where curvature is highest - and the trigeminal myelin stripes
  correspond to the trunk folds, so the fold fields behave as quasi-independent domains.
  The same grooves host the bristle arrays, so folding and feeling share one surface
  pattern.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- tendon
parameters:
- name: wrinkle concentration along the trunk
  min: null
  max: null
  unit: null
  note: 'direction only: Asian elephants show more wrinkles over the whole trunk and
    a larger concentration at the tip (Young 2025 commentary on Schulz et al.); no
    counts reach my excerpt'
- name: groove pitch on a printed sleeve
  min: 1
  max: 6
  unit: mm
  note: my proposal for a 30-80 mm finger; the biological pitch is not reported in
    the text I hold
- name: groove depth as fraction of wall
  min: 0.2
  max: 0.6
  unit: fraction
  note: my proposal; deeper grooves bend easier but cut the wall's hoop strength,
    which is what carries pinch load
- name: fold-domain count
  min: 2
  max: 5
  unit: domains along the tip
  note: analogue of the myelin-stripe-to-fold domains and of the five cross-section
    slices in Eigen 2025; each domain can take its own strand schedule
- name: fold density versus grasp type
  min: null
  max: null
  unit: null
  note: 'hypothesis to test in the template: the wrapping species (E. maximus) carries
    more folds and more longitudinal muscle, the pinching species fewer folds and
    more radial muscle'
references:
- doi: 10.1242/jeb.249751
  arxiv: null
  title: Wrinkles reveal elephant ‘trunkedness’
  year: 2025
  resolved: true
- doi: 10.7554/elife.94142.2
  arxiv: null
  title: A Myelin Map of Trunk Folds in the Elephant Trigeminal Nucleus
  year: 2024
  resolved: true
- doi: 10.1038/s42003-023-04945-5
  arxiv: null
  title: The functional anatomy of elephant trunk whiskers
  year: 2023
  resolved: true
- doi: 10.1038/s42003-025-08998-6
  arxiv: null
  title: Elephant trunk tip musculature reflects species differences in grasping behavior
  year: 2025
  resolved: true
tags:
- conform
- wipe
- reach
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: blk_kirigami_cut_pattern_finger_shell, blk_monolithic_thickness_tiered_origami_fold,
  blk_elephant_trunk_graded_skin_papillae, blk_auxetic_rib_conforming_contact_liner
  and blk_octopus_sucker_soft_wrinkle_wet_pad already cover cut/fold compliance skins;
  the new contribution is a counted biological case (wrinkle density higher overall
  and higher at the tip in the wrapping species) for grading fold density along a
  finger, and the pairing of folds with bristle rows. Use for the class: a grooved
  wiping finger conforms into a concave surface and keeps its cloth bed in the grooves
  while the convex side is compressed, so the pad does not bridge. WEAKER CARD: the
  JEB item is a secondary commentary and the only evidence I hold is its abstract
  - the wrinkle counts themselves live in Schulz et al., which this seed did not return,
  so all three qualitative parameters are null rather than guessed. eLife 10.7554/elife.94142.2
  is the same paper as 10.7554/elife.94142.1 and the bioRxiv preprint; recorded separately
  only because the seed listed them as distinct records. No printed version in any
  source, so fdm_evidence is empty.'
provenance:
  query: elephant trunk tip pinching
  seed: m018
  source: openalex
  worker: m018
  batch: 3
---

# Wrinkle fold field at the tip

Organism: Elephas maximus and Loxodonta africana (trunk skin).

Structure. Thousands of circumferential skin folds and wrinkles over the trunk, concentrated at the tip in Asian elephants, which carry more wrinkles across the whole trunk than African elephants; the vibrissae emerge from these same folds.

Function. The fold field allows the extreme bending and wrapping the trunk performs, absorbing the outer-surface extension of a tight bend so the thick skin sleeve does not have to stretch, and it tracks how each species engages its environment.

Mechanism. A wrinkle opens into a groove on the convex side of a bend, so the sleeve's effective bending stiffness drops with the number and depth of grooves per unit length instead of with wall thickness, letting a thick-walled finger reach a small bend radius. Concentrating the fold density distally matches the graded actuation there - the tip is where curvature is highest - and the trigeminal myelin stripes correspond to the trunk folds, so the fold fields behave as quasi-independent domains. The same grooves host the bristle arrays, so folding and feeling share one surface pattern.

Scale: organism 10 to 60 mm; proposed brick 30 to 80 mm.

References:
- Wrinkles reveal elephant ‘trunkedness’ (2025), doi:10.1242/jeb.249751
- A Myelin Map of Trunk Folds in the Elephant Trigeminal Nucleus (2024), doi:10.7554/elife.94142.2
- The functional anatomy of elephant trunk whiskers (2023), doi:10.1038/s42003-023-04945-5
- Elephant trunk tip musculature reflects species differences in grasping behavior (2025), doi:10.1038/s42003-025-08998-6

Notes. OVERLAP: blk_kirigami_cut_pattern_finger_shell, blk_monolithic_thickness_tiered_origami_fold, blk_elephant_trunk_graded_skin_papillae, blk_auxetic_rib_conforming_contact_liner and blk_octopus_sucker_soft_wrinkle_wet_pad already cover cut/fold compliance skins; the new contribution is a counted biological case (wrinkle density higher overall and higher at the tip in the wrapping species) for grading fold density along a finger, and the pairing of folds with bristle rows. Use for the class: a grooved wiping finger conforms into a concave surface and keeps its cloth bed in the grooves while the convex side is compressed, so the pad does not bridge. WEAKER CARD: the JEB item is a secondary commentary and the only evidence I hold is its abstract - the wrinkle counts themselves live in Schulz et al., which this seed did not return, so all three qualitative parameters are null rather than guessed. eLife 10.7554/elife.94142.2 is the same paper as 10.7554/elife.94142.1 and the bioRxiv preprint; recorded separately only because the seed listed them as distinct records. No printed version in any source, so fdm_evidence is empty.
