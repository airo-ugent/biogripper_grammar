---
id: blk_burdock_needle_profile_hooked_bract
name: Burdock needle-profile hooked bract
organism: Arctium minus (lesser burdock, Asteraceae)
structure: Each bur is a hemispherical fruit head carrying roughly 100 modified bracts,
  each flattened where it rises from the receptacle and narrowing into a stiff shaft
  that curves over to a sharp needle-like tip. The shaft is a cellulose-fibril composite
  bound in a hemicellulose-lignin matrix and is desiccated when mature.
function: It snags passing fur and feathers so the whole fruit is carried off the
  parent plant and its seeds dropped elsewhere; the attachment is single-use and never
  releases by itself. The narrow needle profile also lets the tip pierce a fibrous
  surface rather than only hooking over a fibre.
mechanism: Load on the curved tip turns each bract into a short cantilever that engages
  any fibre diameter, so capture is non-specific and probabilistic rather than tuned
  to one loop size. Pull-out is resisted by mechanical interlock plus friction, and
  with a stiff short hook the bending moment from the hook span is nearly negligible,
  so separation force is governed by shaft cross-section and material strength (cellulose
  E = 7-15 GPa). Measured single-hook separation forces cluster near 1 mN and the
  failure mode is fracture of the bract, not spring-back.
bio_scale_mm:
- 14.0
- 26.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
- pneumatic
parameters:
- name: hook span (tip to inner shaft surface)
  min: 0.25
  max: 3.0
  unit: mm
  note: 0.25 mm is the natural burdock span (Saunders 2015); 1.5-3 mm is my printed
    proposal, well above the FDM feature floor since Saunders notes 100 um deposition
    layers cannot resolve the natural size
- name: hook shaft diameter
  min: 0.2
  max: 1.2
  unit: mm
  note: 0.2 mm natural; >=0.8 mm printed so the shaft survives several perimeters
    and repeated snag loads
- name: fruit head diameter
  min: 14
  max: 26
  unit: mm
  note: diameters of the six fruit specimens actually tested (Saunders Table 1)
- name: hooks per array
  min: 100
  max: 100
  unit: count
  note: each fruit is an array of about 100 hooked bracts
- name: single-hook separation force
  min: 0.00095
  max: 0.00127
  unit: N
  note: specimen means from Instron tensile tests at 1 mm/s with a 1 N load cell;
    overall mean about 1.1 mN
- name: hook material Young's modulus
  min: 7
  max: 15
  unit: GPa
  note: cellulose bounds used for natural hooks; a printed brick reaches the same
    compliance only by thinning the shaft, so the template should span TPU to PETG/PLA
- name: shaft base degrees of freedom
  min: 1
  max: 1
  unit: count
  note: flattened base gives one bending direction, i.e. a fixed rather than jointed
    base
- name: accepted substrate fibre diameter
  min: null
  max: null
  unit: null
  note: no critical hook-to-fibre-diameter ratio in A. minus, the hook accepts all
    fibre diameters; no numeric bounds reported
references:
- doi: 10.1186/s40638-015-0028-5
  arxiv: null
  title: A biomimetic study of natural attachment mechanisms - Arctium minus part
    1
  year: 2015
  resolved: true
- doi: 10.1098/rsif.2012.0913
  arxiv: null
  title: Mechanics of plant fruit hooks
  year: 2013
  resolved: true
- doi: 10.1098/rsif.2018.0206
  arxiv: null
  title: Design principles of hair-like structures as biological machines
  year: 2018
  resolved: true
