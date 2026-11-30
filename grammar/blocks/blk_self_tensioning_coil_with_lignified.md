---
id: blk_self_tensioning_coil_with_lignified
name: Self-tensioning coil with lignified stiffening
organism: Passiflora caerulea (blue passion flower)
structure: A coiled tendril with a fiber ribbon running along it and a softer parenchyma
  layer acting as resistance around that ribbon; in the second phase the whole centre
  of the coil turns into lignified, woody tissue.
function: Coiling both shortens the tendril and forms the helical spring, generating
  6-140 mN of tension, enough to lash the plant tightly onto its support; the later
  stiffening secures that spring function independently of hydration.
mechanism: In the free-coiling phase the fiber ribbon contracts actively while the
  parenchyma resists it, so the tendril bends into a helix, and the force it develops
  tracks the water status of the plant (shown by dehydration-rehydration tests on
  segments and on isolated lignified tissue). In the stabilisation phase lignification
  of the coil centre raises the stiffness of the spring, converting a hydrated, actively
  tensioning coil into a fixed load-bearing spring. One structure therefore passes
  through two stiffness states, set chemically rather than by external loading.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: generated_force_mN
  min: 6
  max: 140
  unit: mN
  note: measured tension generated per coiling tendril of P. caerulea
- name: helix_diameter_mm
  min: 5
  max: 20
  unit: mm
  note: template span; abstract gives no coil diameter
- name: wire_section_mm
  min: 1.5
  max: 4
  unit: mm
  note: tendril cross-section analogue
- name: n_windings
  min: 3
  max: 12
  unit: count
  note: template span for the printed coil
- name: tensioning_stroke_mm
  min: 5
  max: 30
  unit: mm
  note: axial shortening available as the coil sets; my proposal from the contraction
    behaviour
- name: core_infill_pct
  min: 15
  max: 100
  unit: '%'
  note: 'print-time analogue of lignification: infill or a slipped-in PETG/PLA core
    sets the second stiffness state'
- name: core_to_shell_modulus_ratio
  min: 1
  max: 10
  unit: '-'
  note: stiffening span between the turgescent and lignified states; ratio not reported
    numerically
- name: wrap_target_diameter_mm
  min: 10
  max: 60
  unit: mm
  note: rim or tube the lashing coil should close around
references:
- doi: 10.1002/advs.202301496
  arxiv: null
  title: Force Generation in the Coiling Tendrils of Passiflora caerulea
  year: 2023
  resolved: true
- doi: 10.1002/advs.202370189
  arxiv: null
  title: Force Generation in the Coiling Tendrils of Passiflora caerulea (Adv. Sci.
    28/2023)
  year: 2023
  resolved: true
tags:
- stiffen
- wrap
- grasp
- conform
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_passion_flower_tendril_thigmotropic_coil (same species, the coiling
  movement itself) and blk_tendril_apical_touch_sensitivity; what this card adds is
  the measured 6-140 mN force window and, more importantly, the two-phase sequence
  - compliant tensioning coil first, permanently stiffened spring second - as a print-time
  stiffness switch rather than a powered one. Relevant to the stiffness-switching
  class as a zero-power alternative to blk_beaded_string, blk_buckling_honeycomb_bimodal_stiffness
  and the antagonistic co-contraction bricks, and to blk_vine_node_localized_stiffening_collar
  for local stiffening. Honest limits: the biological actuator is hydration and turgor
  in a fiber ribbon, which TPU, PETG and PLA do not reproduce, so a printed brick
  must pre-form the coil and set its tension with a monofilament tendon or a geometry
  lock, then take its second stiffness from infill or an inserted core; that substitution
  is why confidence is only 0.5. A printed coil will also not self-limit at 140 mN
  - the mN range is a target for a compliant finger wrapping a rim, not a claim. The
  Adv. Sci. 2370189 file is only the journal cover synopsis, no parameters of its
  own.'
provenance:
  query: passion flower tendril attachment
  seed: b021
  source: s2
  worker: b021
  batch: 3
---

# Self-tensioning coil with lignified stiffening

Organism: Passiflora caerulea (blue passion flower).

Structure. A coiled tendril with a fiber ribbon running along it and a softer parenchyma layer acting as resistance around that ribbon; in the second phase the whole centre of the coil turns into lignified, woody tissue.

Function. Coiling both shortens the tendril and forms the helical spring, generating 6-140 mN of tension, enough to lash the plant tightly onto its support; the later stiffening secures that spring function independently of hydration.

Mechanism. In the free-coiling phase the fiber ribbon contracts actively while the parenchyma resists it, so the tendril bends into a helix, and the force it develops tracks the water status of the plant (shown by dehydration-rehydration tests on segments and on isolated lignified tissue). In the stabilisation phase lignification of the coil centre raises the stiffness of the spring, converting a hydrated, actively tensioning coil into a fixed load-bearing spring. One structure therefore passes through two stiffness states, set chemically rather than by external loading.

Scale: organism 10 to 100 mm; proposed brick 20 to 90 mm.

References:
- Force Generation in the Coiling Tendrils of Passiflora caerulea (2023), doi:10.1002/advs.202301496
- Force Generation in the Coiling Tendrils of Passiflora caerulea (Adv. Sci. 28/2023) (2023), doi:10.1002/advs.202370189

Notes. Overlaps blk_passion_flower_tendril_thigmotropic_coil (same species, the coiling movement itself) and blk_tendril_apical_touch_sensitivity; what this card adds is the measured 6-140 mN force window and, more importantly, the two-phase sequence - compliant tensioning coil first, permanently stiffened spring second - as a print-time stiffness switch rather than a powered one. Relevant to the stiffness-switching class as a zero-power alternative to blk_beaded_string, blk_buckling_honeycomb_bimodal_stiffness and the antagonistic co-contraction bricks, and to blk_vine_node_localized_stiffening_collar for local stiffening. Honest limits: the biological actuator is hydration and turgor in a fiber ribbon, which TPU, PETG and PLA do not reproduce, so a printed brick must pre-form the coil and set its tension with a monofilament tendon or a geometry lock, then take its second stiffness from infill or an inserted core; that substitution is why confidence is only 0.5. A printed coil will also not self-limit at 140 mN - the mN range is a target for a compliant finger wrapping a rim, not a claim. The Adv. Sci. 2370189 file is only the journal cover synopsis, no parameters of its own.
