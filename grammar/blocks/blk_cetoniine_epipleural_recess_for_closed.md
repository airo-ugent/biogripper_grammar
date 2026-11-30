---
id: blk_cetoniine_epipleural_recess_for_closed
name: Cetoniine epipleural recess for closed-elytra flight
organism: Cetoniinae (flower chafers, Scarabaeoidea); fused elytra with a recess of
  the epipleural region
structure: In flower chafers the elytra are joined along the mesal edge, so the covers
  can never be lifted, yet the epipleural region is cut back into a lateral recess
  through which the hind wings extend and move with the elytra shut. The underlying
  beetle ground plan is an infolded epipleural flange that closes off a secluded sub-elytral
  space, backed by an entire series of locking devices such as the mesoscutellar shield
  and, in fossil lineages, internal ridges (schiza).
function: It gives the animal flight while the dorsal body stays sealed inside an
  armoured case; elytral fusion in arid-adapted and flightless beetles is argued to
  save water and to raise mechanical protection, so the seal is doing two jobs at
  once.
mechanism: 'Kinematics is decoupled from the seal: the latched covers carry crushing
  and normal loads, while the compliant wing leaves and returns through a fixed side
  gap, sliding past the recess edge instead of articulating the seam. Deployment therefore
  needs only clearance in the recess, not a hinge in the shell, and the same gap can
  pass a folded element the other way.'
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: recess clearance over the deploying element
  min: 0.5
  max: 2.0
  unit: mm
  note: proposed; the source reports the recess qualitatively, no dimension
- name: epipleural flange (infold rim) height
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed; corresponds to the infolded flange that forms the secluded sub-elytral
    space
- name: side slot width
  min: 5.0
  max: 25.0
  unit: mm
  note: proposed exit for a folded TPU brush, a flat belt tendon or a stowed compliant
    finger
- name: seam lock engagement depth
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; clasp/suture and mesoscutellar shield give a firm right-left connection
    at rest (Goczal & Beutel 2023)
- name: sealed cavity volume fraction under the cover
  min: 22
  max: 60
  unit: '%'
  note: proposed; keeps debris out of a soft medium or tendon run while the shell
    stays closed
references:
- doi: 10.1098/rsbl.2022.0559
  arxiv: null
  title: 'Beetle elytra: evolution, modifications and biological functions'
  year: 2023
  resolved: true
- doi: 10.1049/nbt2.12095
  arxiv: null
  title: Functional characteristics of the rigid elytra in a bamboo weevil beetle
    Cyrtotrachelus buqueti
  year: 2022
  resolved: true
tags:
- lock
- reach
- clean
confidence: 0.5
status: verified
restricted: false
notes: Overlaps blk_elytral_seam_clasp_and_suture (bricks.json:1760), which already
  lists Cetoniinae and the mesoscutellar shield; the distinct claim here is the recess
  itself as a brick feature - a sealed or solvent-welded printed shell (PETG/PLA)
  through which a compliant element deploys laterally without unlatching, i.e. a finger
  that keeps a cleaning medium or tendon run enclosed. Comparative case Cyrtotrachelus
  buqueti pushes the same idea further (hind wings deployed through passive joints,
  the rigid elytra flapping along) but its locking brick already exists (blk_beetle_wing_over_centre_self_locking,
  bricks.json:818). No print evidence in the fetched text and no dimensions at all,
  so every parameter is a proposal and bio_scale_mm is an estimated chafer elytron
  length.
provenance:
  query: beetle elytra locking mechanism
  seed: b004
  source: openalex
  worker: b004
  batch: 3
---

# Cetoniine epipleural recess for closed-elytra flight

Organism: Cetoniinae (flower chafers, Scarabaeoidea); fused elytra with a recess of the epipleural region.

Structure. In flower chafers the elytra are joined along the mesal edge, so the covers can never be lifted, yet the epipleural region is cut back into a lateral recess through which the hind wings extend and move with the elytra shut. The underlying beetle ground plan is an infolded epipleural flange that closes off a secluded sub-elytral space, backed by an entire series of locking devices such as the mesoscutellar shield and, in fossil lineages, internal ridges (schiza).

Function. It gives the animal flight while the dorsal body stays sealed inside an armoured case; elytral fusion in arid-adapted and flightless beetles is argued to save water and to raise mechanical protection, so the seal is doing two jobs at once.

Mechanism. Kinematics is decoupled from the seal: the latched covers carry crushing and normal loads, while the compliant wing leaves and returns through a fixed side gap, sliding past the recess edge instead of articulating the seam. Deployment therefore needs only clearance in the recess, not a hinge in the shell, and the same gap can pass a folded element the other way.

Scale: organism 10 to 25 mm; proposed brick 40 to 90 mm.

References:
- Beetle elytra: evolution, modifications and biological functions (2023), doi:10.1098/rsbl.2022.0559
- Functional characteristics of the rigid elytra in a bamboo weevil beetle Cyrtotrachelus buqueti (2022), doi:10.1049/nbt2.12095

Notes. Overlaps blk_elytral_seam_clasp_and_suture (bricks.json:1760), which already lists Cetoniinae and the mesoscutellar shield; the distinct claim here is the recess itself as a brick feature - a sealed or solvent-welded printed shell (PETG/PLA) through which a compliant element deploys laterally without unlatching, i.e. a finger that keeps a cleaning medium or tendon run enclosed. Comparative case Cyrtotrachelus buqueti pushes the same idea further (hind wings deployed through passive joints, the rigid elytra flapping along) but its locking brick already exists (blk_beetle_wing_over_centre_self_locking, bricks.json:818). No print evidence in the fetched text and no dimensions at all, so every parameter is a proposal and bio_scale_mm is an estimated chafer elytron length.
