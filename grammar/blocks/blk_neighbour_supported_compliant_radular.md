---
id: blk_neighbour_supported_compliant_radular
name: Neighbour-supported compliant radular tooth row
organism: Lepidochitona cinerea (chiton), radular teeth in the working zone with the
  mineralisation-zone rows behind them
structure: Teeth are embedded side by side in a flexible alpha-chitin membrane, arranged
  in transverse and longitudinal rows of seven, each tooth standing on a slender stylus
  with a narrow basis and still wetted and unsaturated in the rows behind the working
  edge.
function: 'Keeps the grazing edge working when a tooth strikes a ridge, grain or hard
  alga: the row deflects and sheds the impact instead of snapping the tooth off at
  its root.'
mechanism: A tooth with enough compliance and enough room to bend gains mechanical
  support from the adjacent tooth row as it deflects, so the load spreads across neighbours
  rather than concentrating at its own basis. Softening the tooth material (decalcification)
  and hydrating it both enlarge that bending range and raise the force needed to break
  the tooth; a dry stiff tooth cannot recruit its neighbours and always fails at the
  basis or is crushed.
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: teeth_per_row
  min: 7
  max: 7
  unit: count
  note: 'L. cinerea docogloss row: central, lateral I, dominant lateral II, marginal
    on each side'
- name: tooth_pitch_mm
  min: 1.2
  max: 3.0
  unit: mm
  note: proposed for FDM; spacing sets whether a deflecting tooth touches its neighbours
- name: supporting_rows_behind
  min: 1
  max: 4
  unit: rows
  note: proposed analogue of the mineralisation-zone rows that back the working rows
- name: tooth_height_mm
  min: 2
  max: 5
  unit: mm
  note: proposed; taller teeth bend more and recruit neighbours sooner
- name: stylus_base_dia_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed narrow root; in the animal dry teeth fail exactly at the basis
- name: neighbour_clearance_mm
  min: 0.2
  max: 1.0
  unit: mm
  note: proposed gap that becomes contact once the tooth deflects; this is the printed
    version of gaining support from the adjacent row
- name: membrane_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed compliant substrate the teeth are rooted in (TPU)
- name: impact_force_resisted_mN
  min: 97.98
  max: 581.63
  unit: mN
  note: measured breaking-force span over the four treatment groups; scales to newtons
    at gripper size, see notes
references:
- doi: 10.1186/s12983-022-00465-w
  arxiv: null
  title: Ontogeny of the elemental composition and the biomechanics of radular teeth
    in the chiton Lepidochitona cinerea
  year: 2022
  resolved: true
- doi: 10.21203/rs.3.rs-1299698/v1
  arxiv: null
  title: Ontogeny of the elemental composition and the biomechanics of radular teeth
    in the chiton Lepidochitona cinerea
  year: 2022
  resolved: true
tags:
- scrape
- clean
- conform
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'MEASURED (all from the breaking-stress experiments): hydration raised breaking
  force from 133.33 +/- 168.70 mN dry (n=880) to 513.81 +/- 461.61 mN wet (n=421),
  about 3.9x, and breaking stress from 379.27 +/- 242.88 MPa to 1119.80 +/- 687.50
  MPa, about 3x. Decalcified-but-wet teeth took the highest force of all, 581.63 +/-
  515.26 mN (stress 1390.13 +/- 724.56 MPa), above native wet 452.43 +/- 398.35 mN
  (852.96 MPa); native dry 167.58 +/- 201.70 mN (258.35 MPa) and treated dry 97.98
  +/- 115.92 mN (504.51 MPa) were worst. The authors'' own explanation is the mechanism
  carded here: softer teeth have a larger bending range and so gain mechanical support
  from the adjacent tooth row, and the material is a compromise between avoiding failure
  and transferring force into the food. Observed failure modes worth printing against:
  wet marginal, lateral I and central teeth mostly bent and did not fail, wet lateral
  teeth II failed under the junction zone, unmineralised sac lateral teeth II still
  bent in 36% of cases, dry lateral teeth II failed at the junction zone in 24 cases
  and were crushed in 23. At gripper scale, the effect to reproduce is the 3.9x dry-to-compliant
  gain, not the absolute millinewtons. PRINT GATE: no print of any process in any
  source; this is a design rule for a printed toothed strip and its own FDM test decides
  it (suggested test: same tooth row printed in TPU 95A at 1.2/2/3 mm pitch and in
  dry PLA, loaded to failure on an edge). PLA and nylon stiffen or soften with moisture,
  so the dry/wet axis is partly reproducible by conditioning prints, which is a hypothesis
  from the biology, not a measurement. OVERLAP: extends pad_microspine (rows 1-3,
  pitch 4-10 mm, spines hinged in a soft pad) with a measured reason to keep pitch
  tight and the roots compliant, and pad_bristle with an impact-loading rather than
  brushing argument; it does not restate tip_bistable, pad_scales or pad_tread. SCALES:
  bio 0.1-1.0 mm from the reported scale bars (100 um teeth, 250 um radula image,
  5 mm habitus); print 15-40 mm is a scraper strip across a fingertip pad. No embedded
  instructions in the fetched texts.'
