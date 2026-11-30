---
id: blk_everted_cuvierian_tubule_fresh_face
name: Everted Cuvierian tubule fresh face
organism: Dendrochirotida sea cucumbers (Holothuria nobilis, Thelenota ananas, Bohadschia
  spp.)
structure: A pair of hollow, repeatedly branched tubule trees is stored coiled inside
  the coelom and opens to the outside through the anus; the tubule walls are connective
  tissue carrying an aqueous protein cement and rows of adherent cells.
function: On attack the animal turns the whole organ inside out through one opening,
  deploying a large fresh sticky mass from a compact internal store, which wraps and
  holds the attacker and is then abandoned entirely; a replacement organ regenerates
  within days to weeks.
mechanism: 'Constrictive body-wall muscles drive an eversion front along the tubules,
  so unused material always arrives at the working tip from the inside rather than
  being pulled through a bore: no drag along a stored length, no jamming, and the
  deployed face never touched the storage wall, so it stays clean and tacky. Eversion
  is unstable once past its threshold, which makes release complete and one-way. For
  a brick: a cloth or foam sleeve stored inside a printed pocket, pulled inside-out
  by a tendon so a fresh wiping face emerges at the tip, and shed wholly when loaded.'
bio_scale_mm:
- 50.0
- 250.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- pneumatic
parameters:
- name: Sleeve wall thickness
  min: 0.4
  max: 1.5
  unit: mm
  note: cloth or thin TPU skin that can evert; my choice, no source
- name: Pocket bore
  min: 25
  max: 70
  unit: mm
  note: finger-sized pocket holding the folded medium
- name: Eversion bend radius
  min: 8
  max: 25
  unit: mm
  note: minimum turn the sleeve can invert through without creasing permanently; the
    key printability limit
- name: Fresh faces per load
  min: 5
  max: 20
  unit: count
  note: analogous to the regenerable tubule mass; chosen
- name: Tendon pull ratio
  min: 1.2
  max: 2.0
  unit: '-'
  note: pull stroke to deployed length once the eversion front is started
- name: In-service wipe force
  min: 5
  max: 45
  unit: N
  note: Tsuji et al. 2025 measured range; an everted sleeve carries it in membrane
    tension only
- name: Reuse cycles between changes
  min: 1
  max: 10
  unit: count
  note: Lu et al. 2026 supports repeated sponge use via scraping, rinsing and squeezing;
    no cycle count given
references:
- doi: null
  arxiv: '2608.00730'
  title: 'Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains
    and Surfaces with Segmented Pushing Trajectories'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.03137'
  title: RL-Based Coverage Path Planning for Deformable Objects on 3D Surfaces
  year: 2026
  resolved: true
- doi: 10.1109/lra.2024.3497713
  arxiv: '2505.06451'
  title: 'Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation
    learning with Force-Torque feedback and pre-trained object representations'
  year: 2025
  resolved: true
tags:
- wrap
- wipe
- clean
- capture
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'PROVENANCE: the sea-cucumber defence organ is my own zoological knowledge,
  entirely absent from this seed corpus; the papers justify only the need it answers
  - Lu et al. 2026 spends a whole post-processing phase on scraping, rinsing and squeezing
  to self-clean the sponge and reuse it, and Zhang et al. 2026 notes that a deformable
  wiping medium occludes the wrist camera, which is an argument for presenting a fresh
  face rather than re-using a fouled one. Lowest confidence of the set: eversion of
  a soft sleeve inside a printed pocket is the mechanism that most likely fails in
  FDM (creasing, and the eversion front seizing on the pocket lip), so this card is
  a design prompt, not a near-term brick. Overlaps: blk_inverting_everting_hydrostat_enclosing
  (octopus everting hand, fluid-filled toroidal membrane) is the same kinematics used
  to enclose an object, not to deploy a consumable; blk_sponge_contractile_wringing_collar
  and blk_sponge_tool_sheath_on_tapered_probe handle the sponge but never renew its
  face; blk_subradular_membrane_peel_off_of_the_used_band is peel-off of a used band
  from the underside, the complementary idea. New content: clean-face-by-eversion
  plus total abandonment and reload.'
provenance:
  query: sponge wiping robot
  seed: m005
  source: arxiv
  worker: m005
  batch: 3
---

# Everted Cuvierian tubule fresh face

Organism: Dendrochirotida sea cucumbers (Holothuria nobilis, Thelenota ananas, Bohadschia spp.).

Structure. A pair of hollow, repeatedly branched tubule trees is stored coiled inside the coelom and opens to the outside through the anus; the tubule walls are connective tissue carrying an aqueous protein cement and rows of adherent cells.

Function. On attack the animal turns the whole organ inside out through one opening, deploying a large fresh sticky mass from a compact internal store, which wraps and holds the attacker and is then abandoned entirely; a replacement organ regenerates within days to weeks.

Mechanism. Constrictive body-wall muscles drive an eversion front along the tubules, so unused material always arrives at the working tip from the inside rather than being pulled through a bore: no drag along a stored length, no jamming, and the deployed face never touched the storage wall, so it stays clean and tacky. Eversion is unstable once past its threshold, which makes release complete and one-way. For a brick: a cloth or foam sleeve stored inside a printed pocket, pulled inside-out by a tendon so a fresh wiping face emerges at the tip, and shed wholly when loaded.

Scale: organism 50 to 250 mm; proposed brick 40 to 90 mm.

References:
- Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains and Surfaces with Segmented Pushing Trajectories (2026), arXiv:2608.00730
- RL-Based Coverage Path Planning for Deformable Objects on 3D Surfaces (2026), arXiv:2603.03137
- Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation learning with Force-Torque feedback and pre-trained object representations (2025), doi:10.1109/lra.2024.3497713

Notes. PROVENANCE: the sea-cucumber defence organ is my own zoological knowledge, entirely absent from this seed corpus; the papers justify only the need it answers - Lu et al. 2026 spends a whole post-processing phase on scraping, rinsing and squeezing to self-clean the sponge and reuse it, and Zhang et al. 2026 notes that a deformable wiping medium occludes the wrist camera, which is an argument for presenting a fresh face rather than re-using a fouled one. Lowest confidence of the set: eversion of a soft sleeve inside a printed pocket is the mechanism that most likely fails in FDM (creasing, and the eversion front seizing on the pocket lip), so this card is a design prompt, not a near-term brick. Overlaps: blk_inverting_everting_hydrostat_enclosing (octopus everting hand, fluid-filled toroidal membrane) is the same kinematics used to enclose an object, not to deploy a consumable; blk_sponge_contractile_wringing_collar and blk_sponge_tool_sheath_on_tapered_probe handle the sponge but never renew its face; blk_subradular_membrane_peel_off_of_the_used_band is peel-off of a used band from the underside, the complementary idea. New content: clean-face-by-eversion plus total abandonment and reload.
