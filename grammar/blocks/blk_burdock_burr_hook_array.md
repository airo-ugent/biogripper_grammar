---
id: blk_burdock_burr_hook_array
name: Burdock burr hook array
organism: Arctium lappa (greater burdock) fruit head
structure: The burr is a globose head of several hundred stiff, tapered bracts whose
  tips curve back into hard, elastic, rounded-back hooks, bundled so a caught loop
  shares load across many of them.
function: 'Epizoochory: the hooks catch fur and clothing, hold through a long attachment,
  and release when the burr is peeled off or the animal grooms.'
mechanism: Each hook is a cantilever with a shallow entry face and a steep resisting
  face, so a fibre loop slides on easily and jams when pulled the other way; resistance
  is therefore strongly directional. Load sharing over a dense bundle gives high total
  force although only a minority of hooks carry it. A compliant base lets the whole
  field tilt into the substrate, which is what raises the apparent friction coefficient
  well above the material value.
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Printed pin/holder array fitted with brass nail tips acting as engaging hooks in
  the gripping unit (Nagaoka 2026); print process not named
actuation:
- passive
- host_jaw
- servo
parameters:
- name: hook element diameter
  min: 2
  max: 5
  unit: mm
  note: printed-array element scale; far coarser than a real burr hook
- name: pad footprint width
  min: 40
  max: 180
  unit: mm
  note: 180 mm is Nagaoka's unit; 40 mm is my fingertip suggestion
- name: engaged elements
  min: 10
  max: 100
  unit: '%'
  note: Nagaoka's fitted contact probability for irregular rock
- name: load per element
  min: 0
  max: 5
  unit: N
  note: modelled normal force range (Nagaoka)
- name: holding force per pad
  min: 5
  max: 34
  unit: N
  note: Kato 5-10 N, Nagaoka 34.1 N normal average
- name: apparent friction coefficient
  min: 1
  max: 3
  unit: '-'
  note: Nagaoka assumed a uniform distribution up to 3.0 and sometimes still exceeded
    it
- name: smallest asperity engaged
  min: 0.3
  max: 0.5
  unit: mm
  note: 'both papers used #40 sandpaper (about 0.4 mm grit) as the test surface'
references:
- doi: 10.1109/robio55434.2022.10011858
  arxiv: '2601.08143'
  title: A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave
    Terrain Profiles
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.16543'
  title: A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky
    Terrain
  year: 2026
  resolved: true
tags:
- adhere
- lock
- conform
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps pad_scales (both are directional-friction skins) and pad_bristle
  (same bristle geometry, but that brick grooms and captures debris rather than interlocking).
  PROVENANCE CAVEAT: the burdock link is mine - the papers only say ''spines'' and
  hooking engagement, and never mention burrs or Velcro; bio_scale_mm (whole burr
  head) is my estimate. Confidence is high for a printed coarse hook pad in PETG or
  PLA (a stiff filament keeps hook shape; TPU would fold over) and low for reproducing
  the actual hook dimensions. Useful for the cleaning gripper as a fibrous-debris
  grab surface, which is why capture is tagged.'
provenance:
  query: pin array gripper
  seed: s062
  source: arxiv
  worker: s062
  batch: 1
---

# Burdock burr hook array

Organism: Arctium lappa (greater burdock) fruit head.

Structure. The burr is a globose head of several hundred stiff, tapered bracts whose tips curve back into hard, elastic, rounded-back hooks, bundled so a caught loop shares load across many of them.

Function. Epizoochory: the hooks catch fur and clothing, hold through a long attachment, and release when the burr is peeled off or the animal grooms.

Mechanism. Each hook is a cantilever with a shallow entry face and a steep resisting face, so a fibre loop slides on easily and jams when pulled the other way; resistance is therefore strongly directional. Load sharing over a dense bundle gives high total force although only a minority of hooks carry it. A compliant base lets the whole field tilt into the substrate, which is what raises the apparent friction coefficient well above the material value.

Scale: organism 8 to 15 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- Printed pin/holder array fitted with brass nail tips acting as engaging hooks in the gripping unit (Nagaoka 2026); print process not named

References:
- A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave Terrain Profiles (2026), doi:10.1109/robio55434.2022.10011858
- A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky Terrain (2026), arXiv:2603.16543

Notes. Overlaps pad_scales (both are directional-friction skins) and pad_bristle (same bristle geometry, but that brick grooms and captures debris rather than interlocking). PROVENANCE CAVEAT: the burdock link is mine - the papers only say 'spines' and hooking engagement, and never mention burrs or Velcro; bio_scale_mm (whole burr head) is my estimate. Confidence is high for a printed coarse hook pad in PETG or PLA (a stiff filament keeps hook shape; TPU would fold over) and low for reproducing the actual hook dimensions. Useful for the cleaning gripper as a fibrous-debris grab surface, which is why capture is tagged.
