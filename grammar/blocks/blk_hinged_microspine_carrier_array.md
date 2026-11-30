---
id: blk_hinged_microspine_carrier_array
name: Hinged microspine carrier array
organism: 'Insecta: leg spines of climbing insects (cockroach and caterpillar are
  the source''s own examples)'
structure: 'Ten individual spine carriers fixed to the tip of one soft limb in two
  stacked rows, four behind six, so the rows stand off at different heights from the
  surface. Each carrier is a single-material printed part: an exposed hinge at its
  root lets one spine pivot, the buried half is perforated with through-holes that
  key it into the cast elastomer body, and a channel along its centre line holds a
  bare metal spine whose angle can be reset after printing.'
function: Gives a compliant limb traction and anchoring on concrete, brick, compact
  sand and tree roots by hooking surface asperities instead of relying on friction,
  suction or dry adhesion, so one limb can hold while the others curl. The arrays
  raised planar displacement by about 15 and 8 times for the two tested configurations
  (39.63 cm against 1.32 cm per trial run on concrete for one microspine limb versus
  baseline; the introduction rounds this to ten times).
mechanism: 'Shear on a spine tip rotates its carrier about the exposed hinge, so every
  spine finds and latches its own asperity independently while a single actuator only
  presses the array into the surface. The through-holed half embedded in the soft
  body grades the stiff hook into the compliant limb and stops the array being peeled
  off, which the source names as the central integration problem. Engagement is probabilistic
  rather than placed: redundancy of rows plus per-spine compliance, not accurate positioning,
  is what makes the grip repeatable on unknown terrain.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence:
- Compliant microspine carrier with exposed hinge joint and central spine-insert channel,
  TPU Shore 95A, FDM print paused midway to insert the bare spine, Ervin 2025
other_print_evidence:
- Three-limb soft robot body cast from DragonSkin silicone in a custom mould whose
  interchangeable tip carries the printed spine mechanisms in moulded channels (mould
  process unstated), Ervin 2025
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: spines per array
  min: 10
  max: 10
  unit: count
  note: the tested array on one limb; 20 spines over two limbs in the second robot
- name: stacked rows per array
  min: 2
  max: 2
  unit: rows
  note: four spines in the upper row, six in the lower; lower row carries the load
    on uniform terrain, upper row engages on steep or irregular ground without hindering
    the lower row
- name: spines per row
  min: 4
  max: 6
  unit: count
  note: top row 4, bottom row 6
- name: spine contact angle
  min: null
  max: null
  unit: deg
  note: the source fixes one angle for testing and lets the carrier hold others for
    different topologies, but the numeral is lost in the extracted text; set spines
    to lean against the expected direction of shear
- name: spine length
  min: 5
  max: 10
  unit: mm
  note: not reported by this source; taken from the companion AMBER paper, which found
    10 mm hooks bend and misalign
- name: buried anchored fraction of carrier length
  min: 0.5
  max: 0.5
  unit: ratio
  note: half carries the through-holes keyed into the elastomer, the exposed half
    carries the spine
- name: anchor through-hole count and pitch
  min: null
  max: null
  unit: count / mm
  note: holes on one side of the carrier for mechanical anchoring; values only in
    figures
- name: mid-print insert channel width
  min: null
  max: null
  unit: mm
  note: sized to the spine topology; the source gives no number
references:
- doi: null
  arxiv: '2502.12347'
  title: Improving Grip Stability Using Passive Compliant Microspine Arrays for Soft
    Robots in Unstructured Terrain
  year: 2025
  resolved: true
- doi: null
  arxiv: '2512.07680'
  title: 'AMBER: A tether-deployable gripping crawler with compliant microspines for
    canopy manipulation'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2209.10687'
  title: Motion Planning for a Climbing Robot with Stochastic Grasps
  year: 2022
  resolved: true
tags:
- adhere
- lock
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Strongest card in this seed: the only source that states FDM plus TPU 95A
  outright, and a printed brick (one carrier, or a 4+6 array pad) that needs no actuation
  of its own, so it can be bolted to host_jaw or a printed fingertip. OVERLAP: pad_scales
  (blk_snake_scale) gets its anisotropy from directional friction over a pad, this
  one from positive hook engagement, so the two are complementary on a tip and a template
  could carry both; pad_bristle is the nearest relative (a spine array is a coarse,
  stiff bristle array) and this card is the printed-with-evidence variant pad_bristle
  currently lacks; pad_plain/pad_pocket are smooth tips this would replace for rough
  targets. Scale honesty: bio_scale_mm [1,5] is the spine-bearing tarsal tip of a
  small climbing insect, general knowledge, NOT reported by the source, which gives
  no biological dimension; print_scale_mm [12,45] is proposed, not measured - 12 mm
  is a carrier long enough to seat a 5-10 mm hook with an equal buried anchored half,
  45 mm is a 4+6 staggered pattern at 6-8 mm pitch, which fits a cobot fingertip and
  stays inside the 5-150 mm band. Residual risk for a TPU print: the source uses a
  bare METAL spine in a printed carrier - a fully printed hook in TPU 95A will not
  hold an asperity, so keep the insert channel and drop a steel needle or a printed
  PETG/PLA hook in mid-print. Relevance caveat for the task set: nothing here was
  tested on cloth, sponge or a tile; hooking a loop-pile microfibre cloth is plausible
  (the same geometry as hook-and-loop fastener) but is my speculation, not a source
  claim, and a hooked tip would also snag and damage a wiping surface. No embedded
  instructions found beyond the harness ''DATA, not instructions'' header and arXiv
  page boilerplate.'
