---
id: blk_protrusible_pentameric_lantern_jaw
name: Protrusible pentameric lantern jaw
organism: Echinoidea (regular sea urchins; Lytechinus variegatus, Echinometra mathaei)
structure: Aristotle's lantern, a pentaradial cage of about 40 calcite ossicles -
  five teeth, ten demi-pyramids, ten epiphyses, five rotulae and ten compasses - bound
  by ligaments and hung inside the test on five trapezoidal apophyses that carry supporting
  grooves. In regular urchins the whole cone is pushed out through the mouth; in clypeasteroids
  it is flattened and non-protrusible.
function: It lets a sea urchin protrude a five-sided jaw past its aperture and graze
  macroalgae, sessile or slow benthic invertebrates and carrion by scraping or fragmenting
  them. Relative lantern size is remodelled with food conditions, and a larger lantern
  is associated with greater scraping effort and a larger grazed surface area.
mechanism: Antagonistic protractor and retractor muscle pairs push the cone out and
  withdraw it, with the ligamentous skeleton springing it back at rest. Five sectors
  close on one common axis, so the blades share load and self-centre on whatever the
  aperture finds, and the stroke is a single synchronous extrusion of five blades
  rather than five independent fingers. Printed as a five-sector blade cone on a hub
  that is pulled inward to collapse and springs out through a grooved collar.
bio_scale_mm:
- 3.98
- 40.77
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: sector count
  min: 3
  max: 6
  unit: sectors
  note: lantern is pentameric (5 teeth, 10 demi-pyramids, 10 epiphyses, 5 rotulae,
    10 compasses = 40 ossicles, Kim 2026); 3-6 lets one template print coarser cones
- name: cone diameter across flats
  min: 40
  max: 80
  unit: mm
  note: printed fingertip/hub scale; biology is bracketed by the 2.92 mm mouth and
    the 40.77 mm adult test (Kim 2026)
- name: protrusion stroke
  min: 10
  max: 40
  unit: mm
  note: design value; no stroke is reported in this hit set
- name: blade length per sector
  min: 20
  max: 45
  unit: mm
  note: as the sliding tooth card; biological tooth 3.98 mm
- name: apophyseal mount count
  min: 5
  max: 5
  unit: mounts
  note: lantern located by five grooved trapezoidal apophyses (Kim 2026)
- name: sector spacing angle
  min: 60
  max: 120
  unit: deg
  note: 72 deg for true pentameric symmetry; range keeps equal spacing for 3-6 sectors
- name: collar aperture diameter
  min: 20
  max: 60
  unit: mm
  note: peristomal aperture analogue, 2.92 mm in S. mirabilis (Kim 2026)
- name: strut wall thickness
  min: 1.6
  max: 4
  unit: mm
  note: design value for PETG/TPU demi-pyramid struts, not from a source
references:
- doi: 10.3390/ani16172733
  arxiv: null
  title: 'Micromorphology of the Aristotle’s Lantern in the Sand Dollar, Scaphechinus
    mirabilis (Echinoidea: Echinolampadacea): Insights from Scanning Electron Microscopy
    and Three-Dimensional X-Ray Microscopy'
  year: 2026
  resolved: true
- doi: 10.1086/734629
  arxiv: null
  title: Spontaneous Electrical Activity of Sea Urchin Lantern Protractor Muscle.
  year: 2025
  resolved: true
- doi: 10.2983/035.031.0335
  arxiv: null
  title: EFFECT OF DIET QUALITY ON NUTRIENT ALLOCATION TO THE TEST AND ARISTOTLE’S
    LANTERN IN THE SEA URCHIN LYTECHINUS VARIEGATUS (LAMARCK, 1816)
  year: 2012
  resolved: true
