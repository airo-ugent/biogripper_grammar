---
id: blk_eurynotoid_multicuspid_marginal_rasp_row
name: Eurynotoid multicuspid marginal rasp row
organism: †Eurynotoidiidae (Permian ray-finned fishes; scraping species named as Isadia
  opokiensis and I. arefievi), marginal jaw tooth row
structure: A single marginal row of wide, low multicuspid crowns set along an elongate
  jaw, the crowns built of dentine with acrodine and a collar of enamel and implanted
  labially pleurodont and ankylosed (fused) in place. Functional teeth are separated
  from one another along the jaw rather than packed into a continuous blade, and replacement
  is largely alternating, with new teeth formed outside the bone.
function: The authors interpret this dentition as harvesting periphyton by scraping
  it off hard substrates, with related species in the same row grazing or cutting
  filamentous algae and biting off macrophyte fragments. It is the oldest actinopterygian
  scraping/herbivorous dentition they identify.
mechanism: Each crown presents several small cusps side by side, so the row is a rasp
  of many contact points instead of one cutting edge, which spreads the load over
  an irregular substrate. Because the teeth are discrete and spaced on an elongate
  jaw, the row can keep contact across a curved or hollow surface that a solid blade
  would bridge. The wear face stays relieved because the hardest tissue (acrodine/enamel
  collar) sits on the working surface over softer dentine, and the labial pleurodont
  plus ankylosed implantation resists the drag load pulling the teeth backward.
bio_scale_mm:
- 3.0
- 12.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cusps_per_crown
  min: 2
  max: 5
  unit: count
  note: proposed; source says multicuspid but gives no cusp number
- name: crown_width_mm
  min: 1.5
  max: 4
  unit: mm
  note: proposed; source gives no crown dimensions
- name: cusp_pitch_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed; near the FDM nozzle floor for a printable cusp
- name: tooth_spacing_mm
  min: 1
  max: 4
  unit: mm
  note: proposed gap between functional teeth; source states they are separated but
    gives no value
- name: implant_angle_deg
  min: 30
  max: 70
  unit: deg
  note: proposed labial rake standing in for labial pleurodont implantation
- name: wear_relief_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed height difference between hard wear tissue and softer body
- name: row_backing_curvature_radius_mm
  min: 20
  max: 80
  unit: mm
  note: proposed curvature of the compliant carrier that lets a spaced row follow
    a groove
references:
- doi: 10.1111/pala.12700
  arxiv: null
  title: 'Early ray-finned herbivores: the dental system of Eurynotoidiidae (Actinopterygii;
    middle-late Permian, European Russia) and implications for palaeobiology and palaeoecology'
  year: 2024
  resolved: true
tags:
- scrape
- brush
- clean
- conform
confidence: 0.45
status: parked
restricted: false
notes: 'Card built from the S2 abstract only; no full text was available for this
  hit. Measured values the source reports: none in length units - the abstract gives
  geological age (middle-late Permian), tooth-tissue composition (dentine, acrodine,
  collar enamel), implantation (labial pleurodont), attachment (ankylosed), replacement
  pattern (alternating, with possible simultaneous unilateral replacement of a whole
  jaw, replacement teeth formed extraosseously), and the ecological assignment of
  species (grazing/cutting by Lapkosubia spp. and Isadia suchonensis, browsing/biting
  by I. aristoviensis, scraping/harvesting periphyton from hard substrates by I. opokiensis
  and I. arefievi). So bio_scale_mm [3, 12] mm for a tooth-row segment and all parameters
  are proposed template ranges, not source values. Mechanically the structure does:
  present a spaced row of multi-cusped rasping crowns on an elongate, load-spreading
  carrier with a self-maintaining hard wear relief; it does not: demonstrate any measured
  force, stiffness or stroke, and the taxon is fossil, so function is inferred from
  wear patterns and from the living families the crowns resemble (Cichlidae, Acanthuridae,
  Siganidae, Serrasalmidae) - reported here as a weak analogy, and the source itself
  warns the Permian arrangement (homodont along the jaw, functional teeth separated)
  followed a different pathway from extant scrapers. Overlap: pad_bristle (an array
  of separate compliant elements doing the cleaning) and tip_corner_scraper (edge
  aimed at grooves); the new content is a fused multi-cusp rasp row plus the graded
  hard-soft wear relief; partial overlap with pad_scales (shingled mineralised units)
  on the geometry only. print_scale_mm [25, 45] mm chosen to sit inside the library
  tip family (tip_corner_scraper 12-30 mm length, pad_bristle 8-30 mm) while leaving
  room for a row of 8-15 printed cusps.'
