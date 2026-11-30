---
id: blk_filter_versus_graze_bill_margin_trade
name: Filter-versus-graze bill margin trade-off
organism: 'Anseriformes: dabbling and filtering ducks (Anatidae filter-feeding type)
  versus geese, swans and other grazing anatids with narrow bills'
structure: 'One family, two incompatible margin designs: a broad flattened bill whose
  edges carry a fine porous lamellar comb, and a narrow bill with a steep tough edge
  and proportionally larger muscle-attachment bone surface behind it.'
function: Duck-type bills filter small particles from water far better than they graze;
  goose and swan-type bills crop and pull vegetation far better than they filter,
  and few if any species do both well.
mechanism: The sieving type needs a wide chamber and a bristle wall to pass fluid;
  the grazing type needs a small contact area to concentrate load and a stiff narrow
  edge to cut and hold vegetation, and one margin cannot be simultaneously broad-and-porous
  and narrow-and-stiff. Jaw-muscle size scales with bill size rather than with feeding
  mode, so the two designs are separated by edge geometry and not by available force.
  For a gripper this argues for one finger carrying two swappable margin inserts rather
  than one compromise edge.
bio_scale_mm:
- 30.0
- 130.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- servo
parameters:
- name: margin contact width, grazer type
  min: 1
  max: 4
  unit: mm
  note: Proposed narrow load-concentrating land; direction from Pecsics 2017's narrower-billed
    grazers
- name: margin contact width, siever type
  min: 8
  max: 30
  unit: mm
  note: Proposed broad bristle-bearing face; no source reports raw widths, only size-corrected
    PCs
- name: comb fraction of the margin length
  min: 0.4
  max: 1.0
  unit: fraction
  note: 'Proposed: siever inserts carry lamellae over most of the edge, grazer inserts
    over little or none'
- name: edge radius of the hard land
  min: 0.4
  max: 2.5
  unit: mm
  note: Proposed; at the FDM wall-resolution limit below 0.4 mm
- name: insert material stiffness, both types
  min: 60
  max: 95
  unit: Shore A / Shore D equivalent
  note: Proposed TPU for the siever face and PETG or hard TPU for the scraping land;
    sources give no printed material
- name: insert swap repeatability, joint clearance
  min: 0.15
  max: 0.35
  unit: mm
  note: Proposed FDM snap-fit allowance so the two margins share one finger body
references:
- doi: 10.1515/orhu-2017-0004
  arxiv: null
  title: The cranial morphometrics of the wildfowl (Anatidae)
  year: 2017
  resolved: true
- doi: 10.1371/journal.pone.0278737
  arxiv: null
  title: 'A new Paleogene fossil and a new dataset for waterfowl (Aves: Anseriformes)
    clarify phylogeny, ecological evolution, and avian evolution at the K-Pg Boundary'
  year: 2024
  resolved: true
- doi: 10.1242/jeb.245171
  arxiv: null
  title: Biomechanics illuminates form-function relationships in bird bills
  year: 2023
  resolved: true
tags:
- scrape
- wipe
- clean
- capture
- brush
confidence: 0.72
status: verified
restricted: false
notes: 'This is a grounding card for a template FAMILY rather than a single part:
  the same finger body carries either a broad porous comb face or a narrow hard scraping
  land, and the biological evidence says the two cannot be merged into one edge without
  losing both. OVERLAP: blk_discrete_bill_length_reach_ladder already varies bill
  length, and blk_duck_bill_lamellae_sieve_comb covers the sieving member; the grazing
  member and the incompatibility statement appear to be new, as does the point that
  force scales with size and not with mode (so an insert change needs no re-tuned
  actuator). Krishnan 2023''s review is cited for the general claim that bill material
  properties and geometry set performance and impose trade-offs; its abstract names
  no anatid detail, so I use it as framing only. Musser and Clarke 2024 supports the
  narrow, herbivorous goose-type bill being a repeated evolutionary transition from
  a broad lamellate filter type, which is why the two are treated as alternatives
  rather than a spectrum. Servo in actuation is only for the swap/clamp of the insert
  on the robot side. bio_scale_mm is my estimate spanning small teal to swan-scale
  bills; every numeric parameter is a proposed template range because no hit gives
  raw bill dimensions in millimetres. No printed evidence in this seed.'
provenance:
  query: anatid bill lamellae
  seed: rz007
  source: openalex
  worker: rz007
  batch: 3
---

# Filter-versus-graze bill margin trade-off

Organism: Anseriformes: dabbling and filtering ducks (Anatidae filter-feeding type) versus geese, swans and other grazing anatids with narrow bills.

Structure. One family, two incompatible margin designs: a broad flattened bill whose edges carry a fine porous lamellar comb, and a narrow bill with a steep tough edge and proportionally larger muscle-attachment bone surface behind it.

Function. Duck-type bills filter small particles from water far better than they graze; goose and swan-type bills crop and pull vegetation far better than they filter, and few if any species do both well.

Mechanism. The sieving type needs a wide chamber and a bristle wall to pass fluid; the grazing type needs a small contact area to concentrate load and a stiff narrow edge to cut and hold vegetation, and one margin cannot be simultaneously broad-and-porous and narrow-and-stiff. Jaw-muscle size scales with bill size rather than with feeding mode, so the two designs are separated by edge geometry and not by available force. For a gripper this argues for one finger carrying two swappable margin inserts rather than one compromise edge.

Scale: organism 30 to 130 mm; proposed brick 40 to 90 mm.

References:
- The cranial morphometrics of the wildfowl (Anatidae) (2017), doi:10.1515/orhu-2017-0004
- A new Paleogene fossil and a new dataset for waterfowl (Aves: Anseriformes) clarify phylogeny, ecological evolution, and avian evolution at the K-Pg Boundary (2024), doi:10.1371/journal.pone.0278737
- Biomechanics illuminates form-function relationships in bird bills (2023), doi:10.1242/jeb.245171

Notes. This is a grounding card for a template FAMILY rather than a single part: the same finger body carries either a broad porous comb face or a narrow hard scraping land, and the biological evidence says the two cannot be merged into one edge without losing both. OVERLAP: blk_discrete_bill_length_reach_ladder already varies bill length, and blk_duck_bill_lamellae_sieve_comb covers the sieving member; the grazing member and the incompatibility statement appear to be new, as does the point that force scales with size and not with mode (so an insert change needs no re-tuned actuator). Krishnan 2023's review is cited for the general claim that bill material properties and geometry set performance and impose trade-offs; its abstract names no anatid detail, so I use it as framing only. Musser and Clarke 2024 supports the narrow, herbivorous goose-type bill being a repeated evolutionary transition from a broad lamellate filter type, which is why the two are treated as alternatives rather than a spectrum. Servo in actuation is only for the swap/clamp of the insert on the robot side. bio_scale_mm is my estimate spanning small teal to swan-scale bills; every numeric parameter is a proposed template range because no hit gives raw bill dimensions in millimetres. No printed evidence in this seed.
