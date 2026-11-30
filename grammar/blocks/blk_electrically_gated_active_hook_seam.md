---
id: blk_electrically_gated_active_hook_seam
name: Electrically gated active hook seam
organism: Unnamed 'micro active hooks found in some species of plants and animals'
  in the source wording; the built device uses no organism
structure: A thin flexible layer carrying rows of hook-shaped shape-memory-alloy wire
  elements, joined to a mating face so a sheet can be fastened at many points at once
  and the fastening itself carries current.
function: Attaches a wearable or soft-robotic skin layer while letting the designer
  set how stiff that attachment is, so a supported thin sheet holds its shape under
  load and returns to compliant on command, without any separate latch.
mechanism: Lenz-Joule heating from an applied current changes each hook's stiffness,
  so the resisting force of the engaged seam under dynamic displacement is tuned rather
  than fixed; the authors report the resisting-force profile as a function of active-hook
  temperature, hook density and number of hooks. The same thermal lever is measured
  on a passive superelastic NiTi array, where detachment force rises with temperature
  until the martensite yields, and there it is driven by resistive heating traces
  embedded in the backing rather than by passing current through the hooks themselves.
bio_scale_mm:
- 0.1
- 20.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- other
- passive
parameters:
- name: hook temperature
  min: null
  max: null
  unit: degC
  note: the control variable studied, no value in the abstract; the co-read NiTi array
    was tested at 20 degC with an R-to-austenite finish near 43 degC
- name: hook density
  min: 30
  max: 240
  unit: hooks/cm2
  note: taken from the co-read superelastic array, not from Afrisal 2016, as the plausible
    span for a printed seam
- name: number of hooks per seam
  min: null
  max: null
  unit: count
  note: studied as a control variable alongside density; no value reported
- name: resisting force under dynamic displacement
  min: null
  max: null
  unit: N
  note: reported only as a profile versus temperature, density and count
- name: printed panel side
  min: 40
  max: 90
  unit: mm
  note: 'proposal: a finger- or wrist-length panel long enough to hold SMA inserts
    or printed pockets for them'
references:
- doi: 10.1109/iciafs.2016.7946574
  arxiv: null
  title: A bio-inspired electro-active Velcro mechanism using Shape Memory Alloy for
    wearable and stiffness controllable layers
  year: 2016
  resolved: true
- doi: 10.3390/met11060909
  arxiv: null
  title: Strength of Superelastic NiTi Velcro-Like Fasteners
  year: 2021
  resolved: true
tags:
- stiffen
- lock
- adhere
confidence: 0.35
status: verified
restricted: false
notes: 'Abstract only. Overlaps blk_stiffness_switchable_hooked_skin on the stiffness-switching
  role (there it is passive biological active-versus-erect spine stiffening, here
  it is Joule-heated wire) and overlaps this seed''s density-governed hook-array card
  on the thermal hook lever; candidate merge with either, flagged rather than merged
  because the part is different, a stiffened layer rather than a fastening patch.
  Confidence is low for a plain FDM brick: the active element is drawn alloy wire,
  so a print supplies the TPU layer, pockets and hook carriers and the SMA is inserted,
  a hybrid part. Vokoun 2021 is listed for the shared thermal lever and the density
  span, not as evidence that its array is printable. Disclosure: bio_scale_mm is a
  proxy - the source names no organism and reports no size - reused from the co-read
  Vokoun 2021 array (100 um wire to 20 mm array side). No printing evidence, both
  lists empty.'
provenance:
  query: hook and loop fastener engagement mechanics
  seed: o004
  source: openalex
  worker: o004
  batch: 2
---

# Electrically gated active hook seam

Organism: Unnamed 'micro active hooks found in some species of plants and animals' in the source wording; the built device uses no organism.

Structure. A thin flexible layer carrying rows of hook-shaped shape-memory-alloy wire elements, joined to a mating face so a sheet can be fastened at many points at once and the fastening itself carries current.

Function. Attaches a wearable or soft-robotic skin layer while letting the designer set how stiff that attachment is, so a supported thin sheet holds its shape under load and returns to compliant on command, without any separate latch.

Mechanism. Lenz-Joule heating from an applied current changes each hook's stiffness, so the resisting force of the engaged seam under dynamic displacement is tuned rather than fixed; the authors report the resisting-force profile as a function of active-hook temperature, hook density and number of hooks. The same thermal lever is measured on a passive superelastic NiTi array, where detachment force rises with temperature until the martensite yields, and there it is driven by resistive heating traces embedded in the backing rather than by passing current through the hooks themselves.

Scale: organism 0.1 to 20 mm; proposed brick 40 to 90 mm.

References:
- A bio-inspired electro-active Velcro mechanism using Shape Memory Alloy for wearable and stiffness controllable layers (2016), doi:10.1109/iciafs.2016.7946574
- Strength of Superelastic NiTi Velcro-Like Fasteners (2021), doi:10.3390/met11060909

Notes. Abstract only. Overlaps blk_stiffness_switchable_hooked_skin on the stiffness-switching role (there it is passive biological active-versus-erect spine stiffening, here it is Joule-heated wire) and overlaps this seed's density-governed hook-array card on the thermal hook lever; candidate merge with either, flagged rather than merged because the part is different, a stiffened layer rather than a fastening patch. Confidence is low for a plain FDM brick: the active element is drawn alloy wire, so a print supplies the TPU layer, pockets and hook carriers and the SMA is inserted, a hybrid part. Vokoun 2021 is listed for the shared thermal lever and the density span, not as evidence that its array is printable. Disclosure: bio_scale_mm is a proxy - the source names no organism and reports no size - reused from the co-read Vokoun 2021 array (100 um wire to 20 mm array side). No printing evidence, both lists empty.
