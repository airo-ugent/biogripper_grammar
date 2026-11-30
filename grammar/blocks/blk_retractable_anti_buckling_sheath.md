---
id: blk_retractable_anti_buckling_sheath
name: Retractable anti-buckling sheath
organism: Braconid and ichneumonid parasitoid wasps (Hymenoptera)
structure: A pair of stiff sheath valves, the 3rd valvulae, that embrace the slender
  inner needle along its length at rest and peel away from it at its base as the needle
  enters the substrate, staying behind near the entrance while the probe works ahead
  of them.
function: It carries the needle to and through the entrance and stops a 30 µm instrument
  from buckling under the load needed to puncture, and the animal also uses it to
  anchor and steer while probing. Only the part of the needle inside the substrate
  is left unsupported, which is the part the substrate then holds.
mechanism: Critical buckling load scales with stiffness and cross-sectional area and
  inversely with the square of unsupported length, so the sheath raises the effective
  diameter and second moment of area of the shaft exactly where it is unsupported,
  and clamping the base turns a free-ended strut into a fixed-ended one. Because the
  sheath is withdrawn as the probe advances, the unsupported length never becomes
  large. It needs no actuator of its own beyond the axial slide produced by pulling
  the whole organ back, so the brick is a stiffening spine rather than a joint.
bio_scale_mm:
- 0.9
- 6.3
print_scale_mm:
- 10.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: bio needle diameter
  min: 0.03
  max: 0.03
  unit: mm
  note: ~30 µm terebra of D. longicaudata, the reason a sheath is needed at all
- name: bio sheath embrace length
  min: 0.9
  max: 6.3
  unit: mm
  note: sheath valves run the length of the terebra; distal 900 µm region of V. canescens
    to full shaft
- name: printed inner probe diameter
  min: 4
  max: 8
  unit: mm
  note: 'proposal: TPU core, the flexible part that does the work'
- name: printed sheath bore
  min: 5
  max: 10
  unit: mm
  note: 'proposal: 0.4-0.8 mm radial clearance so a PETG sheath slides on a TPU probe
    without binding'
- name: printed sheath length
  min: 30
  max: 150
  unit: mm
  note: 'proposal: mounts at the wrist or palm and overhangs the fingertip'
- name: printed sheath wall thickness
  min: 1.2
  max: 2.4
  unit: mm
  note: 'proposal: 3-4 perimeters, the thinnest wall that is still a column rather
    than a tube of tears'
- name: unsupported overhang kept outside substrate
  min: 10
  max: 140
  unit: mm
  note: proposal; the biological rule is that this length is sheathed, not that it
    is short
- name: bio axial force to resist
  min: 0.874
  max: 1.19
  unit: mN
  note: valve forces in the wasp (van Meer 2020); a printed version sees the gripper
    push instead, orders of magnitude more
references:
- doi: 10.1111/joa.13216
  arxiv: null
  title: The ovipositor actuation mechanism of a parasitic wasp and its functional
    implications
  year: 2020
  resolved: true
- doi: 10.18174/462755
  arxiv: null
  title: 'Biomechanics of a parasitic wasp ovipositor : Probing for answers'
  year: 2019
  resolved: true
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
tags:
- reach
- stiffen
- lock
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: `jamming_string` also switches stiffness along a compliant body but
  needs a pump and a sealed envelope, while this brick needs neither; `taper` and
  the wrists are geometric, not functional sleeves. This is the highest-confidence
  brick of the seed and a companion part for every other probe card here, since a
  printed sliding-valve probe without a sheath will buckle long before the biology
  does. Scale choice: 10 mm minimum is a short guide bushing, 150 mm a full-length
  spine reaching the bottom of a vessel; both are trivially printable on a small bed.
  Doubt: the animal''s sheath also carries sensilla and is peeled away by its own
  musculature, so printed retraction has to come from the host jaw or a tendon; TPU
  inside a PETG sleeve will need a low-friction fit or it will be a brake rather than
  a sheath.'
provenance:
  query: wood wasp ovipositor steering
  seed: s130
  source: openalex
  worker: s130
  batch: 1
---

# Retractable anti-buckling sheath

Organism: Braconid and ichneumonid parasitoid wasps (Hymenoptera).

Structure. A pair of stiff sheath valves, the 3rd valvulae, that embrace the slender inner needle along its length at rest and peel away from it at its base as the needle enters the substrate, staying behind near the entrance while the probe works ahead of them.

Function. It carries the needle to and through the entrance and stops a 30 µm instrument from buckling under the load needed to puncture, and the animal also uses it to anchor and steer while probing. Only the part of the needle inside the substrate is left unsupported, which is the part the substrate then holds.

Mechanism. Critical buckling load scales with stiffness and cross-sectional area and inversely with the square of unsupported length, so the sheath raises the effective diameter and second moment of area of the shaft exactly where it is unsupported, and clamping the base turns a free-ended strut into a fixed-ended one. Because the sheath is withdrawn as the probe advances, the unsupported length never becomes large. It needs no actuator of its own beyond the axial slide produced by pulling the whole organ back, so the brick is a stiffening spine rather than a joint.

Scale: organism 0.9 to 6.3 mm; proposed brick 10 to 150 mm.

References:
- The ovipositor actuation mechanism of a parasitic wasp and its functional implications (2020), doi:10.1111/joa.13216
- Biomechanics of a parasitic wasp ovipositor : Probing for answers (2019), doi:10.18174/462755
- Structure and function of the musculoskeletal ovipositor system of an ichneumonid wasp (2018), doi:10.1186/s40850-018-0037-2
- Structure and function of the ovipositor of the encyrtid wasp Microterys flavus (2025), doi:10.1186/s12983-025-00575-1

Notes. Overlap: `jamming_string` also switches stiffness along a compliant body but needs a pump and a sealed envelope, while this brick needs neither; `taper` and the wrists are geometric, not functional sleeves. This is the highest-confidence brick of the seed and a companion part for every other probe card here, since a printed sliding-valve probe without a sheath will buckle long before the biology does. Scale choice: 10 mm minimum is a short guide bushing, 150 mm a full-length spine reaching the bottom of a vessel; both are trivially printable on a small bed. Doubt: the animal's sheath also carries sensilla and is peeled away by its own musculature, so printed retraction has to come from the host jaw or a tendon; TPU inside a PETG sleeve will need a low-friction fit or it will be a brake rather than a sheath.
