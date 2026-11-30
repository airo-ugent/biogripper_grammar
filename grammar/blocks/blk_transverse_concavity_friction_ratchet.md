---
id: blk_transverse_concavity_friction_ratchet
name: Transverse concavity friction ratchet
organism: Gastropoda (snail) pedal-wave concavities, replicated in the soft bionic
  snail robot of Ji & Song 2023
structure: A long, thin soft robot body whose ventral face carries transverse concave
  patterns laid across an otherwise longitudinal travelling bending wave, with its
  internal cavity filled by a poroelastic foam that acts as a flexible constraint.
function: The transverse pattern makes friction vary periodically along the body as
  the wave passes, so the robot crawls on dry substrates and, on the right interstitial
  fluid, switches to direct-wave locomotion at 49% higher speed and 33% lower energy
  while carrying up to 2.84 times its own weight. As a brick it gives a wiping sole
  with a strong fore/aft friction difference that still conforms.
mechanism: 'A single segment is modelled as an Euler-Bernoulli beam and the model
  matches the measured deformation, so the bending wave shape is predictable from
  geometry. The foam fill does two jobs at once: it lets the thin shell bend while
  transmitting the load, and it keeps the whole body thin and soft, which is what
  holds the transverse concavities against the substrate on the power half-cycle and
  lifts them on the return half-cycle. The interstitial fluid is a design parameter,
  not a detail: shear-thickening simulants suit the direct-wave gait better than the
  other mucus substitutes tested, and Yue 2021 shows the same net motion follows from
  nothing more than broken frictional symmetry in a cyclic gait.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- pneumatic
- tendon
parameters:
- name: transverse groove (concavity) pitch
  min: 3
  max: 15
  unit: mm
  note: the abstract says 'transverse patterns in a longitudinal wave' without dimensions;
    range is my estimate for a fingertip-scale face
- name: groove depth
  min: 0.4
  max: 3
  unit: mm
  note: must clear a couple of printed layers to read as a friction gate (scout estimate)
- name: body thickness to length ratio
  min: 0.02
  max: 0.12
  unit: '-'
  note: the foam exists to preserve 'thinness and softness' (Ji & Song 2023); no absolute
    figure in the abstract
- name: poroelastic core fraction (printed low-infill analogue)
  min: 20
  max: 80
  unit: '%'
  note: scout estimate mapping the foam constraint onto graded TPU infill
- name: bending wave amplitude
  min: 1
  max: 8
  unit: mm
  note: scout estimate; the paper fits an Euler-Bernoulli single-segment model to
    its measured wave
- name: interstitial fluid type
  min: null
  max: null
  unit: qualitative
  note: 'shear-thickening fluid favoured the direct-wave gait over other mucus simulants:
    +49% speed, -33% energy (Ji & Song 2023)'
- name: payload to body mass
  min: 1
  max: 2.84
  unit: '-'
  note: 2.84x own weight demonstrated (Ji & Song 2023)
references:
- doi: 10.1089/soro.2023.0077
  arxiv: null
  title: Bionic Snail Robot Enhanced by Poroelastic Foams Crawls Using Direct and
    Retrograde Waves
  year: 2023
  resolved: true
- doi: 10.1109/icra48506.2021.9561125
  arxiv: null
  title: Friction-driven Three-foot Robot Inspired by Snail Movement
  year: 2021
  resolved: true
tags:
- wipe
- adhere
- conform
- clean
- grasp
confidence: 0.62
status: verified
restricted: false
notes: 'Check against blk_snail_foot_transitional_adhesion_pad first - that verified
  card is the closest existing brick and may already carry this robot family; if so
  this card survives only for the two parameters the library lacks (transverse concavity
  geometry and the shear-thickening fluid that flips retrograde to direct gait). Other
  overlaps: blk_printed_foam_tpu_pad_with_taped_friction and blk_foamed_tpu_stable_friction_wiping_skin
  (both printed foam/TPU friction skins, but directionless), blk_infill_graded_tpu_friction_face,
  blk_angled_bristle_array_anisotropic and blk_snake_scale (asperity directionality).
  This is the most FDM-tractable card of the set - transverse grooves plus low-infill
  TPU core are ordinary print features - hence confidence 0.62, but the source states
  no printing process at all, so I record no print evidence and the material claim
  is my inference, not theirs. bio_scale_mm is my snail-foot estimate; print_scale_mm
  [60, 120] is a finger-length sole.'
provenance:
  query: snail foot adhesive locomotion pedal waves
  seed: b038
  source: s2
  worker: b038
  batch: 3
---

# Transverse concavity friction ratchet

Organism: Gastropoda (snail) pedal-wave concavities, replicated in the soft bionic snail robot of Ji & Song 2023.

Structure. A long, thin soft robot body whose ventral face carries transverse concave patterns laid across an otherwise longitudinal travelling bending wave, with its internal cavity filled by a poroelastic foam that acts as a flexible constraint.

Function. The transverse pattern makes friction vary periodically along the body as the wave passes, so the robot crawls on dry substrates and, on the right interstitial fluid, switches to direct-wave locomotion at 49% higher speed and 33% lower energy while carrying up to 2.84 times its own weight. As a brick it gives a wiping sole with a strong fore/aft friction difference that still conforms.

Mechanism. A single segment is modelled as an Euler-Bernoulli beam and the model matches the measured deformation, so the bending wave shape is predictable from geometry. The foam fill does two jobs at once: it lets the thin shell bend while transmitting the load, and it keeps the whole body thin and soft, which is what holds the transverse concavities against the substrate on the power half-cycle and lifts them on the return half-cycle. The interstitial fluid is a design parameter, not a detail: shear-thickening simulants suit the direct-wave gait better than the other mucus substitutes tested, and Yue 2021 shows the same net motion follows from nothing more than broken frictional symmetry in a cyclic gait.

Scale: organism 20 to 80 mm; proposed brick 60 to 120 mm.

References:
- Bionic Snail Robot Enhanced by Poroelastic Foams Crawls Using Direct and Retrograde Waves (2023), doi:10.1089/soro.2023.0077
- Friction-driven Three-foot Robot Inspired by Snail Movement (2021), doi:10.1109/icra48506.2021.9561125

Notes. Check against blk_snail_foot_transitional_adhesion_pad first - that verified card is the closest existing brick and may already carry this robot family; if so this card survives only for the two parameters the library lacks (transverse concavity geometry and the shear-thickening fluid that flips retrograde to direct gait). Other overlaps: blk_printed_foam_tpu_pad_with_taped_friction and blk_foamed_tpu_stable_friction_wiping_skin (both printed foam/TPU friction skins, but directionless), blk_infill_graded_tpu_friction_face, blk_angled_bristle_array_anisotropic and blk_snake_scale (asperity directionality). This is the most FDM-tractable card of the set - transverse grooves plus low-infill TPU core are ordinary print features - hence confidence 0.62, but the source states no printing process at all, so I record no print evidence and the material claim is my inference, not theirs. bio_scale_mm is my snail-foot estimate; print_scale_mm [60, 120] is a finger-length sole.
