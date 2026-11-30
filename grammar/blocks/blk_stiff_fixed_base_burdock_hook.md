---
id: blk_stiff_fixed_base_burdock_hook
name: Stiff fixed-base burdock hook
organism: Arctium minus (lesser burdock, Asteraceae); hooked involucre bract
structure: Each bract of the burr is flattened where it arises from the ovary cup,
  narrows into a shaft and curves over into one terminal hook, so a hook has a single
  degree of freedom and a fixed base. A mature bract is a desiccated fibre composite
  - cellulose fibrils in a hemicellulose-lignin matrix - with no gland or secretion
  anywhere in it.
function: 'It catches on fur and feathers so the whole fruit is carried off the parent
  plant and dropped elsewhere (epizoochory), and while the seeds are still immature
  the same stiff hooks make the green fruit hard to strip off the stem. The engagement
  is spent on one use: the bract is not built to be released and reclosed.'
mechanism: The needle-like tip pierces a fibre mass and the hook then takes a fibre
  across its span, so pull-out needs the fibre or the hook to fail; tensile tests
  against a silk-thread loop ended in fracture of the bract in the mode expected of
  a bio-composite. Per-hook separation force was 0.6-1.4 mN (specimen means about
  1.0-1.3 mN) and did not track hook span or burr diameter over heads of 14-26 mm,
  which the author reads as a small-size scaling effect that removes the bending moment
  a larger hook would feel. The practical consequence for a printed copy is that scaling
  a hook up by three orders of magnitude puts the lever arm back into the design,
  so the shaft must thicken faster than the span.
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
- host_jaw
parameters:
- name: hook span (outer tip to inner shaft face)
  min: 1.2
  max: 3.0
  unit: mm
  note: burdock span ~0.25 mm; scaled up so a 0.4 mm nozzle can draw it and a cloth
    loop or foam cell can enter
- name: hook shaft diameter
  min: 0.6
  max: 1.2
  unit: mm
  note: burdock shaft ~0.20 mm
- name: span to shaft ratio
  min: 1.0
  max: 1.4
  unit: '-'
  note: burdock is 250/200 um = 1.25; keep the ratio, not the absolute size
- name: hook pitch in the field
  min: 2.0
  max: 6.0
  unit: mm
  note: burdock packs ~100 hooks on a 14-26 mm head, i.e. far coarser than any printer
    limit
- name: per-hook separation force (biological reference)
  min: 0.0006
  max: 0.0014
  unit: N
  note: Instron, 1 N load cell, 1 mm/s, silk-thread loop, dry bracts (Saunders 2015
    table 1)
- name: shaft Young's modulus (biological reference)
  min: 7000
  max: 15000
  unit: MPa
  note: cellulose range used by the author; a TPU hook is orders of magnitude softer,
    so wall thickness and hook height must carry the load instead
references:
- doi: 10.1186/s40638-015-0028-5
  arxiv: null
  title: A biomimetic study of natural attachment mechanisms—Arctium minus part 1
  year: 2015
  resolved: true
tags:
- adhere
- capture
- lock
- wipe
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: repeats the geometry of blk_burdock_needle_profile_hooked_bract,
  blk_burdock_burr_hook_on_a_fibre_loop and blk_burdock_burr_hooked_bract_array. It
  earns its place on numbers none of those carry from this source: 250 um span / 200
  um shaft, 0.6-1.4 mN per hook, the null result against span and head diameter, and
  the dry-composite fracture mode. NO PRINT EVIDENCE at all in the texts read - the
  author only predicts that extrusion-type layered prototyping (nylon, 100 um per
  layer, ''about half the burdock shaft thickness'') cannot reach the biological scale,
  which is an argument for scaling the hook up, not a print. bio_scale_mm is the hook''s
  own reported pair (shaft diameter, span); the source gives no bract length, and
  the whole-head scale is on the burr-dome card. print_scale_mm is the hook-face tile;
  individual hook size is in parameters. Source disputes Gorb''s lever-arm conclusion,
  so the span-independence claim is single-author and contested. No embedded instructions
  in the fetched text.'
provenance:
  query: Arctium burr hook
  seed: ro006
  source: openalex
  worker: ro006
  batch: 3
---

# Stiff fixed-base burdock hook

Organism: Arctium minus (lesser burdock, Asteraceae); hooked involucre bract.

Structure. Each bract of the burr is flattened where it arises from the ovary cup, narrows into a shaft and curves over into one terminal hook, so a hook has a single degree of freedom and a fixed base. A mature bract is a desiccated fibre composite - cellulose fibrils in a hemicellulose-lignin matrix - with no gland or secretion anywhere in it.

Function. It catches on fur and feathers so the whole fruit is carried off the parent plant and dropped elsewhere (epizoochory), and while the seeds are still immature the same stiff hooks make the green fruit hard to strip off the stem. The engagement is spent on one use: the bract is not built to be released and reclosed.

Mechanism. The needle-like tip pierces a fibre mass and the hook then takes a fibre across its span, so pull-out needs the fibre or the hook to fail; tensile tests against a silk-thread loop ended in fracture of the bract in the mode expected of a bio-composite. Per-hook separation force was 0.6-1.4 mN (specimen means about 1.0-1.3 mN) and did not track hook span or burr diameter over heads of 14-26 mm, which the author reads as a small-size scaling effect that removes the bending moment a larger hook would feel. The practical consequence for a printed copy is that scaling a hook up by three orders of magnitude puts the lever arm back into the design, so the shaft must thicken faster than the span.

Scale: organism 0.2 to 0.25 mm; proposed brick 20 to 60 mm.

References:
- A biomimetic study of natural attachment mechanisms—Arctium minus part 1 (2015), doi:10.1186/s40638-015-0028-5

Notes. Overlap: repeats the geometry of blk_burdock_needle_profile_hooked_bract, blk_burdock_burr_hook_on_a_fibre_loop and blk_burdock_burr_hooked_bract_array. It earns its place on numbers none of those carry from this source: 250 um span / 200 um shaft, 0.6-1.4 mN per hook, the null result against span and head diameter, and the dry-composite fracture mode. NO PRINT EVIDENCE at all in the texts read - the author only predicts that extrusion-type layered prototyping (nylon, 100 um per layer, 'about half the burdock shaft thickness') cannot reach the biological scale, which is an argument for scaling the hook up, not a print. bio_scale_mm is the hook's own reported pair (shaft diameter, span); the source gives no bract length, and the whole-head scale is on the burr-dome card. print_scale_mm is the hook-face tile; individual hook size is in parameters. Source disputes Gorb's lever-arm conclusion, so the span-independence claim is single-author and contested. No embedded instructions in the fetched text.
