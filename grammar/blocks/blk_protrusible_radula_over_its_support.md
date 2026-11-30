---
id: blk_protrusible_radula_over_its_support
name: Protrusible radula over its support
organism: Gastropoda (snails and slugs) rasping feeding apparatus
structure: The toothed ribbon lies over a firm, curved internal support and can be
  pushed out of the mouth and drawn back over that support. The support sets the curvature
  the ribbon is stretched around, so the working end bows outward while the rest stays
  flat.
function: Protruding places the teeth on a fresh patch of surface and the pull-back
  drives them through the cut, so a short organ covers a longer stroke. Combined with
  steering, it lets a grazing animal follow a curved wall, a pit or a groove.
mechanism: 'Tension along the ribbon''s axis stretches it over the support and presents
  the working end; releasing that tension lets the elastic ribbon and its backing
  return it. The organ moves in three dimensions, the rasping stroke plus lateral
  and vertical steering, which is what keeps the teeth set into a curved substrate
  through the whole stroke. A brick analogue is a ribbon pad carried on a short prismatic
  tongue: one tendon for the protract and retract stroke, a compliant mount for the
  steering, and the jaw closing supplying only the normal force.'
bio_scale_mm:
- 2.0
- 60.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
- host_jaw
parameters:
- name: protrusion_stroke_mm
  min: 8.0
  max: 35.0
  unit: mm
  note: proposed; travel of the pad along the tongue axis
- name: support_radius_mm
  min: 12.0
  max: 50.0
  unit: mm
  note: proposed; curvature the ribbon is stretched over, sets the presented bow
- name: lateral_sweep_deg
  min: 5.0
  max: 30.0
  unit: deg
  note: proposed; passive yaw from the compliant mount
- name: tongue_length_mm
  min: 40.0
  max: 90.0
  unit: mm
  note: proposed; length of the carried segment
- name: pad_width_mm
  min: 10.0
  max: 35.0
  unit: mm
  note: proposed; ribbon width at the working end
- name: neck_diameter_mm
  min: 8.0
  max: 20.0
  unit: mm
  note: proposed; slender root that reaches into a gap before the pad engages
references:
- doi: 10.1116/6.0003672
  arxiv: null
  title: 'Performance of biological food processing interfaces: Perspectives on the
    science of mollusc radula'
  year: 2024
  resolved: true
tags:
- scrape
- wipe
- reach
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'The abstract supports only the statement that the radula performs complex
  three-dimensional motions during interaction with food and that supporting structures
  exist; the anatomy behind that (odontophore cartilage, protractor and retractor
  muscles, protrusion and retraction) is my background reading, not a quotation, and
  should be re-checked against the full text. Two seed hits on radula muscle physiology
  (10.1007/bf00696475, 10.1016/0742-8413(87)90125-3) are title-only records with no
  abstract, so they are deliberately not cited. This card is the most mechanism-heavy
  and the least brick-like of the four: a stroke plus a sweep is an actuated subassembly,
  so confidence is lower and the tendon route needs a servo or a jaw-driven cam. It
  is the only card here that reaches the reach class (neck diameter and a slender
  tongue) as well as scraping; the mount overlaps the planned dxl_wrist and flexure
  bricks rather than any existing card. No print evidence of any kind was found, and
  bio_scale_mm is an estimate for the whole rasping appendage.'
provenance:
  query: mollusc radula scraping mechanics
  seed: s067
  source: crossref
  worker: s067
  batch: 1
---

# Protrusible radula over its support

Organism: Gastropoda (snails and slugs) rasping feeding apparatus.

Structure. The toothed ribbon lies over a firm, curved internal support and can be pushed out of the mouth and drawn back over that support. The support sets the curvature the ribbon is stretched around, so the working end bows outward while the rest stays flat.

Function. Protruding places the teeth on a fresh patch of surface and the pull-back drives them through the cut, so a short organ covers a longer stroke. Combined with steering, it lets a grazing animal follow a curved wall, a pit or a groove.

Mechanism. Tension along the ribbon's axis stretches it over the support and presents the working end; releasing that tension lets the elastic ribbon and its backing return it. The organ moves in three dimensions, the rasping stroke plus lateral and vertical steering, which is what keeps the teeth set into a curved substrate through the whole stroke. A brick analogue is a ribbon pad carried on a short prismatic tongue: one tendon for the protract and retract stroke, a compliant mount for the steering, and the jaw closing supplying only the normal force.

Scale: organism 2 to 60 mm; proposed brick 50 to 110 mm.

References:
- Performance of biological food processing interfaces: Perspectives on the science of mollusc radula (2024), doi:10.1116/6.0003672

Notes. The abstract supports only the statement that the radula performs complex three-dimensional motions during interaction with food and that supporting structures exist; the anatomy behind that (odontophore cartilage, protractor and retractor muscles, protrusion and retraction) is my background reading, not a quotation, and should be re-checked against the full text. Two seed hits on radula muscle physiology (10.1007/bf00696475, 10.1016/0742-8413(87)90125-3) are title-only records with no abstract, so they are deliberately not cited. This card is the most mechanism-heavy and the least brick-like of the four: a stroke plus a sweep is an actuated subassembly, so confidence is lower and the tendon route needs a servo or a jaw-driven cam. It is the only card here that reaches the reach class (neck diameter and a slender tongue) as well as scraping; the mount overlaps the planned dxl_wrist and flexure bricks rather than any existing card. No print evidence of any kind was found, and bio_scale_mm is an estimate for the whole rasping appendage.
