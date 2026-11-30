---
id: blk_chiton_valve_through_channels_with_rear
name: Chiton valve through-channels with rear cavity
organism: Acanthopleura granulata (West Indian fuzzy chiton, class Polyplacophora),
  the eight dorsal shell valves
structure: 'Each aragonitic valve is riddled with branching channels that run from
  the outer surface down to the mantle, and in eight genera some of them end at the
  surface in ocelli: a biconvex aragonite lens 33-55 um across sitting flush under
  a mineral cornea, suspended above a 45-70 um deep cavity that holds roughly 180
  sensory cells and is ringed with pigment.'
function: 'Photoreception and shell construction: the ocelli give the animal spatial
  cues about light and shadow while it is cemented flat to rock, and the same channel
  system carries sensory and secretory material between the mantle and the growing
  outer surface of a load-bearing plate. As an intertidal animal it must keep working
  alternating in air and in water.'
mechanism: 'Functional volumes are grown integral to a structural plate and sunk below
  its outer surface, so nothing protrudes to snag and the wear face stays continuous
  mineral. Inside the lens, large twinned grains plus 10-100 nm coherent twin boundaries
  keep the crystallographic axis aligned across the element, which suppresses the
  birefringence that polycrystalline mineral would otherwise scatter - a graded, orientation-controlled
  solid rather than a jointed assembly. The geometry that transfers is the packaging:
  an array of open through-channels in a stiff plate, each widening into a shallow
  cavity on the far side, with the working surface left flush.'
bio_scale_mm:
- 0.033
- 0.07
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: element_diameter_um
  min: 33
  max: 55
  unit: um
  note: measured lens diameter 33 +/- 7.5 um (max 41 um) against a literature average
    of 55 +/- 2.3 um; both from sections, so the true lens is at the upper end
- name: rear_cavity_depth_um
  min: 45
  max: 70
  unit: um
  note: depth of the rhabdom cavity beneath the lens
- name: receptor_count_per_cavity
  min: 180
  max: 180
  unit: cells
  note: roughly 180 sensory cells in one cavity; the printable analogue is one sensor
    or one wick per cavity
- name: valve_count
  min: 8
  max: 8
  unit: plates
  note: the dorsal shell is eight separate imbricated plates, so any printed shell
    can copy that segmentation directly
- name: printed_channel_diameter_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: my proposal, about 100x the biological element, kept above the reliable bridging
    limit of a 0.4 mm nozzle
- name: printed_channel_pitch_mm
  min: 4
  max: 10
  unit: mm
  note: my proposal; sparse enough to leave the plate load-bearing
- name: printed_cavity_depth_mm
  min: 3
  max: 8
  unit: mm
  note: my proposal for the recess behind the perforated face
- name: wet_dry_media_index
  min: 1.632
  max: 1.632
  unit: null
  note: aragonite refractive index used in the ray-trace model, with air and water
    as the two outside media; relevant only if a clear part is printed
references:
- doi: null
  arxiv: '2110.15199'
  title: 'Kaleidoscope Eyes: Microstructure and Optical Performance of Chiton Ocelli'
  year: 2021
  resolved: true
tags:
- scrape
- clean
- conform
- reach
confidence: 0.3
status: verified
restricted: false
notes: 'Overlaps blk_sensory_pores_through_an_armour_plate (Polyplacophora dorsal
  aragonitic valves), which the library has parked; this card is the same idea with
  Friedrich 2021''s numbers attached (33-55 um element, 45-70 um cavity, ~180 cells,
  pigment ring, eight valves) so the curator can decide once with data in hand. Honest
  scope limit: the biological function is optical and a TPU/PETG/PLA print will not
  reproduce it - the only transferable mechanism is the packaging, hard through-channels
  in a wear face opening into shallow rear cavities, which I propose for debris evacuation
  behind a scraper lip, a fluid wick to a wiping pad, or a flush sensor window in
  a fingertip shell, none of which the paper tests. The paper''s own headline is a
  negative result (aragonite birefringence does NOT let the lens image in both air
  and water, and the axis orientation varies randomly between lenses, alpha 21-82
  deg), so do not sell this as dual-medium optics. Main print risk is support removal
  and strength loss inside a perforated load-bearing shell; through-channels normal
  to the face print better than any orientation. No printing of any kind in this source
  (EBSD, TEM and ray tracing on embedded, ground and polished sections), so both evidence
  lists are empty.'
provenance:
  query: chiton
  seed: b041
  source: arxiv
  worker: b041
  batch: 3
---

# Chiton valve through-channels with rear cavity

Organism: Acanthopleura granulata (West Indian fuzzy chiton, class Polyplacophora), the eight dorsal shell valves.

Structure. Each aragonitic valve is riddled with branching channels that run from the outer surface down to the mantle, and in eight genera some of them end at the surface in ocelli: a biconvex aragonite lens 33-55 um across sitting flush under a mineral cornea, suspended above a 45-70 um deep cavity that holds roughly 180 sensory cells and is ringed with pigment.

Function. Photoreception and shell construction: the ocelli give the animal spatial cues about light and shadow while it is cemented flat to rock, and the same channel system carries sensory and secretory material between the mantle and the growing outer surface of a load-bearing plate. As an intertidal animal it must keep working alternating in air and in water.

Mechanism. Functional volumes are grown integral to a structural plate and sunk below its outer surface, so nothing protrudes to snag and the wear face stays continuous mineral. Inside the lens, large twinned grains plus 10-100 nm coherent twin boundaries keep the crystallographic axis aligned across the element, which suppresses the birefringence that polycrystalline mineral would otherwise scatter - a graded, orientation-controlled solid rather than a jointed assembly. The geometry that transfers is the packaging: an array of open through-channels in a stiff plate, each widening into a shallow cavity on the far side, with the working surface left flush.

Scale: organism 0.033 to 0.07 mm; proposed brick 20 to 70 mm.

References:
- Kaleidoscope Eyes: Microstructure and Optical Performance of Chiton Ocelli (2021), arXiv:2110.15199

Notes. Overlaps blk_sensory_pores_through_an_armour_plate (Polyplacophora dorsal aragonitic valves), which the library has parked; this card is the same idea with Friedrich 2021's numbers attached (33-55 um element, 45-70 um cavity, ~180 cells, pigment ring, eight valves) so the curator can decide once with data in hand. Honest scope limit: the biological function is optical and a TPU/PETG/PLA print will not reproduce it - the only transferable mechanism is the packaging, hard through-channels in a wear face opening into shallow rear cavities, which I propose for debris evacuation behind a scraper lip, a fluid wick to a wiping pad, or a flush sensor window in a fingertip shell, none of which the paper tests. The paper's own headline is a negative result (aragonite birefringence does NOT let the lens image in both air and water, and the axis orientation varies randomly between lenses, alpha 21-82 deg), so do not sell this as dual-medium optics. Main print risk is support removal and strength loss inside a perforated load-bearing shell; through-channels normal to the face print better than any orientation. No printing of any kind in this source (EBSD, TEM and ray tracing on embedded, ground and polished sections), so both evidence lists are empty.
