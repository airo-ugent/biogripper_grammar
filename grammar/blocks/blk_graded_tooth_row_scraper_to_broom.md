---
id: blk_graded_tooth_row_scraper_to_broom
name: Graded tooth row, scraper to broom
organism: Intertidal Gastropoda, 23 species (Cellana, Monodonta, Lunella, Turbo, Astralium,
  Nerita, Cerithium, Murex, Thais, Conus)
structure: 'One transverse row follows the formula M+L+R+L+M: a single central rachidian
  tooth, 1 to 5 lateral teeth per side, then 1 to uncountable marginal teeth per side,
  all mirrored about the midline. Crown form changes along that sequence, from broad
  serrated, flat-ellipsoid, vase, saucer or hood-shaped centrals through falcate and
  rhomboid laterals to tricuspid inner marginals and fine multicuspid feathery outer
  marginals.'
function: 'A single stroke detaches material with the central and lateral teeth and
  gathers the loosened particles with the outward-shrinking marginals, which decrease
  in a descending array toward the ribbon edge. Different diets reuse the same ribbon
  by switching elements on or off: grazers have uncountable marginals, detritivores
  two, shell borers none, and cone snails only a single marginal element.'
mechanism: 'Tooth size and therefore contact load fall outward across the row, so
  one band scrapes in the middle and sweeps at the edges during the same pass. All
  elements ride in one flexible membrane so they tilt and share load, and worn teeth
  are replaced by fresh rows advancing over the odontophore. Krings 2019 report different
  Young''s modulus and hardness at different positions within a taenioglossan row,
  so the gradient is in stiffness as well as size, and the abstract of Vortsepneva
  2022 gives its cause: teeth harden and mineralize on being shifted forward to the
  working zone.'
bio_scale_mm:
- 0.1
- 0.3
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: lateral teeth per side
  min: 1
  max: 5
  unit: count
  note: Gajera 2022 Table 1, half-row counts; Trochidae/Turbinidae 4-5, Neritidae
    1, Conidae 0.
- name: marginal teeth per side
  min: 0
  max: 24
  unit: count
  note: Source writes uncountable (symbol infinity) for grazers and 0 for carnivores;
    24 is the printable ceiling I propose.
- name: cusps per crown
  min: 1
  max: 5
  unit: count
  note: Unicuspid centrals, tricuspid inner marginals, pentafurcated rachidian in
    Clypeomorus, multicuspid feathery outer marginals.
- name: first-lateral dominance ratio
  min: 1.0
  max: 1.6
  unit: ratio
  note: 'Gajera 2022: the first lateral is in most cases dominated/bigger than the
    rest; the number is my printed knob.'
- name: outer to inner tooth height
  min: 0.2
  max: 1.0
  unit: ratio
  note: Descending size array toward the edge; source is qualitative, range is my
    knob.
- name: row pitch
  min: 1.5
  max: 6
  unit: mm
  note: Printed suggestion, scaled up from the 0.1-0.3 mm biological rows.
- name: band width
  min: 25
  max: 70
  unit: mm
  note: Printed suggestion spanning a fingertip to a finger segment.
- name: stiffness grading steps across the row
  min: 2
  max: 4
  unit: count
  note: Number of distinct Shore/infill zones per row; motivated by Krings 2019 position-dependent
    modulus, not printed by any source.
references:
- doi: 10.3389/fmars.2022.657124
  arxiv: null
  title: Radular Morphology and Relationship Between Shell Size and Radula Size of
    Few Dominating Intertidal Gastropod Mollusks of Veraval Coast, Gujarat
  year: 2022
  resolved: true
- doi: 10.1016/j.zool.2019.125713
  arxiv: null
  title: Differences in the Young modulus and hardness reflect different functions
    of teeth within the taenioglossan radula of gastropods
  year: 2019
  resolved: true
- doi: 10.1002/jmor.21538
  arxiv: null
  title: Main patterns of radula formation and ontogeny in Gastropoda
  year: 2022
  resolved: true
- doi: 10.1111/j.1558-5646.1999.tb03780.x
  arxiv: null
  title: 'INTEGRATING DEVELOPMENTAL EVOLUTIONARY PATTERNS AND MECHANISMS: A CASE STUDY
    USING THE GASTROPOD RADULA'
  year: 1999
  resolved: true
