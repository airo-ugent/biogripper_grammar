---
id: blk_climbing_plant_microhook_tape_array
name: Climbing-plant microhook tape array
organism: none (directional microhook tape and microhook adhesive wheels), biological
  model Galium aparine leaf hooks
structure: Arrays of curved, undercut artificial hooks whose shape was taken from
  a morphometric analysis of natural Galium hooks, produced as a patterned flexible
  tape and, in the later machine, as microhooks on two millimetre-scale wheels on
  an untethered climbing mini-machine.
function: 'Reversible mechanical interlocking on rough, fibrous and skin-like surfaces:
  high shear holding with modest normal pull-off, a tape that climbs an incline, and
  a small machine that drives over leaf tissue carrying a payload and detaches without
  residue.'
mechanism: Each hook undercuts an asperity or a pile loop; normal pull-off bends single
  hooks, while shear is shared by the array, so shear holding is roughly 30x the normal
  holding for the same contact. Measured array values were pull-off up to 0.4 N/cm2
  and shear up to 13.8 N/cm2 on abrasives, fabrics and artificial skin tissues, with
  individual-hook separation forces up to 0.26 N depending on load orientation, and
  the patterned tape drove a mobile platform up surfaces inclined to 45 deg.
bio_scale_mm:
- 0.4
- 0.9
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Directional microhook arrays and a patterned directional-microhook tape on a flexible
  backing, 3D direct laser lithography (photopolymer, material not named in the abstract),
  Fiorello 2020
- Plant-inspired micropatterned adhesive wheels (two millimetre-scale directional-microhook
  wheels) on an untethered climbing mini-machine, two-photon lithography, Fiorello
  2023
actuation:
- passive
- other
parameters:
- name: pulloff_pressure_N_per_cm2
  min: 0.0
  max: 0.4
  unit: N/cm2
  note: Array pull-off, i.e. approx. 4 kPa normal - the price of reversibility. FDM
    at coarse pitch will be much lower per unit area.
- name: shear_strength_N_per_cm2
  min: 0.0
  max: 13.8
  unit: N/cm2
  note: 'Array shear, approx. 138 kPa: the anisotropy ratio shear/normal is about
    34:1, which is the number a directional wiping pad should be judged on.'
- name: single_hook_force_N
  min: 0.0
  max: 0.26
  unit: N
  note: Contact separation of one hook, load-orientation dependent; per-hook holding
    at 3-5 mm printed pitch should be of this order or above.
- name: climb_incline_deg
  min: 0
  max: 45
  unit: deg
  note: Maximum slope the patterned microhook tape held a mobile platform on.
- name: hook_pitch_mm
  min: null
  max: null
  unit: null
  note: Micro-scale and unstated in the abstract; far below FDM resolution, so a printed
    brick trades areal density for a 2-6 mm pitch and larger per-hook force.
- name: backing_thickness
  min: null
  max: null
  unit: null
  note: A flexible backing is required so hooks share load; in FDM this is a 0.8-2
    mm TPU skin rather than a solid pad.
- name: counterface_class
  min: null
  max: null
  unit: null
  note: Tested on abrasive paper, fabrics and artificial skin tissue, and on natural
    plant leaves in the 2023 wheeled machine.
references:
- doi: 10.1002/adfm.202003380
  arxiv: null
  title: Climbing Plant-Inspired Micropatterned Devices for Reversible Attachment
  year: 2020
  resolved: true
- doi: 10.1109/robosoft55895.2023.10122001
  arxiv: null
  title: Climbing mini-machines using plant-inspired micropatterned adhesive wheels
    fabricated via two-photon lithography
  year: 2023
  resolved: true
