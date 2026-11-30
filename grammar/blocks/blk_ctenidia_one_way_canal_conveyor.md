---
id: blk_ctenidia_one_way_canal_conveyor
name: Ctenidia one-way canal conveyor
organism: Venturia canescens and other ichneumonid wasps (Hymenoptera)
structure: 'The egg and venom canal is a tube built up by the sliding valves rather
  than a drilled hole: its inner wall is lined with distally directed scale-like leaflets,
  the ctenidia, that grade into spine-like setae nearer the apex, a transverse flap,
  the valvillus, protrudes into the lumen, and each lateroventral valve carries a
  thickened medial flap that overlaps the crack between the pair.'
function: It moves a deformable egg down a canal only micrometres wide into the host
  and delivers venom without losing pressure on the way, holding and releasing the
  egg on demand. The same lining is also thought to meter a liquid lubricant forward
  onto the sliding valves to cut their friction.
mechanism: Alternate protraction and retraction of the paired valves rocks the distally
  pointing leaflets so they ratchet the egg forward and refuse to let it come back,
  and hydrostatic pressure is proposed to push the egg out past the stop flap. Pressure
  squeezes the two medial flaps together, so the seam of the canal closes harder the
  greater the pressure it has to hold, a self-actuating seal. The distally directed
  scales on the rails do the same job for solids, minimising contact area one way
  and catching when anything slides backwards.
bio_scale_mm:
- 3.38
- 6.3
print_scale_mm:
- 6.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
- tendon
- other
parameters:
- name: canal-bearing shaft length
  min: 3.38
  max: 6.3
  unit: mm
  note: ctenidia line the proximal-to-valvillus region; the morphologically uniform
    middle of the V. canescens terebra is 3380 µm, full shaft 5.7 ± 0.6 mm
- name: bio microsculpture scale
  min: 0.005
  max: 0.02
  unit: mm
  note: SEM scale bars on the internal canal and valve-tip images (5-20 µm); three
    orders below FDM resolution
- name: printed lumen bore
  min: 2
  max: 6
  unit: mm
  note: 'proposal: enough to pass a swab wisp, a seed of media or a modest fluid flow'
- name: printed leaflet height
  min: 0.6
  max: 2
  unit: mm
  note: 'proposal: about 10-30 percent of bore to give a real ratchet ratio without
    blocking the lumen'
- name: printed leaflet pitch
  min: 1
  max: 4
  unit: mm
  note: proposal; pitch over height near 2 reads as a continuous ramp and loses the
    one-way action
- name: stop flaps per canal
  min: 1
  max: 3
  unit: count
  note: wasps show segregated valvilli whose shape and number vary between subfamilies
    (Eggs 2018)
- name: seal closure pressure
  min: null
  max: null
  unit: null
  note: 'qualitative only: venom pressure squeezes the medial flaps shut; no value
    reported'
- name: object conveyed
  min: 1.5
  max: 4
  unit: mm
  note: 'proposal: debris or media slug, scaled from the deformable egg that the leaflets
    are built to push'
references:
- doi: 10.1186/s40850-018-0037-2
  arxiv: null
  title: Structure and function of the musculoskeletal ovipositor system of an ichneumonid
    wasp
  year: 2018
  resolved: true
- doi: 10.1186/s12983-025-00575-1
  arxiv: null
  title: Structure and function of the ovipositor of the encyrtid wasp Microterys
    flavus
  year: 2025
  resolved: true
- doi: 10.18174/462755
  arxiv: null
  title: 'Biomechanics of a parasitic wasp ovipositor : Probing for answers'
  year: 2019
  resolved: true
- doi: 10.31256/hsmr2024.6
  arxiv: null
  title: Wasp-Inspired Steerable Needle for Transperineal Focal Laser Ablation
  year: 2024
  resolved: true
tags:
- capture
- clean
- reach
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: `pad_bristle` is an external grooming bristle array; this is an internal
  leaflet pump, so it belongs to media handling and debris capture rather than to
  a tip pad. The `ratchet` brick locks by a tendon around a joint, this one by asperities
  that only work against relative sliding of a conveyed object. Scale choice: 6 mm
  minimum is a bore section, 80 mm a canal carried the length of a probe; the biological
  canal is far below print resolution, so the print reproduces the ratchet function,
  not the size. Useful reading for the gripper: Bloemberg 2024 shows an optical fibre
  routed through a wasp-inspired submillimetre probe, i.e. the same lumen can carry
  an instrument or cleaning media to the far end. Doubt: internal cantilever leaflets
  cannot be printed inside a closed tube; split the shell into two half-tubes with
  the leaflets standing proud and join them, which leaves a seam the seal flap then
  has to cover. No print evidence in any source, so both evidence lists are empty.'
provenance:
  query: wood wasp ovipositor steering
  seed: s130
  source: openalex
  worker: s130
  batch: 1
---

# Ctenidia one-way canal conveyor

Organism: Venturia canescens and other ichneumonid wasps (Hymenoptera).

Structure. The egg and venom canal is a tube built up by the sliding valves rather than a drilled hole: its inner wall is lined with distally directed scale-like leaflets, the ctenidia, that grade into spine-like setae nearer the apex, a transverse flap, the valvillus, protrudes into the lumen, and each lateroventral valve carries a thickened medial flap that overlaps the crack between the pair.

Function. It moves a deformable egg down a canal only micrometres wide into the host and delivers venom without losing pressure on the way, holding and releasing the egg on demand. The same lining is also thought to meter a liquid lubricant forward onto the sliding valves to cut their friction.

Mechanism. Alternate protraction and retraction of the paired valves rocks the distally pointing leaflets so they ratchet the egg forward and refuse to let it come back, and hydrostatic pressure is proposed to push the egg out past the stop flap. Pressure squeezes the two medial flaps together, so the seam of the canal closes harder the greater the pressure it has to hold, a self-actuating seal. The distally directed scales on the rails do the same job for solids, minimising contact area one way and catching when anything slides backwards.

Scale: organism 3.38 to 6.3 mm; proposed brick 6 to 80 mm.

References:
- Structure and function of the musculoskeletal ovipositor system of an ichneumonid wasp (2018), doi:10.1186/s40850-018-0037-2
- Structure and function of the ovipositor of the encyrtid wasp Microterys flavus (2025), doi:10.1186/s12983-025-00575-1
- Biomechanics of a parasitic wasp ovipositor : Probing for answers (2019), doi:10.18174/462755
- Wasp-Inspired Steerable Needle for Transperineal Focal Laser Ablation (2024), doi:10.31256/hsmr2024.6

Notes. Overlap: `pad_bristle` is an external grooming bristle array; this is an internal leaflet pump, so it belongs to media handling and debris capture rather than to a tip pad. The `ratchet` brick locks by a tendon around a joint, this one by asperities that only work against relative sliding of a conveyed object. Scale choice: 6 mm minimum is a bore section, 80 mm a canal carried the length of a probe; the biological canal is far below print resolution, so the print reproduces the ratchet function, not the size. Useful reading for the gripper: Bloemberg 2024 shows an optical fibre routed through a wasp-inspired submillimetre probe, i.e. the same lumen can carry an instrument or cleaning media to the far end. Doubt: internal cantilever leaflets cannot be printed inside a closed tube; split the shell into two half-tubes with the leaflets standing proud and join them, which leaves a seam the seal flap then has to cover. No print evidence in any source, so both evidence lists are empty.
