---
id: blk_burr_head_hook_hemisphere
name: Burr head hook hemisphere
organism: Arctium minus and Arctium lappa (burdock) fruit head / involucre
structure: The dispersal unit is not a hook but a closed cup of about a hundred hooked
  bracts around the ovary and seeds, 14 to 26 mm across in the tested samples, bracts
  standing out over its surface in every direction. Each bract is rigid and single-hinged,
  so the head as a whole is a stiff shell carrying an omni-directional hook field.
function: A burr thrown against a moving animal catches whatever way it arrives, because
  some bract somewhere presents its hook in the right direction against the coat.
  The head also carries the seeds and shields them until it detaches.
mechanism: 'Engagement is probabilistic: the hooks cannot conform or steer, so only
  a subset of the ~100 hooks is loaded at once and the whole-head holding force is
  that engaged fraction times roughly 1 mN per hook, plus friction between bract shafts
  and the fibre mass. The array, not the individual hook, is what makes the design
  robust to substrate geometry and approach direction. A printed version takes the
  same shortcut - hook fields tiled over small curved domes on a compliant backing,
  so approach direction stops mattering while each hook stays stiff and simple.'
bio_scale_mm:
- 14.0
- 26.0
print_scale_mm:
- 8.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: dome (burr-head) diameter
  min: 8
  max: 25
  unit: mm
  note: burdock heads measured 14, 15, 23, 23.5, 25, 26 mm; print domes at the low
    end and cluster several on one pad
- name: hooks per head
  min: 60
  max: 200
  unit: count
  note: burdock ~100 hooked bracts per fruit as reported
- name: hook density on projected area
  min: 0.19
  max: 0.65
  unit: hooks/mm^2
  note: computed as ~100 bracts over the projected disc of a 14-26 mm head; true surface
    density is about half this since a hemisphere has twice its projected area
- name: whole-head holding force if all hooks engaged
  min: 0.09
  max: 0.13
  unit: N
  note: arithmetic from ~100 hooks x 0.9-1.3 mN; in reality far fewer hooks engage
    at once
- name: backing compliance between domes
  min: null
  max: null
  unit: mm
  note: not reported; the natural head is stiff and relies on the animal coat to conform,
    so a printed TPU web between domes is my addition, not the source's
references:
- doi: 10.1186/s40638-015-0028-5
  arxiv: null
  title: A biomimetic study of natural attachment mechanisms—Arctium minus part 1
  year: 2015
  resolved: true
tags:
- capture
- adhere
- grasp
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: same mechanism family as blk_burdock_burr_hook_array and blk_density_governed_hook_array_engagement
  (that one replicates the Arctium array in superelastic NiTi micro-wire). What is
  new here is the head-scale arithmetic from this source - 14-26 mm heads, ~100 bracts
  each, hence ~0.2-0.65 hooks/mm^2 and a whole-head force ceiling of only about 0.1
  N - which says a burr-style field is a light-carry mechanism, fine for holding a
  cloth edge or a foam pad, not for dragging a wet sponge. Doubt: the omni-directional
  reading comes from the author''s description of the head as a cup of bracts plus
  the specimen photographs; the source measures single hooked bracts, never a whole
  head in attachment, so the array force is my calculation from its numbers and not
  a tested result.'
provenance:
  query: Arctium burr hook
  seed: ro006
  source: openalex
  worker: ro006
  batch: 3
---

# Burr head hook hemisphere

Organism: Arctium minus and Arctium lappa (burdock) fruit head / involucre.

Structure. The dispersal unit is not a hook but a closed cup of about a hundred hooked bracts around the ovary and seeds, 14 to 26 mm across in the tested samples, bracts standing out over its surface in every direction. Each bract is rigid and single-hinged, so the head as a whole is a stiff shell carrying an omni-directional hook field.

Function. A burr thrown against a moving animal catches whatever way it arrives, because some bract somewhere presents its hook in the right direction against the coat. The head also carries the seeds and shields them until it detaches.

Mechanism. Engagement is probabilistic: the hooks cannot conform or steer, so only a subset of the ~100 hooks is loaded at once and the whole-head holding force is that engaged fraction times roughly 1 mN per hook, plus friction between bract shafts and the fibre mass. The array, not the individual hook, is what makes the design robust to substrate geometry and approach direction. A printed version takes the same shortcut - hook fields tiled over small curved domes on a compliant backing, so approach direction stops mattering while each hook stays stiff and simple.

Scale: organism 14 to 26 mm; proposed brick 8 to 25 mm.

References:
- A biomimetic study of natural attachment mechanisms—Arctium minus part 1 (2015), doi:10.1186/s40638-015-0028-5

Notes. Overlap: same mechanism family as blk_burdock_burr_hook_array and blk_density_governed_hook_array_engagement (that one replicates the Arctium array in superelastic NiTi micro-wire). What is new here is the head-scale arithmetic from this source - 14-26 mm heads, ~100 bracts each, hence ~0.2-0.65 hooks/mm^2 and a whole-head force ceiling of only about 0.1 N - which says a burr-style field is a light-carry mechanism, fine for holding a cloth edge or a foam pad, not for dragging a wet sponge. Doubt: the omni-directional reading comes from the author's description of the head as a cup of bracts plus the specimen photographs; the source measures single hooked bracts, never a whole head in attachment, so the array force is my calculation from its numbers and not a tested result.
