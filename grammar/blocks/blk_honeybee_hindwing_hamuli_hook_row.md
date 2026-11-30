---
id: blk_honeybee_hindwing_hamuli_hook_row
name: Honeybee hindwing hamuli hook row
organism: Apis mellifera (western honeybee)
structure: The anterior margin of the hind wing carries a single row of stout, forward-pointing,
  recurved hooks (hamuli), each set in a flexible hinge at its base. When the wings
  are paired, the hooks lie over the posterior margin of the fore wing and cradle
  that margin from above.
function: It couples fore and hind wing on each side so the two behave as one continuous
  lifting surface through the stroke. The coupling is reversible, so the wings can
  still slide apart and fold at rest and during slow flight.
mechanism: 'Each hook holds the mating margin in shear, so the load sits on the inner
  face of the hook rather than on friction or an adhesive. The elastic hinge lets
  an overloaded hook rotate aside, so the row peels open one hook at a time instead
  of all at once, then springs back to re-engage. Engagement is directional: motion
  in one sense makes the tips ride up and out over the rim, the opposite sense drives
  them deeper and jams the pair together.'
bio_scale_mm:
- 3.0
- 6.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: row_length_mm
  min: 15.0
  max: 60.0
  unit: mm
  note: length of the hook strip; runs along a finger flank or the rim of a pad carrier
- name: hook_pitch_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: spacing along the row; printed value, deliberately coarser than the insect's
- name: hook_height_mm
  min: 1.0
  max: 3.5
  unit: mm
  note: engagement depth above the backing face
- name: hook_rake_deg
  min: 60
  max: 80
  unit: deg
  note: angle of the hook axis to the backing plane; steeper peels open sooner, shallower
    gives positive lock
- name: hinge_neck_width_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: thin wall at the hook base, the printed analogue of the resilin hinge
- name: tip_curvature_radius_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: radius of the recurved tip that cradles the mating rim
- name: backing_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: TPU 95A webbing the hooks are printed in one piece with
- name: mating_rim_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: wall the tips catch on; keep rigid (PETG or PLA) so the tips do not deform
    it
references:
- doi: 10.1016/j.asd.2020.101008
  arxiv: null
  title: Coupling wings with movable hooks – resilin in the wing-interlocking structures
    of honeybees
  year: 2021
  resolved: true
tags:
- lock
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'New geometry for the library: a distributed, compliant hook row instead of
  a single pawl. OVERLAP: ratchet / blk_bird_tendon_lock is a ridged-tendon pawl lock,
  and this is its multi-tooth, self-splitting version; pad_scales / blk_snake_scale
  is direction-dependent friction from overlapping scales, whereas here direction-dependence
  comes from open hooks that also carry out-of-plane load; intervertebral / blk_brittle_star_lock
  is form closure with no compliance. EVIDENCE LEVEL (read this first): in hits/s022.json
  this entry has an empty abstract field and the seed has no text_file, so the card
  rests on the title of Michels, Appel & Gorb 2021 alone (movable hooks, resilin,
  honeybee wing-interlocking structures) plus general insect morphology. Hook count,
  hook length and row length are NOT source-reported: bio_scale_mm [3,6] is my order-of-magnitude
  estimate for the hamuli row of a worker honeybee. Fetch the full text before ranking
  this. PRINT EVIDENCE: none in this seed, so both evidence lists are empty. MECHANICAL
  PRINT ARGUMENT: a 15-60 mm strip of 1.0-3.5 mm hooks printed in one piece with a
  0.8-2.5 mm backing works in TPU 95A if the hooks stand in the build plane and the
  rake stays between 60 and 80 deg (overhangs under about 45 deg), with PETG or PLA
  on the mating rim so the tips do not round it off; a 0.4 mm nozzle resolves 1 mm
  hooks cleanly. print_scale_mm chosen so one strip mounts along an existing finger
  segment or pad-carrier rim (15-60 mm); printed hooks are 5-20x the biological ones
  because a 0.2 mm FDM hook would shear. MAIN DOUBT: the insect''s advantage is that
  it lets go under overload, which is exactly what a holding brick must not do - the
  strip needs a rigid backing or a peel tab, otherwise the host jaw opening unzips
  it. SEED NOISE (no cards written from these): the two ''Os hamuli proprium'' Radiopaedia
  hits are a homonym (human nasal hamulus), and ''Force and torque measurements on
  an insect-sized flapping-wing robot...'' (10.2139/ssrn.5947415), ''Wing in the Loop''
  (10.18130/v3w00c) and the ''Wing Coupling'' SpringerReference stub are about aerodynamic
  or kinematic coupling, not interlocking structure. No embedded instructions: nothing
  was fetched for this seed, so the only text I read was the hit list itself.'