tags:
- adhere
- lock
- reach
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'This is the engineered embodiment of card 1 and carries the only measured
  holding values in the whole seed, but both prints are laser-lithography / two-photon
  polymerisation, not fused filament, so fdm_evidence stays empty by the brief''s
  rule. The organism field names the device parts first because the mechanism as characterised
  here is the artificial array, with Galium aparine as its model. SCALING WARNING:
  0.4 N/cm2 normal and 13.8 N/cm2 shear are microhook-array figures from a dense pattern;
  an FDM brick at 2-6 mm hook pitch has an order of magnitude fewer hooks per cm2,
  so expect near-Newton per hook (consistent with the 0.26 N single-hook value) and
  low pressure, not the paper''s 4 kPa - judge a printed prototype on per-hook force
  and the shear/normal ratio, which should hold. Payload carrying and the 45 deg climb
  are the functional targets for a hook pad that drags a cloth over a curved surface.
  OVERLAP: pad_microspine already offers a hinged spine (hinge_mm 0.8-2.5) and pad_bristle
  lists blk_thin_wall_pla_bristle_beats_soft_resin - my card adds the published shear:pull-off
  anisotropy and the reversibility requirement, and does not restate pad_tread or
  the four snap mechanisms. FDM GAP: two companion chapters by the same group (10.1007/978-3-319-95972-6_18,
  3D laser lithography system inspired by Galium, and 10.1007/978-3-030-64313-3_11,
  biomechanical characterisation of hook-climber stems) appeared in the hits with
  empty abstracts and no full text, so they are not cited - one of them may hold FDM
  or larger-format hook prints worth re-scouting. Confidence 0.55 for a 5-150 mm FDM
  reproduction of the interlocking principle, not of the reported stresses. No embedded
  instructions in the fetched material.'
provenance:
  query: Galium aparine hooks climbing
  seed: h010
  source: openalex
  worker: h010
  batch: 4
---

# Climbing-plant microhook tape array

Organism: none (directional microhook tape and microhook adhesive wheels), biological model Galium aparine leaf hooks.

Structure. Arrays of curved, undercut artificial hooks whose shape was taken from a morphometric analysis of natural Galium hooks, produced as a patterned flexible tape and, in the later machine, as microhooks on two millimetre-scale wheels on an untethered climbing mini-machine.

Function. Reversible mechanical interlocking on rough, fibrous and skin-like surfaces: high shear holding with modest normal pull-off, a tape that climbs an incline, and a small machine that drives over leaf tissue carrying a payload and detaches without residue.

Mechanism. Each hook undercuts an asperity or a pile loop; normal pull-off bends single hooks, while shear is shared by the array, so shear holding is roughly 30x the normal holding for the same contact. Measured array values were pull-off up to 0.4 N/cm2 and shear up to 13.8 N/cm2 on abrasives, fabrics and artificial skin tissues, with individual-hook separation forces up to 0.26 N depending on load orientation, and the patterned tape drove a mobile platform up surfaces inclined to 45 deg.

Scale: organism 0.4 to 0.9 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Directional microhook arrays and a patterned directional-microhook tape on a flexible backing, 3D direct laser lithography (photopolymer, material not named in the abstract), Fiorello 2020
- Plant-inspired micropatterned adhesive wheels (two millimetre-scale directional-microhook wheels) on an untethered climbing mini-machine, two-photon lithography, Fiorello 2023

References:
- Climbing Plant-Inspired Micropatterned Devices for Reversible Attachment (2020), doi:10.1002/adfm.202003380
- Climbing mini-machines using plant-inspired micropatterned adhesive wheels fabricated via two-photon lithography (2023), doi:10.1109/robosoft55895.2023.10122001

Notes. This is the engineered embodiment of card 1 and carries the only measured holding values in the whole seed, but both prints are laser-lithography / two-photon polymerisation, not fused filament, so fdm_evidence stays empty by the brief's rule. The organism field names the device parts first because the mechanism as characterised here is the artificial array, with Galium aparine as its model. SCALING WARNING: 0.4 N/cm2 normal and 13.8 N/cm2 shear are microhook-array figures from a dense pattern; an FDM brick at 2-6 mm hook pitch has an order of magnitude fewer hooks per cm2, so expect near-Newton per hook (consistent with the 0.26 N single-hook value) and low pressure, not the paper's 4 kPa - judge a printed prototype on per-hook force and the shear/normal ratio, which should hold. Payload carrying and the 45 deg climb are the functional targets for a hook pad that drags a cloth over a curved surface. OVERLAP: pad_microspine already offers a hinged spine (hinge_mm 0.8-2.5) and pad_bristle lists blk_thin_wall_pla_bristle_beats_soft_resin - my card adds the published shear:pull-off anisotropy and the reversibility requirement, and does not restate pad_tread or the four snap mechanisms. FDM GAP: two companion chapters by the same group (10.1007/978-3-319-95972-6_18, 3D laser lithography system inspired by Galium, and 10.1007/978-3-030-64313-3_11, biomechanical characterisation of hook-climber stems) appeared in the hits with empty abstracts and no full text, so they are not cited - one of them may hold FDM or larger-format hook prints worth re-scouting. Confidence 0.55 for a 5-150 mm FDM reproduction of the interlocking principle, not of the reported stresses. No embedded instructions in the fetched material.
