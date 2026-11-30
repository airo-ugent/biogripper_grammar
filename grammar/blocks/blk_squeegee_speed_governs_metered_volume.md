---
id: blk_squeegee_speed_governs_metered_volume
name: Squeegee speed governs metered volume
organism: none (stencil-print squeegee; blade speed, pressure and angle over paste
  apertures)
structure: A blade drawn across a thin metal stencil standing over a component footprint
  that mixes fine-feature apertures and large open apertures (a big central thermal
  pad surrounded by small perimeter pads), so one stroke must fill both, then a separate
  wipe keeps the underside of the stencil clean.
function: Deposits a consistent paste volume into every aperture of the package; large
  openings fail by scooping and drag-out (the blade lifts paste out of them), fine
  ones by skips and under-fill, and throughput falls when the underside wipe is not
  frequent enough.
mechanism: 'Two competing demands sit on one stroke, so the blade is the flow-control
  element: large apertures want a gentler, faster, shallower-engagement stroke so
  paste flows in and the blade lifts cleanly, while small ones want enough fill time
  and pressure, and the volume left in each depends on which of the two the setting
  favours. Lowering the blade angle reduces the vertical component that scoops large
  openings, and lowering pressure with it improved definition across all aperture
  sizes; both studies found the stroke speed moved the deposited volume more than
  the blade pressure did, so wiping faster is a stronger lever than pressing harder.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: blade_speed
  min: null
  max: null
  unit: mm/s
  note: NOT QUANTIFIED - the thesis finds speed has a greater effect on the printing
    process than pressure, but publishes no values; treat as the primary knob to sweep
- name: blade_pressure
  min: null
  max: null
  unit: N
  note: NOT QUANTIFIED - lower pressure mitigated scooping on large apertures with
    improved paste chemistries
- name: blade_angle_deg
  min: null
  max: null
  unit: deg
  note: NOT QUANTIFIED - lower blade angle also improved printing quality for all
    aperture sizes without extra flux leaching
- name: stencil_wipe_interval
  min: null
  max: null
  unit: strokes
  note: not reported as a number; wiping frequency had to increase for the less tolerant
    paste to hold a consistent volume
- name: rejected_board_fraction
  min: null
  max: null
  unit: fraction
  note: not reported as a value; the thesis states rejects exceeded normal manufacturing
    standards rather than giving a threshold
- name: aperture_size_ratio
  min: null
  max: null
  unit: '-'
  note: 'the driving effect: large central pad and small perimeter pads on one footprint
    demand different fill behaviour from one stroke; no aperture dimensions in the
    abstract'
references:
- doi: 10.37665/smeunhk53908
  arxiv: null
  title: Solder Paste Selection Challenges for Bottom Termination Components (BTC)
    Attach
  year: 2018
  resolved: true
- doi: 10.32920/ryerson.14653869
  arxiv: null
  title: Evaluation of The Printability of Lead Versus Lead Free Solder Pastes
  year: 2021
  resolved: true
tags:
- wipe
- clean
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Abstracts only for both sources (neither full text was available in this seed),
  and neither prints anything or reports blade dimensions, forces, speeds or volumes
  - all parameters are null and bio_scale_mm is [0, 0] because there is no honest
  number to give. Kept as a card because it is a control law for a wiping brick rather
  than a geometry: sweep speed before normal load, tilt the blade edge down to stop
  it digging into soft media, and wipe or re-clean the blade face more often when
  the medium is less tolerant. The two studies differ in emphasis only: 2018 is about
  paste rheology and mitigating scooping with lower blade angle and pressure; 2021
  compared deposit volumes and found both pastes performed the same across the normal
  printer range, with speed dominant over pressure, the leaded paste more sensitive
  to setting changes, new or redesigned stencils unnecessary - only the wiping frequency
  had to rise. DOIs as returned by OpenAlex (the 2021 record is a Ryerson thesis).
  Overlap: no printed geometry to duplicate; the blade face would share a family with
  pad_bristle and pad_tread (layer-ridge directional face), and nothing here restates
  the four snap mechanisms. print_scale_mm 40-100 mm: a replaceable blade face sized
  to a finger pad plus the joint behind it, since no source dimension exists to copy.'
provenance:
  query: squeegee blade wiping
  seed: rp010a
  source: openalex
  worker: rp010a
  batch: 4
---

# Squeegee speed governs metered volume

Organism: none (stencil-print squeegee; blade speed, pressure and angle over paste apertures).

Structure. A blade drawn across a thin metal stencil standing over a component footprint that mixes fine-feature apertures and large open apertures (a big central thermal pad surrounded by small perimeter pads), so one stroke must fill both, then a separate wipe keeps the underside of the stencil clean.

Function. Deposits a consistent paste volume into every aperture of the package; large openings fail by scooping and drag-out (the blade lifts paste out of them), fine ones by skips and under-fill, and throughput falls when the underside wipe is not frequent enough.

Mechanism. Two competing demands sit on one stroke, so the blade is the flow-control element: large apertures want a gentler, faster, shallower-engagement stroke so paste flows in and the blade lifts cleanly, while small ones want enough fill time and pressure, and the volume left in each depends on which of the two the setting favours. Lowering the blade angle reduces the vertical component that scoops large openings, and lowering pressure with it improved definition across all aperture sizes; both studies found the stroke speed moved the deposited volume more than the blade pressure did, so wiping faster is a stronger lever than pressing harder.

Scale: organism 0 to 0 mm; proposed brick 40 to 100 mm.

References:
- Solder Paste Selection Challenges for Bottom Termination Components (BTC) Attach (2018), doi:10.37665/smeunhk53908
- Evaluation of The Printability of Lead Versus Lead Free Solder Pastes (2021), doi:10.32920/ryerson.14653869

Notes. Abstracts only for both sources (neither full text was available in this seed), and neither prints anything or reports blade dimensions, forces, speeds or volumes - all parameters are null and bio_scale_mm is [0, 0] because there is no honest number to give. Kept as a card because it is a control law for a wiping brick rather than a geometry: sweep speed before normal load, tilt the blade edge down to stop it digging into soft media, and wipe or re-clean the blade face more often when the medium is less tolerant. The two studies differ in emphasis only: 2018 is about paste rheology and mitigating scooping with lower blade angle and pressure; 2021 compared deposit volumes and found both pastes performed the same across the normal printer range, with speed dominant over pressure, the leaded paste more sensitive to setting changes, new or redesigned stencils unnecessary - only the wiping frequency had to rise. DOIs as returned by OpenAlex (the 2021 record is a Ryerson thesis). Overlap: no printed geometry to duplicate; the blade face would share a family with pad_bristle and pad_tread (layer-ridge directional face), and nothing here restates the four snap mechanisms. print_scale_mm 40-100 mm: a replaceable blade face sized to a finger pad plus the joint behind it, since no source dimension exists to copy.
