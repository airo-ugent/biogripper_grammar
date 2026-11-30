---
id: blk_caddisfly_granular_case_armour
name: Caddisfly granular case armour
organism: Limnephilus and other Integripalpia (case-building caddisfly larvae)
structure: A tube the larva carries, open at both ends and built around its abdomen
  out of loose grains and fragments picked up from the stream bed and cemented together
  with silk. The wall is a particle-filled matrix rather than a solid shell, so the
  material it captures becomes the structure.
function: A protective house the animal drags with it, which it must extend to cover
  the abdomen to work. As a debris-capture mechanism it takes whatever particulate
  material is at hand and locks it into a body-shaped wall.
mechanism: 'Particles are held by a silk mortar that sets by absorbing divalent cations
  from the water after extrusion, so strength comes from bonded contacts between interlocking
  grain faces, not from the binder filling the volume. When larvae were offered PET
  micro-fragments they took them up readily - even with natural material available
  - but could not build properly with them: only 5 percent made a case that fully
  covered the abdomen and plastic-containing cases came out lighter than all-natural
  ones, the signature of smooth low-energy grains giving fewer and weaker bonded contacts.
  Case diameter and wall thickness follow the body cross-section the case has to cover.'
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 35.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: sleeve_inner_diameter_mm
  min: 20
  max: 60
  unit: mm
  note: set by the cross-section the sleeve must cover; no dimensions reported by
    the sources
- name: wall_thickness_mm
  min: 1.5
  max: 6
  unit: mm
  note: particle-filled wall; unsourced, printed two to three grains thick
- name: pocket_cell_size_mm
  min: 4
  max: 12
  unit: mm
  note: FDM-printable open cells; smaller cells cannot hold a particle that spans
    the wall
- name: fill_particle_mm
  min: 2
  max: 8
  unit: mm
  note: angular media snapped into the pockets, about 0.1-0.3 of wall thickness; larval
    grain sizes not reported
- name: particle_angularity
  min: 0
  max: 1
  unit: '-'
  note: smooth (0) to angular (1) filler; smooth PET fragments lowered case mass and
    coverage (Pfister 2025)
- name: binder_strand_fraction
  min: 0.05
  max: 0.3
  unit: vol fraction
  note: printed stand-in for the silk mortar; unsourced, kept low so the pockets stay
    open
- name: axial_length_mm
  min: 30
  max: 60
  unit: mm
  note: sleeve length over a fingertip; open ends as in the biological case
references:
- doi: 10.1016/j.envpol.2025.127133
  arxiv: null
  title: 'Caddisfly larvae (Trichoptera: Limnephilidae) facilitate the uptake of microplastics
    by a freshwater fish (Ameiurus nebulosus).'
  year: 2025
  resolved: true
- doi: 10.1098/rstb.2019.0206
  arxiv: null
  title: 'Exploring the underwater silken architectures of caddisworms: comparative
    silkomics across two caddisfly suborders'
  year: 2019
  resolved: true
- doi: 10.1093/molbev/msag132
  arxiv: null
  title: 'On the dynamic caddisfly silk H-fibroin gene: a population study in a net-spinning
    species'
  year: 2026
  resolved: true
tags:
- capture
- conform
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: closest existing brick is jamming_string (beaded-string jamming)
  - this is the same trick in reverse, the brick takes its stiffness from debris captured
  into its pockets rather than from beads tensioned on a cord; also a candidate tip
  sleeve over pad_plain. Merge candidate for the curator. The in-place-setting silk
  binder is chemical and has no FDM route, so the print reproduces only the composite
  geometry (pocketed sleeve plus inserted filler). bio_scale_mm and all parameters
  are template guesses: the environmental paper reports only qualitative outcomes
  (percentage of larvae achieving full abdominal cover, relative case mass) and no
  millimetre dimensions, which is why the parameter list carries angularity and coverage
  as proxies for those two measurements. Confidence 0.6 because the print itself is
  easy (open cells with through-gaps at or above 1 mm on a 0.4 mm nozzle) while the
  capture-and-bind step is not reproducible.'
provenance:
  query: caddisfly larva net capture
  seed: s107
  source: s2
  worker: s107
  batch: 1
---

# Caddisfly granular case armour

Organism: Limnephilus and other Integripalpia (case-building caddisfly larvae).

Structure. A tube the larva carries, open at both ends and built around its abdomen out of loose grains and fragments picked up from the stream bed and cemented together with silk. The wall is a particle-filled matrix rather than a solid shell, so the material it captures becomes the structure.

Function. A protective house the animal drags with it, which it must extend to cover the abdomen to work. As a debris-capture mechanism it takes whatever particulate material is at hand and locks it into a body-shaped wall.

Mechanism. Particles are held by a silk mortar that sets by absorbing divalent cations from the water after extrusion, so strength comes from bonded contacts between interlocking grain faces, not from the binder filling the volume. When larvae were offered PET micro-fragments they took them up readily - even with natural material available - but could not build properly with them: only 5 percent made a case that fully covered the abdomen and plastic-containing cases came out lighter than all-natural ones, the signature of smooth low-energy grains giving fewer and weaker bonded contacts. Case diameter and wall thickness follow the body cross-section the case has to cover.

Scale: organism 8 to 25 mm; proposed brick 35 to 70 mm.

References:
- Caddisfly larvae (Trichoptera: Limnephilidae) facilitate the uptake of microplastics by a freshwater fish (Ameiurus nebulosus). (2025), doi:10.1016/j.envpol.2025.127133
- Exploring the underwater silken architectures of caddisworms: comparative silkomics across two caddisfly suborders (2019), doi:10.1098/rstb.2019.0206
- On the dynamic caddisfly silk H-fibroin gene: a population study in a net-spinning species (2026), doi:10.1093/molbev/msag132

Notes. Overlap: closest existing brick is jamming_string (beaded-string jamming) - this is the same trick in reverse, the brick takes its stiffness from debris captured into its pockets rather than from beads tensioned on a cord; also a candidate tip sleeve over pad_plain. Merge candidate for the curator. The in-place-setting silk binder is chemical and has no FDM route, so the print reproduces only the composite geometry (pocketed sleeve plus inserted filler). bio_scale_mm and all parameters are template guesses: the environmental paper reports only qualitative outcomes (percentage of larvae achieving full abdominal cover, relative case mass) and no millimetre dimensions, which is why the parameter list carries angularity and coverage as proxies for those two measurements. Confidence 0.6 because the print itself is easy (open cells with through-gaps at or above 1 mm on a 0.4 mm nozzle) while the capture-and-bind step is not reproducible.
