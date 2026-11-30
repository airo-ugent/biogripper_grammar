---
id: blk_slanted_microprism_directional_adhesion
name: Slanted microprism directional adhesion film
organism: Gekko spp. (gecko), backward-tilted setal shafts of the toe pad
structure: 'A single-level film of slanted wedge-faced microprisms: one version cast
  RTV silicone onto a commercial diffraction-grating sheet at about 1000 lines per
  mm, so roughly 1 um pattern pitch, the other printed in elastomer by digital light
  processing as macroscale micropillars whose surfaces carry embedded sub-micron grating
  topography. There is no second hierarchical level and no nanoscale fibre tip.'
function: It provides a strong directional hold with a non-adhesive rest state and
  passive detachment, so the pad sticks when pressed and dragged and lets go when
  lifted straight off, which suits a pad that must not grab the workpiece between
  strokes. The animal uses the same tilt asymmetry to grip on the downstroke and shed
  on the upstroke.
mechanism: Under forward shear the slanted leading faces are pressed into the substrate
  and real contact area grows, so hold force rises with displacement. Lifting normal
  or peeling near 90 deg presents a shrinking contact line that unzips at almost no
  force. Splitting the film into pillars keeps it compliant enough to follow surface
  texture even without the gecko's spatulae.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 30.0
- 100.0
fdm_evidence: []
other_print_evidence:
- 'Digital light processing 3D printing of the adhesive film itself: macroscale micropillars
  with embedded sub-micron grating topography from 1000 lines/mm optical gratings
  - Hassan 2026'
actuation:
- passive
- host_jaw
parameters:
- name: microstructure_pitch_um
  min: 1
  max: 50
  unit: um
  note: the 1000 lines/mm grating sheet is 1 um pitch (Hassan 2026); FDM cannot print
    it, so treat it as a mould-skin parameter
- name: patch_side_mm
  min: 28
  max: 102
  unit: mm
  note: square sides equivalent to the tested 8.06-103.23 cm2 contact areas (Hassan
    2025)
- name: peel_angle_deg
  min: 30
  max: 90
  unit: deg
  note: peel tested across angles; peak peel strength at 30 deg, release under 1 N
    at 90 deg (Hassan 2025, Hassan 2026)
- name: microstructure_height_um
  min: null
  max: null
  unit: um
  note: not reported in the abstracts; take the 100 um wedge height of Pang 2022 (card
    1) as a starting mould depth
- name: pillar_diameter_mm
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed printable coarse pillar, informed by the 300 um cast pillar of Pang
    2022
- name: rest_state
  min: null
  max: null
  unit: none
  note: non-adhesive until sheared (Hassan 2025); a template could flip slant direction
    per row to tune it
references:
- doi: 10.1088/1748-3190/ae39bc
  arxiv: null
  title: 'Print, pattern, stick: low-cost gecko-inspired adhesives using embedded
    diffraction structures'
  year: 2026
  resolved: true
- doi: 10.1002/eng2.70352
  arxiv: null
  title: 'Scalable Gecko-Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost,
    Directional PDMS System'
  year: 2025
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
tags:
- adhere
- conform
- lock
- wipe
confidence: 0.2
status: verified
restricted: false
notes: 'Measured values. Hassan 2025 (abstract only, no text_file): contact areas
  8.06-103.23 cm2; maximum shear stress 19.10 kPa, supporting up to 7.105 kg; peel
  forces below 1 N at 90 deg; performance recovered after contamination and cleaning;
  made by casting RTV silicone onto commercial diffraction-grated sheets with 3D-printed
  fixtures and no cleanroom; stated limitations are single-level microstructure and
  absent nanoscale features, giving weak performance on varying surface structures;
  the authors'' own next step is resin-printed moulds carrying wedge-shaped and angled
  structures plus microporous filters. Hassan 2026 (abstract only): shear forces exceeding
  80 N at 103.2 cm2; peak peel strength 21.94 N and detachment energy 3.88 J/m2 at
  a 30 deg peel angle for a 103.2 cm2 patch; nonlinear increase of shear performance
  with contact area; anisotropic adhesion across peel angles; claimed 10-100x fabrication-cost
  reduction against cleanroom and roll-to-roll routes. Neither source names a filament,
  and 3D-printed fixtures is an unstated process for a non-mechanism part, so fdm_evidence
  stays empty here; the FDM-adjacent route this seed actually demonstrates is printing
  a mould and casting the film. DLP is a photopolymer process and belongs in other_print_evidence,
  and a cast part would go there too even when the mould was FDM-printed. print_scale_mm
  30-100 mm taken directly from the 8.06-103.23 cm2 patch areas, i.e. 28-102 mm square
  sides, trimmed to a fingertip-to-forearm brick. Overlap: the same directional-asperity
  idea as pad_tread (layer-ridge directional friction face) and the hook rake of pad_microspine;
  it adds measured adhesion pressure (19.10 kPa), peel force at two angles, and a
  detachment energy (3.88 J/m2) that no existing pad brick records. Doubt: at 5-150
  mm FDM scale the printed version delivers directional friction and interlock, not
  19 kPa of dry adhesion, hence the low confidence.'
