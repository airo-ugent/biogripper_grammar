---
id: blk_hierarchical_superhydrophobic_self
name: Hierarchical superhydrophobic self-cleaning texture
organism: none (3D-printed superhydrophobic microstructure surface). The source is
  a process review and the abstract I read names no biological model, so none is credited.
structure: A surface with two nested levels of relief - printed mm-to-sub-mm pillars,
  re-entrant posts or ridges, carrying a much finer micro/nano roughness on their
  flanks - so a droplet rests on solid peaks plus trapped air rather than on the plain
  wall. The review catalogues which 3D microprinting processes can hold both levels
  and which collapse them.
function: 'Sheds water and oily liquid, lets rolling droplets pick up and carry away
  debris (self-cleaning), and resists icing, corrosion and biofouling. For a cleaning
  gripper the useful direction is the inverse of adhesion: a jaw face or pad backing
  that wet sludge, suds and film will not stay stuck to, so the carried wiping medium
  releases instead of loading the tip up.'
mechanism: Air held in the texture keeps the liquid on top of the asperities, giving
  a high apparent contact angle with low contact-angle hysteresis, so a small tilt
  or the droplet's own motion moves the three-phase line instead of pinning it. Because
  the true solid-liquid contact area is only a fraction of the apparent area, wet
  adhesion, capillary pull and fouling strength all fall together, and a droplet that
  leaves takes particles with it. The mechanism only survives while the peaks stay
  dry - once liquid floods the texture the low adhesion is gone, which is why the
  review treats printing the hierarchy (coarse support plus fine top texture) as the
  hard part.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- superhydrophobic 3D microstructures fabricated by 3D microprinting and reviewed
  across processes; the abstract read names no filament process, Amjad 2025
- 'surface microstructures with tunable adhesion on a hydrogel body: digital light
  processing (DLP) 3D printing of poly(acrylamide)/poly(acrylic acid)/PEGDA/silk-fibroin/glycerol/water
  formulations, Wu 2024'
actuation:
- passive
parameters:
- name: coarse_feature_pitch
  min: 0.5
  max: 3.0
  unit: mm
  note: PROPOSED; the abstract read gives no numbers for the coarse level, and 0.5
    mm is about the FDM floor at 0.1 mm layer height
- name: coarse_feature_height
  min: 1.0
  max: 6.0
  unit: mm
  note: PROPOSED; height sets how much air the texture can hold before a wetted surface
    floods it
- name: fine_roughness_scale
  min: null
  max: null
  unit: um
  note: NOT REPORTED in the abstract read; it is a sub-100 um hierarchy that a filament
    printer cannot place, so an FDM brick needs a coating, a second material or an
    etched insert to get it
- name: apparent_contact_angle
  min: null
  max: null
  unit: deg
  note: NOT REPORTED; the abstract only states 'remarkably low wettability'
- name: roll_off_tilt
  min: null
  max: null
  unit: deg
  note: NOT REPORTED; sliding-angle evidence would be the brick's acceptance test
- name: pad_footprint
  min: 20
  max: 40
  unit: mm
  note: PROPOSED tip-face or pad-backing tile
references:
- doi: 10.1007/s40964-025-01155-9
  arxiv: null
  title: 'Superhydrophobic 3D-printed microstructures: applications, challenges, and
    prospects'
  year: 2025
  resolved: true
- doi: 10.1002/adfm.202404451
  arxiv: null
  title: 3D Printed Silk Fibroin-Based Hydrogels with Tunable Adhesion and Stretchability
    for Wearable Sensing
  year: 2024
  resolved: true
- doi: 10.37934/armne.24.1.8594
  arxiv: null
  title: Effect of Filament Pre-Drying on the Microstructure and Porosity of 3D Printed
    PLA
  year: 2024
  resolved: true
tags:
- clean
- wipe
- conform
confidence: 0.2
status: verified
restricted: false
notes: 'No measured values to report from this card''s sources: the abstract of Amjad
  2025 gives only qualitative claims (self-cleaning, anti-corrosive, drag-reductive,
  oil-repellent, anti-icing, anti-reflection, anti-biofouling; ''remarkably low wettability'')
  and states that printing the intricate microstructures is the bottleneck, with a
  scalability warning; Wu 2024 claims ''tunable adhesion'' and ''adjustable mechanical
  properties'' from composition plus surface microstructure but reports no numbers
  in the abstract. The only quantitative anchor used here is the FDM floor from Abdul
  Hamid 2024 (0.1 mm layer height, 26.42-99.21 um interlayer gap, 15.00-19.25% porosity),
  which is why the fine level of the hierarchy is marked as unprintable on a filament
  machine and confidence is low. bio_scale_mm [10,40] is the wetted patch/panel scale
  the review reasons at, not an organism measurement; print_scale_mm [20,40] is a
  fingertip-face tile chosen to match library tip bricks. OVERLAP: this is the inverse-duty
  face of pad_tread (which optimises friction, e.g. blk_knurled_tpu_friction_insert_face,
  blk_tree_frog_hexagon_channel_fdm_tread) and it competes with pad_plain''s taped
  friction skins - a self-cleaning face is deliberately low-friction-when-wet, so
  it belongs on a pad backing or a scraper flank, not on a grip face. It also pairs
  with the gecko card as the release mechanism for a loaded wiping medium. DOUBT:
  without a second process (conformal coating, nanoparticle spray, an insert) an FDM
  brick is only a coarse drainage texture - useful for channeling water off a wipe,
  not genuinely superhydrophobic. fdm_evidence empty because neither source''s abstract
  states a filament process. No embedded instructions found in any fetched text for
  this card.'
