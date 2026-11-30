---
id: blk_size_selective_hooked_trichome_trap
name: Size-selective hooked trichome trap
organism: Phaseolus vulgaris (common bean) leaf trichomes, trapping Liriomyza and
  Chromatomyia leafminers and Cimex lectularius (bed bug)
structure: Unicellular, non-glandular, J-shaped hook hairs rising from the abaxial
  leaf surface at a range of angles and heights and ending in a sharp recurved tip,
  scattered over the epidermis at variable density. Hooked hairs coexist on the same
  leaf with straight, stellate and glandular types of different height.
function: 'It catches and kills small visitors: 30-40% of adult leafminers became
  entangled and died on the abaxial surface of primary leaves, trapping legs, ovipositors
  and mouthparts regardless of sex or age, while only 1.6-3.3% of much thinner-legged
  parasitoid wasps were caught. Eastern European households used the same property
  by laying bean leaves out to trap bed bugs.'
mechanism: A hook that stands above roughly 30 degrees to the surface presents its
  tip to a limb sweeping across it, so the appendage is impaled or snagged and the
  recurved tip keeps load on the penetration site; prostrate hooks are never contacted
  and catch nothing. Sustained capture needs impaling, not Velcro-like entanglement,
  which only holds momentarily, and the hair's elastic snap-back keeps the trap armed
  after each load. Selectivity is a geometry match between hook height and gape and
  the diameter of the invading appendage, and capture rises with density but levels
  off where hairs are so thick that the body no longer touches the hooks.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Synthetic bean-leaf trichome fields microfabricated from bean leaves used as templates,
  in polymers with properties similar to plant cell wall (process unstated, not filament),
  Szyndler 2013
actuation:
- passive
- host_jaw
parameters:
- name: hook emergence angle from surface
  min: 30
  max: 90
  unit: deg
  note: bean trichomes growing below 30 degrees were ineffective at capture because
    insects never contacted them (Pillemer and Tingey 1976, via Bar and Shtein 2019)
- name: capture fraction, susceptible size class
  min: 30
  max: 40
  unit: '%'
  note: adult leafminers entangled and killed on the abaxial surface of primary leaves
- name: capture fraction, thin-appendage size class
  min: 1.6
  max: 3.3
  unit: '%'
  note: parasitoid wasps, escaped because of markedly thinner legs and smaller body
- name: hook density
  min: null
  max: null
  unit: per mm2
  note: capture increases steeply with density then levels off at high density; no
    numeric density in the readable text
- name: hook height spread across the field
  min: null
  max: null
  unit: mm
  note: varying hair height is read as sorting visitors by appendage diameter; design
    a stepped-height field to set the size threshold
- name: elastic recovery strain of the hair
  min: null
  max: null
  unit: ratio
  note: natural and synthetic trichomes both bent flat and returned upright without
    breaking; the synthetic ones were still less effective than real leaves
references:
- doi: 10.1002/ps.70523
  arxiv: null
  title: 'Selective leaf surface defenses: trichomes trap herbivorous leafminers but
    spare parasitoid wasps'
  year: 2026
  resolved: true
- doi: 10.1098/rsif.2013.0174
  arxiv: null
  title: Entrapment of bed bugs by leaf trichomes inspires microfabrication of biomimetic
    surfaces
  year: 2013
  resolved: true
- doi: 10.1139/cjb-2019-0144
  arxiv: null
  title: Plant trichomes and the biomechanics of defense in various systems, with
    Solanaceae as a model
  year: 2019
  resolved: true
- doi: 10.1038/s41598-018-29175-2
  arxiv: null
  title: 'Attachment ability of the polyphagous bug Nezara viridula (Heteroptera:
    Pentatomidae) to different host plant surfaces'
  year: 2018
  resolved: true
