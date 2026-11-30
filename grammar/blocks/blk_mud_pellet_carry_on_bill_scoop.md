---
id: blk_mud_pellet_carry_on_bill_scoop
name: Mud pellet carry on bill scoop
organism: Hirundo rustica (barn swallow); mud use comparative in Remiz coronatus
structure: A mouthful of wet mud is taken as a pellet and carried in the closed bill,
  which presents a shallow concave scoop and spatula land to the load, then pressed
  against the structure and withdrawn. The pellet stays on the outside of the closed
  faces rather than being pinched between them.
function: It moves a soft, wet, cohesive medium that no pair of rigid faces could
  pinch, from a puddle to a nest cup, and lets the bird place it under control with
  a single appendage while in flight.
mechanism: The load is held by its own cohesion plus wet adhesion to the faces, so
  gripper force is not spent deforming a soft medium. It transfers when adhesion to
  the wall beats both the pellet's cohesion and its adhesion to the bill, and withdrawal
  roughly normal to the wall peels it off. A land that scrapes the faces clean on
  the return stroke stops the bird carrying last load back to the source.
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: scoop cavity width across the faces
  min: 10
  max: 40
  unit: mm
  note: proposed; sized to a wad of cloth or a sponge plug, not to the swallow scale.
- name: scoop depth (dish of the closed faces)
  min: 3
  max: 15
  unit: mm
  note: proposed; deep enough to cage a deformable load, shallow enough to peel clean.
- name: included angle of the closing scoop
  min: 15
  max: 45
  unit: deg
  note: proposed; controls whether the load is trapped or merely supported.
- name: peel-off withdrawal angle to the surface
  min: 30
  max: 90
  unit: deg
  note: proposed; deposit works best normal to the wall, so the wrist must supply
    it.
- name: scrape-lip clearance against the faces
  min: 0
  max: 0.8
  unit: mm
  note: proposed; at or slightly under zero for an interference wipe, printable in
    TPU.
- name: edge land radius on the scoop rim
  min: 0.4
  max: 2
  unit: mm
  note: proposed; a sharp land scrapes clean but cuts the media, so it is a wear compromise.
references:
- doi: 10.1098/rspb.2020.3184
  arxiv: null
  title: Object manipulation without hands
  year: 2021
  resolved: true
- doi: 10.1002/ece3.73935
  arxiv: null
  title: A Comparison of Nest Structure and Materials in Three Species of Penduline
    Tits (Remiz spp.)
  year: 2026
  resolved: true
- doi: 10.1098/rstb.2022.0147
  arxiv: null
  title: Beak shape and nest material use in birds
  year: 2023
  resolved: true
tags:
- capture
- conform
- wipe
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Sugasawa fig. 1c documents a barn swallow carrying mud pellets in the bill;
  the holding mechanism (cohesion and wet adhesion to a closed scoop, not a pinch)
  is my reading of that observation plus the geometry of a bill closed on a deformable
  load, so the sources support the behaviour and not the force balance, hence the
  low confidence. Hao 2026 and Sheard 2023 are cited for mud as a nest material handled
  by bills across species, not for swallow mechanics. Overlap: the hold-by-wet-cohesion
  idea is close to blk_wet_tamped_pollen_load_cohesion and the moulded-pellet idea
  to blk_opposed_corbicula_dishes_as_pellet_mould, but both are bee pollen bricks
  where the pellet is moulded between two opposed dishes; here the distinct content
  is deposit-by-peel plus the self-scraping land, which is what a wiping gripper needs
  for a soaked sponge or cloth wad. Adjacent on the wiping side to blk_gather_lip_and_absorbent_wiper_body
  and blk_sponge_tool_sheath_on_tapered_probe. bio_scale_mm estimated for a swallow
  bill plus carried pellet; no source gives mm.'
provenance:
  query: bird beak manipulation nest material
  seed: m012
  source: s2
  worker: m012
  batch: 3
---

# Mud pellet carry on bill scoop

Organism: Hirundo rustica (barn swallow); mud use comparative in Remiz coronatus.

Structure. A mouthful of wet mud is taken as a pellet and carried in the closed bill, which presents a shallow concave scoop and spatula land to the load, then pressed against the structure and withdrawn. The pellet stays on the outside of the closed faces rather than being pinched between them.

Function. It moves a soft, wet, cohesive medium that no pair of rigid faces could pinch, from a puddle to a nest cup, and lets the bird place it under control with a single appendage while in flight.

Mechanism. The load is held by its own cohesion plus wet adhesion to the faces, so gripper force is not spent deforming a soft medium. It transfers when adhesion to the wall beats both the pellet's cohesion and its adhesion to the bill, and withdrawal roughly normal to the wall peels it off. A land that scrapes the faces clean on the return stroke stops the bird carrying last load back to the source.

Scale: organism 8 to 15 mm; proposed brick 30 to 70 mm.

References:
- Object manipulation without hands (2021), doi:10.1098/rspb.2020.3184
- A Comparison of Nest Structure and Materials in Three Species of Penduline Tits (Remiz spp.) (2026), doi:10.1002/ece3.73935
- Beak shape and nest material use in birds (2023), doi:10.1098/rstb.2022.0147

Notes. Sugasawa fig. 1c documents a barn swallow carrying mud pellets in the bill; the holding mechanism (cohesion and wet adhesion to a closed scoop, not a pinch) is my reading of that observation plus the geometry of a bill closed on a deformable load, so the sources support the behaviour and not the force balance, hence the low confidence. Hao 2026 and Sheard 2023 are cited for mud as a nest material handled by bills across species, not for swallow mechanics. Overlap: the hold-by-wet-cohesion idea is close to blk_wet_tamped_pollen_load_cohesion and the moulded-pellet idea to blk_opposed_corbicula_dishes_as_pellet_mould, but both are bee pollen bricks where the pellet is moulded between two opposed dishes; here the distinct content is deposit-by-peel plus the self-scraping land, which is what a wiping gripper needs for a soaked sponge or cloth wad. Adjacent on the wiping side to blk_gather_lip_and_absorbent_wiper_body and blk_sponge_tool_sheath_on_tapered_probe. bio_scale_mm estimated for a swallow bill plus carried pellet; no source gives mm.
