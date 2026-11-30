---
id: blk_reciprocal_sliding_ovipositor_valves
name: Reciprocal sliding ovipositor valves
organism: 'Diachasmimorpha longicaudata and other parasitoid wasps (Hymenoptera: Braconidae,
  Ichneumonidae, Chalcidoidea)'
structure: 'A needle-like shaft (terebra) of three cuticular valves that slide along
  each other: one dorsal valve and a paired lateroventral valve, held together along
  their whole length by tongue-and-groove rails (the rhachis riding in the aulax,
  together called the olistheter). The shaft carries no muscle at all; the actuating
  muscles and lever plates (valvifers) sit in the abdomen at its base, and a second
  pair of sheath valves wraps the shaft at rest.'
function: It drills into wood, fruit, pupal cases and host cuticle to reach a hidden
  host for egg laying and venom injection, and can double as a host-feeding tube.
  Reciprocal valve motion lets the animal advance through solid matter without ever
  pushing the whole needle axially.
mechanism: The elements are pulled and pushed in turn, so the valve that is engaged
  holds the substrate by friction and the net axial force on the shaft stays close
  to zero, which is what keeps a 30 µm-diameter needle from buckling. The tongue-and-groove
  rails carry the axial load while making separation impossible, and their distally
  directed micro-scales make the slide anisotropic so a pushed valve cannot slip back
  during piercing. In hard substrate the shaft is anchored at the puncture site and
  only the leading valve strokes, so the tool pulls itself rather than being pushed.
bio_scale_mm:
- 5.1
- 6.3
print_scale_mm:
- 8.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- other
parameters:
- name: terebra length
  min: 5.1
  max: 6.3
  unit: mm
  note: 5.7 ± 0.6 mm, D. longicaudata (Cerkvenik 2019)
- name: terebra outer diameter
  min: 0.03
  max: 0.03
  unit: mm
  note: ~30 µm (Cerkvenik 2019); aspect ratio near 190
- name: sliding valves per shaft
  min: 3
  max: 3
  unit: count
  note: three functional elements interlocked by two olistheter rails; a further pair
    of sheath valves covers the shaft outside the substrate
- name: valve axial force
  min: 0.874
  max: 1.19
  unit: mN
  note: estimated maxima for retraction and protraction of the first valvulae, D.
    longicaudata (van Meer 2020)
- name: printed probe length
  min: 60
  max: 140
  unit: mm
  note: 'proposal: fingertip-to-wrist reach for a concave surface or tube bore'
- name: printed rail cross-section
  min: 6
  max: 12
  unit: mm
  note: 'proposal: needs at least 3 perimeters so the walls survive the stroke, PETG
    rails on a TPU body'
- name: printed stroke per valve
  min: 2
  max: 8
  unit: mm
  note: proposal; reciprocal strokes must stay short so the engaged valve never unseats
    from the rail
- name: wall-to-channel proportion
  min: null
  max: null
  unit: null
  note: 'negative allometry: larger ovipositors have relatively thicker outer walls,
    and species in tougher substrates have more robust olistheters; no absolute values
    in the abstract (Cerkvenik 2026)'
references:
- doi: 10.1186/s40850-018-0037-2
  arxiv: null
  title: Structure and function of the musculoskeletal ovipositor system of an ichneumonid
    wasp
  year: 2018
  resolved: true
- doi: 10.18174/462755
  arxiv: null
  title: 'Biomechanics of a parasitic wasp ovipositor : Probing for answers'
  year: 2019
  resolved: true
- doi: 10.1111/joa.13216
  arxiv: null
  title: The ovipositor actuation mechanism of a parasitic wasp and its functional
    implications
  year: 2020
  resolved: true
- doi: 10.1186/s12983-023-00503-1
  arxiv: null
  title: Terebra steering in chalcidoid wasps
  year: 2023
  resolved: true
- doi: 10.1093/icb/icag129
  arxiv: null
  title: 'Slender but Strong: Substrate-Driven Adaptations in Parasitic Wasp Ovipositors'
  year: 2026
  resolved: true
- doi: 10.1088/1748-3190/aa92b9
  arxiv: null
  title: 'Ovipositor-inspired steerable needle: design and preliminary experimental
    evaluation'
  year: 2017
  resolved: true
- doi: 10.31256/hsmr2024.6
  arxiv: null
  title: Wasp-Inspired Steerable Needle for Transperineal Focal Laser Ablation
  year: 2024
  resolved: true
- doi: 10.5772/8775
  arxiv: null
  title: Wood Wasp Inspired Space and Earth Drill
  year: 2010
  resolved: true