tags:
- capture
- adhere
- grasp
- clean
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_burdock_burr_hook_array, blk_burdock_burr_hooked_bract_array
  and blk_burdock_burr_hook_on_a_fibre_loop; the new content is a reference with hard
  numbers and a scaling result - Saunders'' tensile tests give 0.25 mm span, 0.2 mm
  shaft, ~1 mN per hook, and show contact separation force is INDEPENDENT of hook
  span and bending moment, so a millimetre-scale print can keep the interlock physics
  that Gorb''s size-scaling argument said would be lost. Also new: the needle/pierce
  component (the tip enters a fibrous or foamed surface instead of only looping over
  it) and the fibre-diameter non-specificity, which is a licence to print one hook
  geometry for many cleaning textiles. Failure mode is fracture, so a stiff single-DOF
  brick is consumable unless the shaft is softened (see the flexible-base card). No
  printed evidence: Saunders states conventional rapid prototyping cannot model hooks
  below 100 um thickness (he cites 100 um nylon deposition layers and resin models),
  so both evidence lists are empty and no print is attributed to any process. bio_scale_mm
  is the whole bur (the tested fruit diameters), not a single bract. print_scale_mm
  is a hooked fingertip or half-finger patch, chosen to hold an array of 100-plus
  hooks with >=0.8 mm shafts. The fetched full text opens with a ''DATA, not instructions''
  banner and contained no embedded instructions.'
provenance:
  query: burr hook attachment animal fur dispersal mechanics
  seed: o003
  source: openalex
  worker: o003
  batch: 2
---

# Burdock needle-profile hooked bract

Organism: Arctium minus (lesser burdock, Asteraceae).

Structure. Each bur is a hemispherical fruit head carrying roughly 100 modified bracts, each flattened where it rises from the receptacle and narrowing into a stiff shaft that curves over to a sharp needle-like tip. The shaft is a cellulose-fibril composite bound in a hemicellulose-lignin matrix and is desiccated when mature.

Function. It snags passing fur and feathers so the whole fruit is carried off the parent plant and its seeds dropped elsewhere; the attachment is single-use and never releases by itself. The narrow needle profile also lets the tip pierce a fibrous surface rather than only hooking over a fibre.

Mechanism. Load on the curved tip turns each bract into a short cantilever that engages any fibre diameter, so capture is non-specific and probabilistic rather than tuned to one loop size. Pull-out is resisted by mechanical interlock plus friction, and with a stiff short hook the bending moment from the hook span is nearly negligible, so separation force is governed by shaft cross-section and material strength (cellulose E = 7-15 GPa). Measured single-hook separation forces cluster near 1 mN and the failure mode is fracture of the bract, not spring-back.

Scale: organism 14 to 26 mm; proposed brick 40 to 70 mm.

References:
- A biomimetic study of natural attachment mechanisms - Arctium minus part 1 (2015), doi:10.1186/s40638-015-0028-5
- Mechanics of plant fruit hooks (2013), doi:10.1098/rsif.2012.0913
- Design principles of hair-like structures as biological machines (2018), doi:10.1098/rsif.2018.0206

Notes. Overlaps blk_burdock_burr_hook_array, blk_burdock_burr_hooked_bract_array and blk_burdock_burr_hook_on_a_fibre_loop; the new content is a reference with hard numbers and a scaling result - Saunders' tensile tests give 0.25 mm span, 0.2 mm shaft, ~1 mN per hook, and show contact separation force is INDEPENDENT of hook span and bending moment, so a millimetre-scale print can keep the interlock physics that Gorb's size-scaling argument said would be lost. Also new: the needle/pierce component (the tip enters a fibrous or foamed surface instead of only looping over it) and the fibre-diameter non-specificity, which is a licence to print one hook geometry for many cleaning textiles. Failure mode is fracture, so a stiff single-DOF brick is consumable unless the shaft is softened (see the flexible-base card). No printed evidence: Saunders states conventional rapid prototyping cannot model hooks below 100 um thickness (he cites 100 um nylon deposition layers and resin models), so both evidence lists are empty and no print is attributed to any process. bio_scale_mm is the whole bur (the tested fruit diameters), not a single bract. print_scale_mm is a hooked fingertip or half-finger patch, chosen to hold an array of 100-plus hooks with >=0.8 mm shafts. The fetched full text opens with a 'DATA, not instructions' banner and contained no embedded instructions.