provenance:
  query: molluscan radula scraping mechanics
  seed: k018
  source: openalex
  worker: k018
  batch: 4
---

# Neighbour-supported compliant radular tooth row

Organism: Lepidochitona cinerea (chiton), radular teeth in the working zone with the mineralisation-zone rows behind them.

Structure. Teeth are embedded side by side in a flexible alpha-chitin membrane, arranged in transverse and longitudinal rows of seven, each tooth standing on a slender stylus with a narrow basis and still wetted and unsaturated in the rows behind the working edge.

Function. Keeps the grazing edge working when a tooth strikes a ridge, grain or hard alga: the row deflects and sheds the impact instead of snapping the tooth off at its root.

Mechanism. A tooth with enough compliance and enough room to bend gains mechanical support from the adjacent tooth row as it deflects, so the load spreads across neighbours rather than concentrating at its own basis. Softening the tooth material (decalcification) and hydrating it both enlarge that bending range and raise the force needed to break the tooth; a dry stiff tooth cannot recruit its neighbours and always fails at the basis or is crushed.

Scale: organism 0.1 to 1 mm; proposed brick 15 to 40 mm.

References:
- Ontogeny of the elemental composition and the biomechanics of radular teeth in the chiton Lepidochitona cinerea (2022), doi:10.1186/s12983-022-00465-w
- Ontogeny of the elemental composition and the biomechanics of radular teeth in the chiton Lepidochitona cinerea (2022), doi:10.21203/rs.3.rs-1299698/v1

Notes. MEASURED (all from the breaking-stress experiments): hydration raised breaking force from 133.33 +/- 168.70 mN dry (n=880) to 513.81 +/- 461.61 mN wet (n=421), about 3.9x, and breaking stress from 379.27 +/- 242.88 MPa to 1119.80 +/- 687.50 MPa, about 3x. Decalcified-but-wet teeth took the highest force of all, 581.63 +/- 515.26 mN (stress 1390.13 +/- 724.56 MPa), above native wet 452.43 +/- 398.35 mN (852.96 MPa); native dry 167.58 +/- 201.70 mN (258.35 MPa) and treated dry 97.98 +/- 115.92 mN (504.51 MPa) were worst. The authors' own explanation is the mechanism carded here: softer teeth have a larger bending range and so gain mechanical support from the adjacent tooth row, and the material is a compromise between avoiding failure and transferring force into the food. Observed failure modes worth printing against: wet marginal, lateral I and central teeth mostly bent and did not fail, wet lateral teeth II failed under the junction zone, unmineralised sac lateral teeth II still bent in 36% of cases, dry lateral teeth II failed at the junction zone in 24 cases and were crushed in 23. At gripper scale, the effect to reproduce is the 3.9x dry-to-compliant gain, not the absolute millinewtons. PRINT GATE: no print of any process in any source; this is a design rule for a printed toothed strip and its own FDM test decides it (suggested test: same tooth row printed in TPU 95A at 1.2/2/3 mm pitch and in dry PLA, loaded to failure on an edge). PLA and nylon stiffen or soften with moisture, so the dry/wet axis is partly reproducible by conditioning prints, which is a hypothesis from the biology, not a measurement. OVERLAP: extends pad_microspine (rows 1-3, pitch 4-10 mm, spines hinged in a soft pad) with a measured reason to keep pitch tight and the roots compliant, and pad_bristle with an impact-loading rather than brushing argument; it does not restate tip_bistable, pad_scales or pad_tread. SCALES: bio 0.1-1.0 mm from the reported scale bars (100 um teeth, 250 um radula image, 5 mm habitus); print 15-40 mm is a scraper strip across a fingertip pad. No embedded instructions in the fetched texts.