tags:
- capture
- lock
- grasp
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Direct overlap with the existing blk_bean_leaf_hooked_trichome_capture_field
  (same plant, same hook): kept as a card because it adds two parameters that brick
  likely lacks, the 30-degree emergence-angle threshold and the density level-off,
  plus the size-threshold selectivity data (30-40% versus 1.6-3.3%) from Ohata 2026,
  whose full text I did not have - only the abstract. The brick use is a hook fingertip
  skin for looped fabric and open foam whose engagement threshold is set by hook height
  and gape, so it catches a pile loop or a foam ligament and sheds thin wire, thread
  or hair; Salerno 2018 is included because the same bean surface cut a stink bug''s
  adhesion during and after walking and damaged its pads, the counter-case that tells
  you hook geometry must be matched to what you want to grip. bio_scale_mm is the
  capture field, not one hair: the assays use primary-leaf surfaces and no hook length
  is reported numerically in the texts I read, so the hair itself (tenth of a mm)
  is deliberately not the scale here. print_scale_mm is my own choice: a fingertip
  pad 20-60 mm across with individual hooks near the 4 mm vertical / 1.4 mm horizontal
  reach used to engage single hairs, since no source printed a robotic version. No
  FDM print in any source, so fdm_evidence is empty. Warning for the template: Szyndler''s
  geometry-matched synthetic surfaces only snagged temporarily and underperformed
  real leaves, so printing the shape without matching hair stiffness and a piercing
  tip will not reproduce sustained capture.'
provenance:
  query: plant trichome hooks insect attachment
  seed: o012
  source: openalex
  worker: o012
  batch: 2
---

# Size-selective hooked trichome trap

Organism: Phaseolus vulgaris (common bean) leaf trichomes, trapping Liriomyza and Chromatomyia leafminers and Cimex lectularius (bed bug).

Structure. Unicellular, non-glandular, J-shaped hook hairs rising from the abaxial leaf surface at a range of angles and heights and ending in a sharp recurved tip, scattered over the epidermis at variable density. Hooked hairs coexist on the same leaf with straight, stellate and glandular types of different height.

Function. It catches and kills small visitors: 30-40% of adult leafminers became entangled and died on the abaxial surface of primary leaves, trapping legs, ovipositors and mouthparts regardless of sex or age, while only 1.6-3.3% of much thinner-legged parasitoid wasps were caught. Eastern European households used the same property by laying bean leaves out to trap bed bugs.

Mechanism. A hook that stands above roughly 30 degrees to the surface presents its tip to a limb sweeping across it, so the appendage is impaled or snagged and the recurved tip keeps load on the penetration site; prostrate hooks are never contacted and catch nothing. Sustained capture needs impaling, not Velcro-like entanglement, which only holds momentarily, and the hair's elastic snap-back keeps the trap armed after each load. Selectivity is a geometry match between hook height and gape and the diameter of the invading appendage, and capture rises with density but levels off where hairs are so thick that the body no longer touches the hooks.

Scale: organism 10 to 60 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Synthetic bean-leaf trichome fields microfabricated from bean leaves used as templates, in polymers with properties similar to plant cell wall (process unstated, not filament), Szyndler 2013

References:
- Selective leaf surface defenses: trichomes trap herbivorous leafminers but spare parasitoid wasps (2026), doi:10.1002/ps.70523
- Entrapment of bed bugs by leaf trichomes inspires microfabrication of biomimetic surfaces (2013), doi:10.1098/rsif.2013.0174
- Plant trichomes and the biomechanics of defense in various systems, with Solanaceae as a model (2019), doi:10.1139/cjb-2019-0144
- Attachment ability of the polyphagous bug Nezara viridula (Heteroptera: Pentatomidae) to different host plant surfaces (2018), doi:10.1038/s41598-018-29175-2

Notes. Direct overlap with the existing blk_bean_leaf_hooked_trichome_capture_field (same plant, same hook): kept as a card because it adds two parameters that brick likely lacks, the 30-degree emergence-angle threshold and the density level-off, plus the size-threshold selectivity data (30-40% versus 1.6-3.3%) from Ohata 2026, whose full text I did not have - only the abstract. The brick use is a hook fingertip skin for looped fabric and open foam whose engagement threshold is set by hook height and gape, so it catches a pile loop or a foam ligament and sheds thin wire, thread or hair; Salerno 2018 is included because the same bean surface cut a stink bug's adhesion during and after walking and damaged its pads, the counter-case that tells you hook geometry must be matched to what you want to grip. bio_scale_mm is the capture field, not one hair: the assays use primary-leaf surfaces and no hook length is reported numerically in the texts I read, so the hair itself (tenth of a mm) is deliberately not the scale here. print_scale_mm is my own choice: a fingertip pad 20-60 mm across with individual hooks near the 4 mm vertical / 1.4 mm horizontal reach used to engage single hairs, since no source printed a robotic version. No FDM print in any source, so fdm_evidence is empty. Warning for the template: Szyndler's geometry-matched synthetic surfaces only snagged temporarily and underperformed real leaves, so printing the shape without matching hair stiffness and a piercing tip will not reproduce sustained capture.