provenance:
  query: 3D printed microstructure dry adhesion
  seed: g005
  source: openalex
  worker: g005
  batch: 4
---

# Hierarchical superhydrophobic self-cleaning texture

Organism: none (3D-printed superhydrophobic microstructure surface). The source is a process review and the abstract I read names no biological model, so none is credited..

Structure. A surface with two nested levels of relief - printed mm-to-sub-mm pillars, re-entrant posts or ridges, carrying a much finer micro/nano roughness on their flanks - so a droplet rests on solid peaks plus trapped air rather than on the plain wall. The review catalogues which 3D microprinting processes can hold both levels and which collapse them.

Function. Sheds water and oily liquid, lets rolling droplets pick up and carry away debris (self-cleaning), and resists icing, corrosion and biofouling. For a cleaning gripper the useful direction is the inverse of adhesion: a jaw face or pad backing that wet sludge, suds and film will not stay stuck to, so the carried wiping medium releases instead of loading the tip up.

Mechanism. Air held in the texture keeps the liquid on top of the asperities, giving a high apparent contact angle with low contact-angle hysteresis, so a small tilt or the droplet's own motion moves the three-phase line instead of pinning it. Because the true solid-liquid contact area is only a fraction of the apparent area, wet adhesion, capillary pull and fouling strength all fall together, and a droplet that leaves takes particles with it. The mechanism only survives while the peaks stay dry - once liquid floods the texture the low adhesion is gone, which is why the review treats printing the hierarchy (coarse support plus fine top texture) as the hard part.

Scale: organism 10 to 40 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- superhydrophobic 3D microstructures fabricated by 3D microprinting and reviewed across processes; the abstract read names no filament process, Amjad 2025
- surface microstructures with tunable adhesion on a hydrogel body: digital light processing (DLP) 3D printing of poly(acrylamide)/poly(acrylic acid)/PEGDA/silk-fibroin/glycerol/water formulations, Wu 2024

References:
- Superhydrophobic 3D-printed microstructures: applications, challenges, and prospects (2025), doi:10.1007/s40964-025-01155-9
- 3D Printed Silk Fibroin-Based Hydrogels with Tunable Adhesion and Stretchability for Wearable Sensing (2024), doi:10.1002/adfm.202404451
- Effect of Filament Pre-Drying on the Microstructure and Porosity of 3D Printed PLA (2024), doi:10.37934/armne.24.1.8594

Notes. No measured values to report from this card's sources: the abstract of Amjad 2025 gives only qualitative claims (self-cleaning, anti-corrosive, drag-reductive, oil-repellent, anti-icing, anti-reflection, anti-biofouling; 'remarkably low wettability') and states that printing the intricate microstructures is the bottleneck, with a scalability warning; Wu 2024 claims 'tunable adhesion' and 'adjustable mechanical properties' from composition plus surface microstructure but reports no numbers in the abstract. The only quantitative anchor used here is the FDM floor from Abdul Hamid 2024 (0.1 mm layer height, 26.42-99.21 um interlayer gap, 15.00-19.25% porosity), which is why the fine level of the hierarchy is marked as unprintable on a filament machine and confidence is low. bio_scale_mm [10,40] is the wetted patch/panel scale the review reasons at, not an organism measurement; print_scale_mm [20,40] is a fingertip-face tile chosen to match library tip bricks. OVERLAP: this is the inverse-duty face of pad_tread (which optimises friction, e.g. blk_knurled_tpu_friction_insert_face, blk_tree_frog_hexagon_channel_fdm_tread) and it competes with pad_plain's taped friction skins - a self-cleaning face is deliberately low-friction-when-wet, so it belongs on a pad backing or a scraper flank, not on a grip face. It also pairs with the gecko card as the release mechanism for a loaded wiping medium. DOUBT: without a second process (conformal coating, nanoparticle spray, an insert) an FDM brick is only a coarse drainage texture - useful for channeling water off a wipe, not genuinely superhydrophobic. fdm_evidence empty because neither source's abstract states a filament process. No embedded instructions found in any fetched text for this card.