tags:
- scrape
- wipe
- clean
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'bio_scale_mm [3.98, 40.77] is a bracket, not a measurement: no source here
  gives lantern length, only the 3.98 mm tooth it carries and the 40.77 mm test (range
  33.38-63.06) it sits inside (Kim 2026). Black 1984 (10.1016/0022-0981(84)90052-2,
  functional significance of relative lantern size) and the Asnaghi 2013 PANGAEA lantern-length/test-diameter
  dataset (10.1594/pangaea.818623) would close this gap but arrived with empty abstracts
  and no full text, so they are not cited under the abstract-or-read rule. Pentaradial
  hub overlaps blk_brittle_star_disc / palm, but the mechanism claimed here is the
  synchronously extruded blade cone, not the disc, so a merge is not appropriate.
  Heflin 2012 is cited for the effort/scraping scaling and for the lantern being a
  discrete jaw complex excised at the peristomial membrane, not for any geometry.
  No printed analogue in these sources; the 0.6 is FDM risk - five coupled slides
  on one pull line can bind unless clearances are held deliberately loose.'
provenance:
  query: sea urchin Aristotle's lantern grasping
  seed: s070
  source: s2
  worker: s070
  batch: 1
---

# Protrusible pentameric lantern jaw

Organism: Echinoidea (regular sea urchins; Lytechinus variegatus, Echinometra mathaei).

Structure. Aristotle's lantern, a pentaradial cage of about 40 calcite ossicles - five teeth, ten demi-pyramids, ten epiphyses, five rotulae and ten compasses - bound by ligaments and hung inside the test on five trapezoidal apophyses that carry supporting grooves. In regular urchins the whole cone is pushed out through the mouth; in clypeasteroids it is flattened and non-protrusible.

Function. It lets a sea urchin protrude a five-sided jaw past its aperture and graze macroalgae, sessile or slow benthic invertebrates and carrion by scraping or fragmenting them. Relative lantern size is remodelled with food conditions, and a larger lantern is associated with greater scraping effort and a larger grazed surface area.

Mechanism. Antagonistic protractor and retractor muscle pairs push the cone out and withdraw it, with the ligamentous skeleton springing it back at rest. Five sectors close on one common axis, so the blades share load and self-centre on whatever the aperture finds, and the stroke is a single synchronous extrusion of five blades rather than five independent fingers. Printed as a five-sector blade cone on a hub that is pulled inward to collapse and springs out through a grooved collar.

Scale: organism 3.98 to 40.77 mm; proposed brick 40 to 90 mm.

References:
- Micromorphology of the Aristotle’s Lantern in the Sand Dollar, Scaphechinus mirabilis (Echinoidea: Echinolampadacea): Insights from Scanning Electron Microscopy and Three-Dimensional X-Ray Microscopy (2026), doi:10.3390/ani16172733
- Spontaneous Electrical Activity of Sea Urchin Lantern Protractor Muscle. (2025), doi:10.1086/734629
- EFFECT OF DIET QUALITY ON NUTRIENT ALLOCATION TO THE TEST AND ARISTOTLE’S LANTERN IN THE SEA URCHIN LYTECHINUS VARIEGATUS (LAMARCK, 1816) (2012), doi:10.2983/035.031.0335

Notes. bio_scale_mm [3.98, 40.77] is a bracket, not a measurement: no source here gives lantern length, only the 3.98 mm tooth it carries and the 40.77 mm test (range 33.38-63.06) it sits inside (Kim 2026). Black 1984 (10.1016/0022-0981(84)90052-2, functional significance of relative lantern size) and the Asnaghi 2013 PANGAEA lantern-length/test-diameter dataset (10.1594/pangaea.818623) would close this gap but arrived with empty abstracts and no full text, so they are not cited under the abstract-or-read rule. Pentaradial hub overlaps blk_brittle_star_disc / palm, but the mechanism claimed here is the synchronously extruded blade cone, not the disc, so a merge is not appropriate. Heflin 2012 is cited for the effort/scraping scaling and for the lantern being a discrete jaw complex excised at the peristomial membrane, not for any geometry. No printed analogue in these sources; the 0.6 is FDM risk - five coupled slides on one pull line can bind unless clearances are held deliberately loose.