tags:
- scrape
- brush
- clean
- capture
- wipe
confidence: 0.75
status: parked
restricted: false
notes: 'Overlap: blk_keyhole_limpet_hooked_tooth_broom and blk_limpet_radular_rasp_band
  already claim the many-marginal broom and the rasp band; blk_collectively_loaded_radular_tooth_rows
  claims load sharing. What this card contributes is the counted row formula M+L+R+L+M
  with the diet-keyed element on/off table from 23 species, which is directly usable
  as a template parameter set rather than as a shape. Caution on the reference list:
  the Krings 2019 hit carried an EMPTY abstract field, so its modulus/hardness claim
  rests on its title alone and should be re-checked before promotion. print_scale_mm
  chosen as a fingertip-to-finger band because a graded row only works if the widest
  tooth can carry load; at 25-70 mm width with 1.5-6 mm pitch, FDM can print 2-4 distinct
  stiffness zones. Design extra from Vortsepneva 2022 and Guralnick 1999: the row
  pattern is a projection of the formation-zone outline and shape change needs only
  secretion plus post-secretional movement, so one template outline can generate a
  whole row family.'
provenance:
  query: radula functional morphology feeding gastropod
  seed: z009
  source: openalex
  worker: z009
  batch: 2
---

# Graded tooth row, scraper to broom

Organism: Intertidal Gastropoda, 23 species (Cellana, Monodonta, Lunella, Turbo, Astralium, Nerita, Cerithium, Murex, Thais, Conus).

Structure. One transverse row follows the formula M+L+R+L+M: a single central rachidian tooth, 1 to 5 lateral teeth per side, then 1 to uncountable marginal teeth per side, all mirrored about the midline. Crown form changes along that sequence, from broad serrated, flat-ellipsoid, vase, saucer or hood-shaped centrals through falcate and rhomboid laterals to tricuspid inner marginals and fine multicuspid feathery outer marginals.

Function. A single stroke detaches material with the central and lateral teeth and gathers the loosened particles with the outward-shrinking marginals, which decrease in a descending array toward the ribbon edge. Different diets reuse the same ribbon by switching elements on or off: grazers have uncountable marginals, detritivores two, shell borers none, and cone snails only a single marginal element.

Mechanism. Tooth size and therefore contact load fall outward across the row, so one band scrapes in the middle and sweeps at the edges during the same pass. All elements ride in one flexible membrane so they tilt and share load, and worn teeth are replaced by fresh rows advancing over the odontophore. Krings 2019 report different Young's modulus and hardness at different positions within a taenioglossan row, so the gradient is in stiffness as well as size, and the abstract of Vortsepneva 2022 gives its cause: teeth harden and mineralize on being shifted forward to the working zone.

Scale: organism 0.1 to 0.3 mm; proposed brick 25 to 80 mm.

References:
- Radular Morphology and Relationship Between Shell Size and Radula Size of Few Dominating Intertidal Gastropod Mollusks of Veraval Coast, Gujarat (2022), doi:10.3389/fmars.2022.657124
- Differences in the Young modulus and hardness reflect different functions of teeth within the taenioglossan radula of gastropods (2019), doi:10.1016/j.zool.2019.125713
- Main patterns of radula formation and ontogeny in Gastropoda (2022), doi:10.1002/jmor.21538
- INTEGRATING DEVELOPMENTAL EVOLUTIONARY PATTERNS AND MECHANISMS: A CASE STUDY USING THE GASTROPOD RADULA (1999), doi:10.1111/j.1558-5646.1999.tb03780.x

Notes. Overlap: blk_keyhole_limpet_hooked_tooth_broom and blk_limpet_radular_rasp_band already claim the many-marginal broom and the rasp band; blk_collectively_loaded_radular_tooth_rows claims load sharing. What this card contributes is the counted row formula M+L+R+L+M with the diet-keyed element on/off table from 23 species, which is directly usable as a template parameter set rather than as a shape. Caution on the reference list: the Krings 2019 hit carried an EMPTY abstract field, so its modulus/hardness claim rests on its title alone and should be re-checked before promotion. print_scale_mm chosen as a fingertip-to-finger band because a graded row only works if the widest tooth can carry load; at 25-70 mm width with 1.5-6 mm pitch, FDM can print 2-4 distinct stiffness zones. Design extra from Vortsepneva 2022 and Guralnick 1999: the row pattern is a projection of the formation-zone outline and shape change needs only secretion plus post-secretional movement, so one template outline can generate a whole row family.
