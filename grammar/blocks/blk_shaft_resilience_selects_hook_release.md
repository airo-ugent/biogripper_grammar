---
id: blk_shaft_resilience_selects_hook_release
name: Shaft resilience selects hook release mode
organism: Arctium minus (lesser burdock) versus Circaea lutetiana (enchanter's nightshade)
  as the contrasting pair
structure: 'Two hook builds in the same epizoochorous habit: the burdock bract is
  dry, cellulose-rich and set on a flattened fixed base, while the enchanter''s nightshade
  hook is the same functional shape but far more compliant and comes out of an engagement
  undamaged. Both are single hooks on a shaft; what differs is how the shaft is rooted
  and how resilient its material is.'
function: A stiff hook gives the highest pull-out load but spends itself in one dispersal
  event, breaking rather than releasing. A compliant hook lets the caught fibre slip
  out and survives, which is what anything meant to close and open hundreds of times
  has to do.
mechanism: 'Under tension a fixed-base hook holds its span open and turns the load
  into bending stress at the shaft root until the composite fractures; a resilient
  hook bends enough to widen its span and sheds the loop elastically, so the peak
  force is lower and no material is destroyed. From this Saunders argues that commercial
  hook-and-loop fastener behaves like Circaea and not like burdock, as the common
  origin story claims, and that the morphological variables inherited from Gorb miss
  two indicators: fixed versus flexible base, and the resilience (inverse Young''s
  modulus) of the hook material. For a printed brick that is a single design switch
  - root wall thickness and filament hardness choose the brittle mode or the cycling
  mode.'
bio_scale_mm:
- 0.2
- 0.25
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: hook root wall thickness
  min: 0.4
  max: 1.5
  unit: mm
  note: 'proposed sweep for one print template: a thick root is burdock-like and fractures,
    a thin root or living hinge is Circaea/Velcro-like and springs free; the sources
    give no number'
- name: hook shaft diameter
  min: 0.6
  max: 1.2
  unit: mm
  note: burdock 0.2 mm of dry cellulose composite; a polymer hook needs more section
    at the same size
- name: hook span
  min: 1.2
  max: 3.0
  unit: mm
  note: burdock ~0.25 mm
- name: shaft modulus of the biological reference
  min: 7000
  max: 15000
  unit: MPa
  note: cellulose bounds used by both Saunders and Gorb; all four burr species studied
    by Gorb fell inside them
- name: shaft modulus of the compliant comparator
  min: 30
  max: 500
  unit: MPa
  note: my proposal for TPU/PETG hooks that must flex and recover, not a value from
    the source
- name: per-hook separation force
  min: 0.0006
  max: 0.0014
  unit: N
  note: dry burdock bract, fracture mode; the compliant Circaea mode releases below
    its own fracture load, value not given in the text read
references:
- doi: 10.1186/s40638-015-0028-5
  arxiv: null
  title: A biomimetic study of natural attachment mechanisms—Arctium minus part 1
  year: 2015
  resolved: true
tags:
- lock
- adhere
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this is the same species pairing as blk_flexible_base_hook_that_springs_free
  (Circaea lutetiana and Galium aparine, with Agrimonia eupatoria and Geum urbanum
  in the comparison set), which that card draws from Gorb. New material here is Saunders''
  reading of the same data - Velcro matches Circaea, not Arctium - and his two extra
  design indicators (base fixity, material resilience), which convert the pair into
  a selection rule for a reusable hook face rather than a one-shot capture. Also new:
  the argument that stiffness of the hook decides whether the field survives a wiping
  duty cycle of thousands of engage/release events. Doubt: I read only Saunders''
  account of Gorb''s results, not Gorb''s papers; the Circaea force figures are not
  in the text available to me, and no cycle-life number exists in any source read,
  so that is the first thing a printed brick should measure.'
provenance:
  query: Arctium burr hook
  seed: ro006
  source: openalex
  worker: ro006
  batch: 3
---

# Shaft resilience selects hook release mode

Organism: Arctium minus (lesser burdock) versus Circaea lutetiana (enchanter's nightshade) as the contrasting pair.

Structure. Two hook builds in the same epizoochorous habit: the burdock bract is dry, cellulose-rich and set on a flattened fixed base, while the enchanter's nightshade hook is the same functional shape but far more compliant and comes out of an engagement undamaged. Both are single hooks on a shaft; what differs is how the shaft is rooted and how resilient its material is.

Function. A stiff hook gives the highest pull-out load but spends itself in one dispersal event, breaking rather than releasing. A compliant hook lets the caught fibre slip out and survives, which is what anything meant to close and open hundreds of times has to do.

Mechanism. Under tension a fixed-base hook holds its span open and turns the load into bending stress at the shaft root until the composite fractures; a resilient hook bends enough to widen its span and sheds the loop elastically, so the peak force is lower and no material is destroyed. From this Saunders argues that commercial hook-and-loop fastener behaves like Circaea and not like burdock, as the common origin story claims, and that the morphological variables inherited from Gorb miss two indicators: fixed versus flexible base, and the resilience (inverse Young's modulus) of the hook material. For a printed brick that is a single design switch - root wall thickness and filament hardness choose the brittle mode or the cycling mode.

Scale: organism 0.2 to 0.25 mm; proposed brick 20 to 60 mm.

References:
- A biomimetic study of natural attachment mechanisms—Arctium minus part 1 (2015), doi:10.1186/s40638-015-0028-5

Notes. Overlap: this is the same species pairing as blk_flexible_base_hook_that_springs_free (Circaea lutetiana and Galium aparine, with Agrimonia eupatoria and Geum urbanum in the comparison set), which that card draws from Gorb. New material here is Saunders' reading of the same data - Velcro matches Circaea, not Arctium - and his two extra design indicators (base fixity, material resilience), which convert the pair into a selection rule for a reusable hook face rather than a one-shot capture. Also new: the argument that stiffness of the hook decides whether the field survives a wiping duty cycle of thousands of engage/release events. Doubt: I read only Saunders' account of Gorb's results, not Gorb's papers; the Circaea force figures are not in the text available to me, and no cycle-life number exists in any source read, so that is the first thing a printed brick should measure.
