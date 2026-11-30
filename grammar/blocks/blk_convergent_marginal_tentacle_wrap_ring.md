---
id: blk_convergent_marginal_tentacle_wrap_ring
name: Convergent marginal-tentacle wrap ring
organism: Drosera capensis and D. rotundifolia (Droseraceae) — marginal tentacles
  acting as a ring over the lamina
structure: The longer tentacles at the leaf margin are hinged near the base and lean
  inward over the short inner tentacles of the blade centre, so the margin forms a
  ring of convergent posts around a concave middle.
function: Bending of this ring moves the captured insect to the leaf centre and into
  contact with the inner glands, and pulls untouched neighbouring tentacles in around
  it, caging the prey and pressing the trap down onto it; repeated wounding produces
  a whole-leaf convulsive response.
mechanism: A receptor potential triggers a short train of action potentials that start
  just below the swollen head and travel to the base, and Ca2+ waves spread from the
  stimulated tentacle into the blade and into neighbours that were never touched,
  so one input amplifies into a convergent multi-post closing. The bend is a differential
  volume change across the stalk axis — hydraulic pressure on one side against the
  elasticity of the other — with no antagonist pulling it back, which is why the closing
  is slow and self-holding.
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- tendon
- passive
parameters:
- name: post_height_mm
  min: 10
  max: 30
  unit: mm
  note: printed rim post; biological marginal tentacles are a few mm
- name: post_diameter_mm
  min: 1.5
  max: 4
  unit: mm
  note: slender enough to bend, thick enough to print
- name: base_ring_radius_mm
  min: 12
  max: 30
  unit: mm
  note: ring the posts stand on, set by the fingertip pad diameter
- name: bend_angle_deg
  min: 30
  max: 150
  unit: deg
  note: inward travel from erect to over the centre
- name: post_count
  min: 6
  max: 20
  unit: count
  note: printed value; a sundew leaf carries scores of tentacles
- name: channel_diameter_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: printed lumen standing in for the stalk's water volume, if fluidically actuated
- name: closing_time_s
  min: 20
  max: 62
  unit: s
  note: measured start-to-end movement times in the two species
references:
- doi: 10.3390/plants12091820
  arxiv: null
  title: 'Water Cannot Activate Traps of the Carnivorous Sundew Plant Drosera capensis:
    On the Trail of Darwin’s 150-Years-Old Mystery'
  year: 2023
  resolved: true
- doi: 10.1111/nph.14352
  arxiv: null
  title: The role of electrical and jasmonate signalling in the recognition of captured
    prey in the carnivorous sundew plant Drosera capensis.
  year: 2017
  resolved: true
- doi: 10.1016/j.jplph.2026.154832
  arxiv: null
  title: Different types of electrical and calcium signals have different susceptibility
    to diethyl ether anaesthesia in carnivorous sundew plants.
  year: 2026
  resolved: true
- doi: 10.3390/plants11233212
  arxiv: null
  title: Snatching Sundews—Analysis of Tentacle Movement in Two Species of Drosera
    in Terms of Response Rate, Response Time, and Speed of Movement
  year: 2022
  resolved: true
tags:
- wrap
- grasp
- capture
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_actively_entangling_slender_filament_pad (fluidically actuated
  slender elastomeric filaments), blk_pulvinus_differential_thickness_leaf and blk_passion_flower_tendril_thigmotropic_coil,
  plus the wrap brick family. The new idea is the shared broadcast rather than the
  post: pressurising one port closes the whole ring, because in the plant one touched
  tentacle recruits its untouched neighbours through the blade — printed as a purse-string
  of posts on one common manifold. Gripper use: closing a rim of posts over a cloth
  edge or sponge to hold it during a wipe without pinching it. The biology uses no
  antagonist, and the anaesthesia study separates a fast signal from marginal tentacles
  from a slower one from central inner tentacles — that local-to-global gating is
  a control lesson, not a mechanical one; the print is single-acting and needs a passive
  return (see return_strip). Krausko 2017 is abstract-only evidence: its text_file
  slot holds a repository licence page, not the article.'
provenance:
  query: sundew tentacle prey capture bending
  seed: b020
  source: s2
  worker: b020
  batch: 3
---

# Convergent marginal-tentacle wrap ring

Organism: Drosera capensis and D. rotundifolia (Droseraceae) — marginal tentacles acting as a ring over the lamina.

Structure. The longer tentacles at the leaf margin are hinged near the base and lean inward over the short inner tentacles of the blade centre, so the margin forms a ring of convergent posts around a concave middle.

Function. Bending of this ring moves the captured insect to the leaf centre and into contact with the inner glands, and pulls untouched neighbouring tentacles in around it, caging the prey and pressing the trap down onto it; repeated wounding produces a whole-leaf convulsive response.

Mechanism. A receptor potential triggers a short train of action potentials that start just below the swollen head and travel to the base, and Ca2+ waves spread from the stimulated tentacle into the blade and into neighbours that were never touched, so one input amplifies into a convergent multi-post closing. The bend is a differential volume change across the stalk axis — hydraulic pressure on one side against the elasticity of the other — with no antagonist pulling it back, which is why the closing is slow and self-holding.

Scale: organism 2 to 12 mm; proposed brick 30 to 60 mm.

References:
- Water Cannot Activate Traps of the Carnivorous Sundew Plant Drosera capensis: On the Trail of Darwin’s 150-Years-Old Mystery (2023), doi:10.3390/plants12091820
- The role of electrical and jasmonate signalling in the recognition of captured prey in the carnivorous sundew plant Drosera capensis. (2017), doi:10.1111/nph.14352
- Different types of electrical and calcium signals have different susceptibility to diethyl ether anaesthesia in carnivorous sundew plants. (2026), doi:10.1016/j.jplph.2026.154832
- Snatching Sundews—Analysis of Tentacle Movement in Two Species of Drosera in Terms of Response Rate, Response Time, and Speed of Movement (2022), doi:10.3390/plants11233212

Notes. Overlaps blk_actively_entangling_slender_filament_pad (fluidically actuated slender elastomeric filaments), blk_pulvinus_differential_thickness_leaf and blk_passion_flower_tendril_thigmotropic_coil, plus the wrap brick family. The new idea is the shared broadcast rather than the post: pressurising one port closes the whole ring, because in the plant one touched tentacle recruits its untouched neighbours through the blade — printed as a purse-string of posts on one common manifold. Gripper use: closing a rim of posts over a cloth edge or sponge to hold it during a wipe without pinching it. The biology uses no antagonist, and the anaesthesia study separates a fast signal from marginal tentacles from a slower one from central inner tentacles — that local-to-global gating is a control lesson, not a mechanical one; the print is single-acting and needs a passive return (see return_strip). Krausko 2017 is abstract-only evidence: its text_file slot holds a repository licence page, not the article.