tags:
- reach
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: no existing brick has reciprocal sliding valves; `intervertebral`
  (boss-and-recess) is the nearest printed interlock geometry and `route` only carries
  tendons. `jamming_string` reaches stiffening by a different route. Engineering evidence:
  Scali 2017 built a 1.2 mm needle from seven NiTi wires that advanced in gelatin
  with an insertion lag of 0.21 (one wire) to 0.34 (two wires) without being pushed,
  and Bloemberg 2024 reports zero external push force from reciprocal valve friction;
  neither is a print, so both evidence lists are empty. Scale choice: a 140 mm probe
  with a 10 mm rail section keeps an aspect ratio of about 14, far below the animal''s
  190, because FDM cannot print a 0.03 mm wall; the lost slenderness has to come back
  as a softer material and a shorter unsupported length (see the sheath card). Residual
  risk: the µm-scale anisotropic rail scales are below FDM resolution, so print them
  as 0.4-1.5 mm sawteeth or accept symmetric rails with a tendon return. Wood wasp
  ovipositor steering; no embedded instruction found in the fetched texts.'
provenance:
  query: wood wasp ovipositor steering
  seed: s130
  source: openalex
  worker: s130
  batch: 1
---

# Reciprocal sliding ovipositor valves

Organism: Diachasmimorpha longicaudata and other parasitoid wasps (Hymenoptera: Braconidae, Ichneumonidae, Chalcidoidea).

Structure. A needle-like shaft (terebra) of three cuticular valves that slide along each other: one dorsal valve and a paired lateroventral valve, held together along their whole length by tongue-and-groove rails (the rhachis riding in the aulax, together called the olistheter). The shaft carries no muscle at all; the actuating muscles and lever plates (valvifers) sit in the abdomen at its base, and a second pair of sheath valves wraps the shaft at rest.

Function. It drills into wood, fruit, pupal cases and host cuticle to reach a hidden host for egg laying and venom injection, and can double as a host-feeding tube. Reciprocal valve motion lets the animal advance through solid matter without ever pushing the whole needle axially.

Mechanism. The elements are pulled and pushed in turn, so the valve that is engaged holds the substrate by friction and the net axial force on the shaft stays close to zero, which is what keeps a 30 µm-diameter needle from buckling. The tongue-and-groove rails carry the axial load while making separation impossible, and their distally directed micro-scales make the slide anisotropic so a pushed valve cannot slip back during piercing. In hard substrate the shaft is anchored at the puncture site and only the leading valve strokes, so the tool pulls itself rather than being pushed.

Scale: organism 5.1 to 6.3 mm; proposed brick 8 to 140 mm.

References:
- Structure and function of the musculoskeletal ovipositor system of an ichneumonid wasp (2018), doi:10.1186/s40850-018-0037-2
- Biomechanics of a parasitic wasp ovipositor : Probing for answers (2019), doi:10.18174/462755
- The ovipositor actuation mechanism of a parasitic wasp and its functional implications (2020), doi:10.1111/joa.13216
- Terebra steering in chalcidoid wasps (2023), doi:10.1186/s12983-023-00503-1
- Slender but Strong: Substrate-Driven Adaptations in Parasitic Wasp Ovipositors (2026), doi:10.1093/icb/icag129
- Ovipositor-inspired steerable needle: design and preliminary experimental evaluation (2017), doi:10.1088/1748-3190/aa92b9
- Wasp-Inspired Steerable Needle for Transperineal Focal Laser Ablation (2024), doi:10.31256/hsmr2024.6
- Wood Wasp Inspired Space and Earth Drill (2010), doi:10.5772/8775

Notes. Overlap: no existing brick has reciprocal sliding valves; `intervertebral` (boss-and-recess) is the nearest printed interlock geometry and `route` only carries tendons. `jamming_string` reaches stiffening by a different route. Engineering evidence: Scali 2017 built a 1.2 mm needle from seven NiTi wires that advanced in gelatin with an insertion lag of 0.21 (one wire) to 0.34 (two wires) without being pushed, and Bloemberg 2024 reports zero external push force from reciprocal valve friction; neither is a print, so both evidence lists are empty. Scale choice: a 140 mm probe with a 10 mm rail section keeps an aspect ratio of about 14, far below the animal's 190, because FDM cannot print a 0.03 mm wall; the lost slenderness has to come back as a softer material and a shorter unsupported length (see the sheath card). Residual risk: the µm-scale anisotropic rail scales are below FDM resolution, so print them as 0.4-1.5 mm sawteeth or accept symmetric rails with a tendon return. Wood wasp ovipositor steering; no embedded instruction found in the fetched texts.