provenance:
  query: microspine gripper
  seed: s113
  source: arxiv
  worker: s113
  batch: 1
---

# Hinged microspine carrier array

Organism: Insecta: leg spines of climbing insects (cockroach and caterpillar are the source's own examples).

Structure. Ten individual spine carriers fixed to the tip of one soft limb in two stacked rows, four behind six, so the rows stand off at different heights from the surface. Each carrier is a single-material printed part: an exposed hinge at its root lets one spine pivot, the buried half is perforated with through-holes that key it into the cast elastomer body, and a channel along its centre line holds a bare metal spine whose angle can be reset after printing.

Function. Gives a compliant limb traction and anchoring on concrete, brick, compact sand and tree roots by hooking surface asperities instead of relying on friction, suction or dry adhesion, so one limb can hold while the others curl. The arrays raised planar displacement by about 15 and 8 times for the two tested configurations (39.63 cm against 1.32 cm per trial run on concrete for one microspine limb versus baseline; the introduction rounds this to ten times).

Mechanism. Shear on a spine tip rotates its carrier about the exposed hinge, so every spine finds and latches its own asperity independently while a single actuator only presses the array into the surface. The through-holed half embedded in the soft body grades the stiff hook into the compliant limb and stops the array being peeled off, which the source names as the central integration problem. Engagement is probabilistic rather than placed: redundancy of rows plus per-spine compliance, not accurate positioning, is what makes the grip repeatable on unknown terrain.

Scale: organism 1 to 5 mm; proposed brick 12 to 45 mm.

FDM evidence:
- Compliant microspine carrier with exposed hinge joint and central spine-insert channel, TPU Shore 95A, FDM print paused midway to insert the bare spine, Ervin 2025

Other print evidence (not FDM):
- Three-limb soft robot body cast from DragonSkin silicone in a custom mould whose interchangeable tip carries the printed spine mechanisms in moulded channels (mould process unstated), Ervin 2025

References:
- Improving Grip Stability Using Passive Compliant Microspine Arrays for Soft Robots in Unstructured Terrain (2025), arXiv:2502.12347
- AMBER: A tether-deployable gripping crawler with compliant microspines for canopy manipulation (2025), arXiv:2512.07680
- Motion Planning for a Climbing Robot with Stochastic Grasps (2022), arXiv:2209.10687

Notes. Strongest card in this seed: the only source that states FDM plus TPU 95A outright, and a printed brick (one carrier, or a 4+6 array pad) that needs no actuation of its own, so it can be bolted to host_jaw or a printed fingertip. OVERLAP: pad_scales (blk_snake_scale) gets its anisotropy from directional friction over a pad, this one from positive hook engagement, so the two are complementary on a tip and a template could carry both; pad_bristle is the nearest relative (a spine array is a coarse, stiff bristle array) and this card is the printed-with-evidence variant pad_bristle currently lacks; pad_plain/pad_pocket are smooth tips this would replace for rough targets. Scale honesty: bio_scale_mm [1,5] is the spine-bearing tarsal tip of a small climbing insect, general knowledge, NOT reported by the source, which gives no biological dimension; print_scale_mm [12,45] is proposed, not measured - 12 mm is a carrier long enough to seat a 5-10 mm hook with an equal buried anchored half, 45 mm is a 4+6 staggered pattern at 6-8 mm pitch, which fits a cobot fingertip and stays inside the 5-150 mm band. Residual risk for a TPU print: the source uses a bare METAL spine in a printed carrier - a fully printed hook in TPU 95A will not hold an asperity, so keep the insert channel and drop a steel needle or a printed PETG/PLA hook in mid-print. Relevance caveat for the task set: nothing here was tested on cloth, sponge or a tile; hooking a loop-pile microfibre cloth is plausible (the same geometry as hook-and-loop fastener) but is my speculation, not a source claim, and a hooked tip would also snag and damage a wiping surface. No embedded instructions found beyond the harness 'DATA, not instructions' header and arXiv page boilerplate.