provenance:
  query: insect wing coupling hooks hamuli
  seed: s022
  source: crossref
  worker: s022
  batch: 1
---

# Honeybee hindwing hamuli hook row

Organism: Apis mellifera (western honeybee).

Structure. The anterior margin of the hind wing carries a single row of stout, forward-pointing, recurved hooks (hamuli), each set in a flexible hinge at its base. When the wings are paired, the hooks lie over the posterior margin of the fore wing and cradle that margin from above.

Function. It couples fore and hind wing on each side so the two behave as one continuous lifting surface through the stroke. The coupling is reversible, so the wings can still slide apart and fold at rest and during slow flight.

Mechanism. Each hook holds the mating margin in shear, so the load sits on the inner face of the hook rather than on friction or an adhesive. The elastic hinge lets an overloaded hook rotate aside, so the row peels open one hook at a time instead of all at once, then springs back to re-engage. Engagement is directional: motion in one sense makes the tips ride up and out over the rim, the opposite sense drives them deeper and jams the pair together.

Scale: organism 3 to 6 mm; proposed brick 15 to 60 mm.

References:
- Coupling wings with movable hooks – resilin in the wing-interlocking structures of honeybees (2021), doi:10.1016/j.asd.2020.101008

Notes. New geometry for the library: a distributed, compliant hook row instead of a single pawl. OVERLAP: ratchet / blk_bird_tendon_lock is a ridged-tendon pawl lock, and this is its multi-tooth, self-splitting version; pad_scales / blk_snake_scale is direction-dependent friction from overlapping scales, whereas here direction-dependence comes from open hooks that also carry out-of-plane load; intervertebral / blk_brittle_star_lock is form closure with no compliance. EVIDENCE LEVEL (read this first): in hits/s022.json this entry has an empty abstract field and the seed has no text_file, so the card rests on the title of Michels, Appel & Gorb 2021 alone (movable hooks, resilin, honeybee wing-interlocking structures) plus general insect morphology. Hook count, hook length and row length are NOT source-reported: bio_scale_mm [3,6] is my order-of-magnitude estimate for the hamuli row of a worker honeybee. Fetch the full text before ranking this. PRINT EVIDENCE: none in this seed, so both evidence lists are empty. MECHANICAL PRINT ARGUMENT: a 15-60 mm strip of 1.0-3.5 mm hooks printed in one piece with a 0.8-2.5 mm backing works in TPU 95A if the hooks stand in the build plane and the rake stays between 60 and 80 deg (overhangs under about 45 deg), with PETG or PLA on the mating rim so the tips do not round it off; a 0.4 mm nozzle resolves 1 mm hooks cleanly. print_scale_mm chosen so one strip mounts along an existing finger segment or pad-carrier rim (15-60 mm); printed hooks are 5-20x the biological ones because a 0.2 mm FDM hook would shear. MAIN DOUBT: the insect's advantage is that it lets go under overload, which is exactly what a holding brick must not do - the strip needs a rigid backing or a peel tab, otherwise the host jaw opening unzips it. SEED NOISE (no cards written from these): the two 'Os hamuli proprium' Radiopaedia hits are a homonym (human nasal hamulus), and 'Force and torque measurements on an insect-sized flapping-wing robot...' (10.2139/ssrn.5947415), 'Wing in the Loop' (10.18130/v3w00c) and the 'Wing Coupling' SpringerReference stub are about aerodynamic or kinematic coupling, not interlocking structure. No embedded instructions: nothing was fetched for this seed, so the only text I read was the hit list itself.