provenance:
  query: flexible teeth scraping uneven substrate fish
  seed: a03
  source: s2
  worker: a03
  batch: 5
---

# Eurynotoid multicuspid marginal rasp row

Organism: †Eurynotoidiidae (Permian ray-finned fishes; scraping species named as Isadia opokiensis and I. arefievi), marginal jaw tooth row.

Structure. A single marginal row of wide, low multicuspid crowns set along an elongate jaw, the crowns built of dentine with acrodine and a collar of enamel and implanted labially pleurodont and ankylosed (fused) in place. Functional teeth are separated from one another along the jaw rather than packed into a continuous blade, and replacement is largely alternating, with new teeth formed outside the bone.

Function. The authors interpret this dentition as harvesting periphyton by scraping it off hard substrates, with related species in the same row grazing or cutting filamentous algae and biting off macrophyte fragments. It is the oldest actinopterygian scraping/herbivorous dentition they identify.

Mechanism. Each crown presents several small cusps side by side, so the row is a rasp of many contact points instead of one cutting edge, which spreads the load over an irregular substrate. Because the teeth are discrete and spaced on an elongate jaw, the row can keep contact across a curved or hollow surface that a solid blade would bridge. The wear face stays relieved because the hardest tissue (acrodine/enamel collar) sits on the working surface over softer dentine, and the labial pleurodont plus ankylosed implantation resists the drag load pulling the teeth backward.

Scale: organism 3 to 12 mm; proposed brick 25 to 45 mm.

References:
- Early ray-finned herbivores: the dental system of Eurynotoidiidae (Actinopterygii; middle-late Permian, European Russia) and implications for palaeobiology and palaeoecology (2024), doi:10.1111/pala.12700

Notes. Card built from the S2 abstract only; no full text was available for this hit. Measured values the source reports: none in length units - the abstract gives geological age (middle-late Permian), tooth-tissue composition (dentine, acrodine, collar enamel), implantation (labial pleurodont), attachment (ankylosed), replacement pattern (alternating, with possible simultaneous unilateral replacement of a whole jaw, replacement teeth formed extraosseously), and the ecological assignment of species (grazing/cutting by Lapkosubia spp. and Isadia suchonensis, browsing/biting by I. aristoviensis, scraping/harvesting periphyton from hard substrates by I. opokiensis and I. arefievi). So bio_scale_mm [3, 12] mm for a tooth-row segment and all parameters are proposed template ranges, not source values. Mechanically the structure does: present a spaced row of multi-cusped rasping crowns on an elongate, load-spreading carrier with a self-maintaining hard wear relief; it does not: demonstrate any measured force, stiffness or stroke, and the taxon is fossil, so function is inferred from wear patterns and from the living families the crowns resemble (Cichlidae, Acanthuridae, Siganidae, Serrasalmidae) - reported here as a weak analogy, and the source itself warns the Permian arrangement (homodont along the jaw, functional teeth separated) followed a different pathway from extant scrapers. Overlap: pad_bristle (an array of separate compliant elements doing the cleaning) and tip_corner_scraper (edge aimed at grooves); the new content is a fused multi-cusp rasp row plus the graded hard-soft wear relief; partial overlap with pad_scales (shingled mineralised units) on the geometry only. print_scale_mm [25, 45] mm chosen to sit inside the library tip family (tip_corner_scraper 12-30 mm length, pad_bristle 8-30 mm) while leaving room for a row of 8-15 printed cusps.
