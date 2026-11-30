---
id: blk_resilin_graded_bristle_socket
name: Resilin-graded bristle socket
organism: Ischnura elegans (blue-fronted damselfly)
structure: 'The material make-up of one grooming bristle, read from autofluorescence:
  the socket it sits in is unsclerotised and rubber-like, the base of the flag is
  heavily sclerotised and becomes resilin-rich toward its apex, and the concave lamina
  is almost entirely resilin-like.'
function: Lets a single bristle hinge into the contour of an eye or an antenna during
  a scraping stroke while its shaft still transmits load, and keeps the socket from
  fatigue under repeated bouts.
mechanism: 'Stiffness is graded along one continuous element instead of split into
  a hinge and a beam: the compliant socket acts as a rotational spring, the sclerotised
  lower shaft carries bending, and the soft upper lamina conforms to the target. Because
  nothing is a separate part, there is no clearance to jam and no stress concentration
  at a root.'
bio_scale_mm:
- 0.044
- 0.21
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: bristle_height_mm
  min: 4.0
  max: 10.0
  unit: mm
  note: bio 0.21 mm
- name: root_hinge_wall_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: single-material proxy for the soft resilin socket; one nozzle width
- name: shaft_wall_mm
  min: 1.2
  max: 2.4
  unit: mm
  note: proxy for the sclerotised basal portion
- name: tip_wall_mm
  min: 0.4
  max: 0.8
  unit: mm
  note: proxy for the resilin-rich apex and lamina
- name: lamina_infill_pct
  min: 20
  max: 100
  unit: '%'
  note: not from source; gradient route on a single-extruder FDM build
- name: socket_clearance_mm
  min: 0.0
  max: 0.4
  unit: mm
  note: 0 = monolithic flexure, 0.4 = printed-in clearance
references:
- doi: 10.3762/bjnano.15.102
  arxiv: null
  title: Functional morphology of cleaning devices in the damselfly Ischnura elegans
    (Odonata, Coenagrionidae)
  year: 2024
  resolved: true
tags:
- brush
- conform
- clean
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: Same organ as the flag-setae comb card but a different design principle (graded
  root compliance rather than comb geometry), so kept separate for the pad_bristle
  template and for the flexure and return_strip registry gaps. The biological gradient
  is a protein gradient (resilin vs sclerotised cuticle) that FDM cannot copy in one
  material; the brick emulates it with wall thickness and infill along one filament
  path, which is why confidence is lower. Fluorescence colours in the source are an
  interpretation of sclerotisation level, not measured moduli, and no stiffness numbers
  are reported. Overlaps the flexure brick (monolithic hinge) and pad_bristle.
provenance:
  query: fly leg grooming setae particle removal
  seed: s086
  source: s2
  worker: s086
  batch: 1
---

# Resilin-graded bristle socket

Organism: Ischnura elegans (blue-fronted damselfly).

Structure. The material make-up of one grooming bristle, read from autofluorescence: the socket it sits in is unsclerotised and rubber-like, the base of the flag is heavily sclerotised and becomes resilin-rich toward its apex, and the concave lamina is almost entirely resilin-like.

Function. Lets a single bristle hinge into the contour of an eye or an antenna during a scraping stroke while its shaft still transmits load, and keeps the socket from fatigue under repeated bouts.

Mechanism. Stiffness is graded along one continuous element instead of split into a hinge and a beam: the compliant socket acts as a rotational spring, the sclerotised lower shaft carries bending, and the soft upper lamina conforms to the target. Because nothing is a separate part, there is no clearance to jam and no stress concentration at a root.

Scale: organism 0.044 to 0.21 mm; proposed brick 12 to 40 mm.

References:
- Functional morphology of cleaning devices in the damselfly Ischnura elegans (Odonata, Coenagrionidae) (2024), doi:10.3762/bjnano.15.102

Notes. Same organ as the flag-setae comb card but a different design principle (graded root compliance rather than comb geometry), so kept separate for the pad_bristle template and for the flexure and return_strip registry gaps. The biological gradient is a protein gradient (resilin vs sclerotised cuticle) that FDM cannot copy in one material; the brick emulates it with wall thickness and infill along one filament path, which is why confidence is lower. Fluorescence colours in the source are an interpretation of sclerotisation level, not measured moduli, and no stiffness numbers are reported. Overlaps the flexure brick (monolithic hinge) and pad_bristle.
