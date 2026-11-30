---
id: blk_angled_groove_swappable_bristle_comb
name: Angled-groove swappable bristle comb
organism: None reported (synthetic bristle-bot; the bristle sockets mimic a comb of
  setae keyed into a cuticular ridge)
structure: The underside of the base plate is moulded with protrusions and with straight
  grooves whose flanks are cut at an angle to the plate normal. The bristles form
  a separate printed comb that keys into one of those grooves.
function: 'It makes the bristle array a consumable, swappable module: one body is
  reconfigured between self-propelled and self-rotating gaits, and a worn or bent
  comb is replaced without reprinting the whole finger or robot.'
mechanism: Bristle orientation is a property of the socket, not of the bristle part,
  because the groove flanks set the tilt - so a plain comb can be dropped in at a
  chosen angle. The source uses three grooves but needs only the two outermost for
  efficient propulsion, which means the array can be built up or thinned down part-way,
  trading thrust for density. Attachment is by keying (plus a screw-and-notch fixing
  on the circular body), so the array is replaceable but the tilt is fixed at print
  time.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence:
- Bristle combs and grooved bases as separate FDM parts in PLA, printed together on
  one machine, Dmitriev et al. 2023 (arXiv 2305.13510)
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: groove flank angle from normal
  min: null
  max: null
  unit: deg
  note: sets bristle tilt; numeral absent from our extract
- name: grooves per base
  min: 3
  max: 3
  unit: count
  note: oval Type-II base; circular Type-I base uses straight grooves plus a rim groove
- name: grooves populated
  min: 2
  max: 3
  unit: count
  note: only the outermost two are needed for efficient translation
- name: comb engagement depth
  min: 1.5
  max: 4
  unit: mm
  note: PROPOSED; enough keyed length to survive vibration without a separate fastener
- name: base plate thickness
  min: 2
  max: 4
  unit: mm
  note: PROPOSED; source gives a plate thickness but the numeral is lost
- name: comb pitch
  min: null
  max: null
  unit: mm
  note: not reported legibly; governs bristle areal density
references:
- doi: 10.1109/access.2025.3640538
  arxiv: '2305.13510'
  title: 'Swarmodroid & AMPy: Reconfigurable Bristle-Bots and Software Package for
    Robotic Active Matter Studies'
  year: 2023
  resolved: true
tags:
- brush
- clean
- reach
confidence: 0.68
status: verified
restricted: false
notes: 'New principle for the library: the pad_bristle tip brick is currently a monolithic
  printed pad (it cites blk_cat_tongue_cavo_papillae_comb, blk_long_span_bridged_brush_tuft,
  blk_tapered_rooted_hair_bristle_array). This card proposes splitting it into socket
  plus replaceable comb, which is what makes a bristle fingertip maintainable and
  reconfigurable. Closest existing mechanisms are blk_tapered_rooted_hair_bristle_array
  (root geometry, not a serviceable joint) and blk_follicle_potted_sensing_bristle
  (bristle in a socket, sensory rather than drive). Same caveat as the other cards
  in this seed: no legible numbers, so min/max entries marked PROPOSED are template
  ranges I chose, and bio_scale_mm is a bracket for the bristle-bearing plate, not
  a source figure.'
provenance:
  query: printed bristles
  seed: t007
  source: arxiv
  worker: t007
  batch: 2
---

# Angled-groove swappable bristle comb

Organism: None reported (synthetic bristle-bot; the bristle sockets mimic a comb of setae keyed into a cuticular ridge).

Structure. The underside of the base plate is moulded with protrusions and with straight grooves whose flanks are cut at an angle to the plate normal. The bristles form a separate printed comb that keys into one of those grooves.

Function. It makes the bristle array a consumable, swappable module: one body is reconfigured between self-propelled and self-rotating gaits, and a worn or bent comb is replaced without reprinting the whole finger or robot.

Mechanism. Bristle orientation is a property of the socket, not of the bristle part, because the groove flanks set the tilt - so a plain comb can be dropped in at a chosen angle. The source uses three grooves but needs only the two outermost for efficient propulsion, which means the array can be built up or thinned down part-way, trading thrust for density. Attachment is by keying (plus a screw-and-notch fixing on the circular body), so the array is replaceable but the tilt is fixed at print time.

Scale: organism 10 to 40 mm; proposed brick 25 to 70 mm.

FDM evidence:
- Bristle combs and grooved bases as separate FDM parts in PLA, printed together on one machine, Dmitriev et al. 2023 (arXiv 2305.13510)

References:
- Swarmodroid & AMPy: Reconfigurable Bristle-Bots and Software Package for Robotic Active Matter Studies (2023), doi:10.1109/access.2025.3640538

Notes. New principle for the library: the pad_bristle tip brick is currently a monolithic printed pad (it cites blk_cat_tongue_cavo_papillae_comb, blk_long_span_bridged_brush_tuft, blk_tapered_rooted_hair_bristle_array). This card proposes splitting it into socket plus replaceable comb, which is what makes a bristle fingertip maintainable and reconfigurable. Closest existing mechanisms are blk_tapered_rooted_hair_bristle_array (root geometry, not a serviceable joint) and blk_follicle_potted_sensing_bristle (bristle in a socket, sensory rather than drive). Same caveat as the other cards in this seed: no legible numbers, so min/max entries marked PROPOSED are template ranges I chose, and bio_scale_mm is a bracket for the bristle-bearing plate, not a source figure.
