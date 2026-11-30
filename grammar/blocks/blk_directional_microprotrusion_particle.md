---
id: blk_directional_microprotrusion_particle
name: Directional microprotrusion particle pump
organism: Pachnoda marginata (Congo rose chafer)
structure: 'The internal bearing surfaces of the same joint carry fields of sharp,
  flat, densely packed microprotrusions whose tips are all co-oriented: 3 to 7 µm
  long spikes on a 150 to 200 µm band (''grater'') around the femoral condyle spaced
  3 to 4 µm or closer, 2 to 4 µm spikes on the tibial condyle, and 2 to 20 µm spikes
  along the bottom of the semilunar tibial groove whose tips point toward an ''outflow
  canal'' that runs apically and carries lubricant.'
function: An internal cleaning system that gets rid of the grit which does get past
  the external brush and seal, so microparticles do not grind between the contacting
  surfaces of a joint working in soil.
mechanism: Sliding of the joint during each articulation loads the protrusions against
  a single direction, and a particle resting on the tips is stepped along the array
  toward the canal, where pieces of debris were found bogged down in the lubricant
  after 1500 opening and closing cycles. Movement from the entry point inward is sequential,
  and as in the pad the spikes reduce the contact area available to a particle, so
  it stays mobile instead of adhering.
bio_scale_mm:
- 0.002
- 0.02
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook_pitch_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: bio spacing 0.003 to 0.004 mm or less; printed at one nozzle width
- name: hook_height_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: bio protrusion length 0.002 to 0.020 mm
- name: tip_orientation_deg
  min: 30
  max: 70
  unit: deg
  note: not measured by source; bracket for a transport ratchet
- name: band_length_mm
  min: 10
  max: 30
  unit: mm
  note: bio grater band 0.150 to 0.200 mm
- name: drain_groove_width_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: bio outflow canal width not reported
- name: spacing_to_height_ratio
  min: 1.0
  max: 3.0
  unit: ratio
  note: bio spacing at least the protrusion length on the tibial condyle, under half
    its length on the grater
references:
- doi: 10.1038/s42003-022-03924-6
  arxiv: null
  title: 'Smart joints: auto-cleaning mechanism in the legs of beetles'
  year: 2022
  resolved: true
tags:
- clean
- capture
- scrape
- brush
confidence: 0.4
status: verified
restricted: false
notes: 'Third subsystem of the beetle joint and the only one that is a transport mechanism
  rather than a brush: an anisotropic spike field plus an exit channel. Brick use:
  a printed comb lining a joint cavity or a finger groove that walks captured debris
  to a sump or an opening so the brick does not have to be cleaned by hand, which
  also suits the I1 to I4 brush station. Overlaps blk_snake_scale / pad_scales on
  anisotropic friction from tilted free edges; difference is that here the anisotropy
  moves particles instead of generating grip, and it is drained. Low confidence because
  the 2 to 20 µm spikes are two orders below FDM resolution: the printed brick keeps
  only directionality at 0.4 to 1.5 mm pitch, which should move fibres and crumbs
  but not fine dust, and the sequential transport was shown only by micro-CT positions
  of particles in the canal, not by a measured transport rate. No printed version
  in the source.'
provenance:
  query: fly leg grooming setae particle removal
  seed: s086
  source: s2
  worker: s086
  batch: 1
---

# Directional microprotrusion particle pump

Organism: Pachnoda marginata (Congo rose chafer).

Structure. The internal bearing surfaces of the same joint carry fields of sharp, flat, densely packed microprotrusions whose tips are all co-oriented: 3 to 7 µm long spikes on a 150 to 200 µm band ('grater') around the femoral condyle spaced 3 to 4 µm or closer, 2 to 4 µm spikes on the tibial condyle, and 2 to 20 µm spikes along the bottom of the semilunar tibial groove whose tips point toward an 'outflow canal' that runs apically and carries lubricant.

Function. An internal cleaning system that gets rid of the grit which does get past the external brush and seal, so microparticles do not grind between the contacting surfaces of a joint working in soil.

Mechanism. Sliding of the joint during each articulation loads the protrusions against a single direction, and a particle resting on the tips is stepped along the array toward the canal, where pieces of debris were found bogged down in the lubricant after 1500 opening and closing cycles. Movement from the entry point inward is sequential, and as in the pad the spikes reduce the contact area available to a particle, so it stays mobile instead of adhering.

Scale: organism 0.002 to 0.02 mm; proposed brick 15 to 50 mm.

References:
- Smart joints: auto-cleaning mechanism in the legs of beetles (2022), doi:10.1038/s42003-022-03924-6

Notes. Third subsystem of the beetle joint and the only one that is a transport mechanism rather than a brush: an anisotropic spike field plus an exit channel. Brick use: a printed comb lining a joint cavity or a finger groove that walks captured debris to a sump or an opening so the brick does not have to be cleaned by hand, which also suits the I1 to I4 brush station. Overlaps blk_snake_scale / pad_scales on anisotropic friction from tilted free edges; difference is that here the anisotropy moves particles instead of generating grip, and it is drained. Low confidence because the 2 to 20 µm spikes are two orders below FDM resolution: the printed brick keeps only directionality at 0.4 to 1.5 mm pitch, which should move fibres and crumbs but not fine dust, and the sequential transport was shown only by micro-CT positions of particles in the canal, not by a measured transport rate. No printed version in the source.
