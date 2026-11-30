---
id: blk_flooded_peristome_rim_anti_stick_face
name: Flooded peristome rim anti-stick face
organism: Nepenthes (tropical pitcher plant), peristome rim of the pitcher
structure: Interconnected cavities and ridges that hold a continuous liquid film above
  the solid peaks, so anything standing on the rim meets liquid and a few isolated
  wetted asperities instead of dry solid.
function: 'It is the capture surface of the trap: the flooded rim gives a wet insect
  no purchase, and because the cavities refill the film by capillary flow the low
  friction is self-restoring rather than a coating that wears off.'
mechanism: Capillarity pins liquid inside the cavity array, so a solid-to-solid interface
  is replaced by a liquid layer and separating the two must create new liquid surface
  area instead of breaking asperity junctions, which collapses the adhesive energy.
  Wu et al. built a peristome-inspired slippery surface of this kind under a resin
  vat and report ultra-low adhesive energy at the curing interface because direct
  contact between cured resin and solid is inhibited, with faster liquid refilling;
  Zhang et al. get the same non-stick behaviour by holding a receding three-phase
  contact line in droplet-based printing.
bio_scale_mm:
- 0.05
- 0.4
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cavity_width_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: plant and replica cavities 0.12 to 0.36 mm (Song 2023); 0.4 mm is the FDM
    floor and larger cavities retain less liquid
- name: cavity_depth_mm
  min: 0.2
  max: 0.6
  unit: mm
  note: proposed by scaling the replica maxima of 0.026 to 0.106 mm with the width
- name: rib_pitch_mm
  min: 0.8
  max: 1.8
  unit: mm
  note: ridge spacing; the replica groove width was 1.73 mm
- name: cavity_wedge_angle_deg
  min: 25
  max: 35
  unit: deg
  note: keeps the retained film from running off, as in the drainage-rib card
- name: open_area_fraction
  min: null
  max: null
  unit: fraction
  note: cavity mouth area over panel area; not reported in any source here. It trades
    film retention against dry grip, so it is the knob to sweep
- name: panel_length_mm
  min: 20
  max: 45
  unit: mm
  note: blade or pad face that must release sticky residue
references:
- doi: 10.1155/2018/4795604
  arxiv: null
  title: 'Bioinspired Ultra-Low Adhesive Energy Interface for Continuous 3D Printing:
    Reducing Curing Induced Adhesion'
  year: 2018
  resolved: true
- doi: 10.1038/s41467-020-18518-1
  arxiv: null
  title: Continuous 3D printing from one single droplet
  year: 2020
  resolved: true
- doi: 10.1038/s41378-023-00573-5
  arxiv: null
  title: Temperature-responsive peristome-structured smart surface for the unidirectional
    controllable motion of large droplets
  year: 2023
  resolved: true
tags:
- clean
- wipe
- scrape
confidence: 0.3
status: verified
restricted: false
notes: 'Both printing papers are abstract-level evidence only (no text files for them
  in this seed), so no adhesive-energy number, no friction coefficient and no cavity
  dimensions are quoted; I found no measured wet friction coefficient anywhere in
  this seed, which is the data gap a follow-up fetch should close. Neither Wu nor
  Zhang printed the rim itself: Wu makes a slippery peristome-inspired interface to
  build on, Zhang controls a receding contact line, so both print-evidence lists are
  empty rather than stretched. The transferable brick is a non-fouling face for sticky
  grime (adhesive residue, sap, grease film) on a scraper or squeegee blade: a cavity
  field holding a water or oil film so residue releases instead of riding the blade.
  Costs: a flooded face deliberately sacrifices grip, it needs a replenished lubricant,
  and at 0.4 to 1.0 mm cavities the capillary retention is far weaker than the micron
  cavities the mechanism needs, hence confidence 0.3. Overlap: pad_plain and pad_tread
  are dry-friction faces and no library brick covers anti-adhesion or non-fouling,
  so this fills a hole rather than restating one; it is also the mirror image of the
  drainage-rib card, same texture with the opposite intent.'
provenance:
  query: pitcher plant peristome 3D printed
  seed: c008
  source: openalex
  worker: c008
  batch: 4
---

# Flooded peristome rim anti-stick face

Organism: Nepenthes (tropical pitcher plant), peristome rim of the pitcher.

Structure. Interconnected cavities and ridges that hold a continuous liquid film above the solid peaks, so anything standing on the rim meets liquid and a few isolated wetted asperities instead of dry solid.

Function. It is the capture surface of the trap: the flooded rim gives a wet insect no purchase, and because the cavities refill the film by capillary flow the low friction is self-restoring rather than a coating that wears off.

Mechanism. Capillarity pins liquid inside the cavity array, so a solid-to-solid interface is replaced by a liquid layer and separating the two must create new liquid surface area instead of breaking asperity junctions, which collapses the adhesive energy. Wu et al. built a peristome-inspired slippery surface of this kind under a resin vat and report ultra-low adhesive energy at the curing interface because direct contact between cured resin and solid is inhibited, with faster liquid refilling; Zhang et al. get the same non-stick behaviour by holding a receding three-phase contact line in droplet-based printing.

Scale: organism 0.05 to 0.4 mm; proposed brick 20 to 45 mm.

References:
- Bioinspired Ultra-Low Adhesive Energy Interface for Continuous 3D Printing: Reducing Curing Induced Adhesion (2018), doi:10.1155/2018/4795604
- Continuous 3D printing from one single droplet (2020), doi:10.1038/s41467-020-18518-1
- Temperature-responsive peristome-structured smart surface for the unidirectional controllable motion of large droplets (2023), doi:10.1038/s41378-023-00573-5

Notes. Both printing papers are abstract-level evidence only (no text files for them in this seed), so no adhesive-energy number, no friction coefficient and no cavity dimensions are quoted; I found no measured wet friction coefficient anywhere in this seed, which is the data gap a follow-up fetch should close. Neither Wu nor Zhang printed the rim itself: Wu makes a slippery peristome-inspired interface to build on, Zhang controls a receding contact line, so both print-evidence lists are empty rather than stretched. The transferable brick is a non-fouling face for sticky grime (adhesive residue, sap, grease film) on a scraper or squeegee blade: a cavity field holding a water or oil film so residue releases instead of riding the blade. Costs: a flooded face deliberately sacrifices grip, it needs a replenished lubricant, and at 0.4 to 1.0 mm cavities the capillary retention is far weaker than the micron cavities the mechanism needs, hence confidence 0.3. Overlap: pad_plain and pad_tread are dry-friction faces and no library brick covers anti-adhesion or non-fouling, so this fills a hole rather than restating one; it is also the mirror image of the drainage-rib card, same texture with the opposite intent.