provenance:
  query: 3D printed gecko-inspired adhesive
  seed: g006
  source: openalex
  worker: g006
  batch: 4
---

# Slanted microprism directional adhesion film

Organism: Gekko spp. (gecko), backward-tilted setal shafts of the toe pad.

Structure. A single-level film of slanted wedge-faced microprisms: one version cast RTV silicone onto a commercial diffraction-grating sheet at about 1000 lines per mm, so roughly 1 um pattern pitch, the other printed in elastomer by digital light processing as macroscale micropillars whose surfaces carry embedded sub-micron grating topography. There is no second hierarchical level and no nanoscale fibre tip.

Function. It provides a strong directional hold with a non-adhesive rest state and passive detachment, so the pad sticks when pressed and dragged and lets go when lifted straight off, which suits a pad that must not grab the workpiece between strokes. The animal uses the same tilt asymmetry to grip on the downstroke and shed on the upstroke.

Mechanism. Under forward shear the slanted leading faces are pressed into the substrate and real contact area grows, so hold force rises with displacement. Lifting normal or peeling near 90 deg presents a shrinking contact line that unzips at almost no force. Splitting the film into pillars keeps it compliant enough to follow surface texture even without the gecko's spatulae.

Scale: organism 2 to 20 mm; proposed brick 30 to 100 mm.

Other print evidence (not FDM):
- Digital light processing 3D printing of the adhesive film itself: macroscale micropillars with embedded sub-micron grating topography from 1000 lines/mm optical gratings - Hassan 2026

References:
- Print, pattern, stick: low-cost gecko-inspired adhesives using embedded diffraction structures (2026), doi:10.1088/1748-3190/ae39bc
- Scalable Gecko-Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost, Directional PDMS System (2025), doi:10.1002/eng2.70352
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5

Notes. Measured values. Hassan 2025 (abstract only, no text_file): contact areas 8.06-103.23 cm2; maximum shear stress 19.10 kPa, supporting up to 7.105 kg; peel forces below 1 N at 90 deg; performance recovered after contamination and cleaning; made by casting RTV silicone onto commercial diffraction-grated sheets with 3D-printed fixtures and no cleanroom; stated limitations are single-level microstructure and absent nanoscale features, giving weak performance on varying surface structures; the authors' own next step is resin-printed moulds carrying wedge-shaped and angled structures plus microporous filters. Hassan 2026 (abstract only): shear forces exceeding 80 N at 103.2 cm2; peak peel strength 21.94 N and detachment energy 3.88 J/m2 at a 30 deg peel angle for a 103.2 cm2 patch; nonlinear increase of shear performance with contact area; anisotropic adhesion across peel angles; claimed 10-100x fabrication-cost reduction against cleanroom and roll-to-roll routes. Neither source names a filament, and 3D-printed fixtures is an unstated process for a non-mechanism part, so fdm_evidence stays empty here; the FDM-adjacent route this seed actually demonstrates is printing a mould and casting the film. DLP is a photopolymer process and belongs in other_print_evidence, and a cast part would go there too even when the mould was FDM-printed. print_scale_mm 30-100 mm taken directly from the 8.06-103.23 cm2 patch areas, i.e. 28-102 mm square sides, trimmed to a fingertip-to-forearm brick. Overlap: the same directional-asperity idea as pad_tread (layer-ridge directional friction face) and the hook rake of pad_microspine; it adds measured adhesion pressure (19.10 kPa), peel force at two angles, and a detachment energy (3.88 J/m2) that no existing pad brick records. Doubt: at 5-150 mm FDM scale the printed version delivers directional friction and interlock, not 19 kPa of dry adhesion, hence the low confidence.
