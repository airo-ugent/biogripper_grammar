---
id: blk_bat_fur_divaricate_hair_scales
name: Bat fur divaricate hair scales
organism: pollinating bats, both Old World fruit bats and New World microbats (Megachiroptera
  and Microchiroptera flower-feeders)
structure: The guard hairs of the coat carry scale-like outgrowths that spread out
  at an angle to the shaft (divaricate), whereas hairs of bats not associated with
  plants are comparatively smooth. The functional unit is a brush of barbed hairs
  leaning on one another, not a single hair.
function: The barbed coat collects and holds a heavy pollen load as the bat works
  through flowers. Some pollen is carried to the next flower, but most is groomed
  off the fur and eaten, and it is the bat's only reliable nitrogen source.
mechanism: Angled scales make a hooked, high-friction hair surface that intercepts
  dry particles and resists sliding them along the shaft, so the coat keeps its load
  near the surface instead of shedding it, and neighbouring hairs prop each other
  open to keep that volume available. The 1976 source documents collection plus subsequent
  grooming and ingestion; it does not measure capture angle, friction or particle
  size, so the directional-stripping half of this mechanism is inferred.
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hair_length_mm
  min: 4
  max: 15
  unit: mm
  note: proposed print sweep, not from source
- name: hair_pitch_mm
  min: 1.0
  max: 3.5
  unit: mm
  note: proposed; spacing that lets bristles prop each other without matting
- name: vane_angle_deg
  min: 25
  max: 70
  unit: deg
  note: proposed sweep for the angle at which the side vanes spread from the shaft;
    source is qualitative only
- name: vane_length_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: FDM-resolvable proxy; the real scales are far below filament-print resolution
- name: tile_size_mm
  min: 15
  max: 40
  unit: mm
  note: proposed pad footprint for one gripper fingertip
- name: counter_comb_pitch_mm
  min: 1.5
  max: 3.5
  unit: mm
  note: proposed tine pitch of the mating comb that strips the loaded brush (see the
    lemur sublingua card)
references:
- doi: 10.1002/jmor.1051480305
  arxiv: null
  title: Feeding adaptations in the hairs and tongues of nectar-feeding bats
  year: 1976
  resolved: true
tags:
- capture
- brush
- clean
confidence: 0.35
status: verified
restricted: false
notes: 'Abstract only - no full text was available for this 1976 paper, so it is a
  hypothesis-grade card and the weakest of the batch: no dimension, angle, hair length
  or particle size is reported anywhere in what I read, and both scale fields are
  my estimates (bio_scale_mm is the fur patch that carries the load, not one hair).
  Overlaps pad_scales (snake ventral scales, anisotropic friction) in that both are
  angled-friction textures, and pad_bristle in that both are bristle arrays for dry
  debris; what is new here is putting the barbs on the bristle itself rather than
  on a pad floor, which is the dry-particle capture analogue of the wetted mop. Confidence
  is low because the real micro-scales are sub-micron to a few microns and FDM cannot
  resolve them; only the coarse fletched-bristle surrogate is printable. Worth keeping
  only as a combined brush-plus-comb pair with the sublingua card.'
provenance:
  query: bat tongue hairs nectar feeding
  seed: s088
  source: openalex
  worker: s088
  batch: 1
---

# Bat fur divaricate hair scales

Organism: pollinating bats, both Old World fruit bats and New World microbats (Megachiroptera and Microchiroptera flower-feeders).

Structure. The guard hairs of the coat carry scale-like outgrowths that spread out at an angle to the shaft (divaricate), whereas hairs of bats not associated with plants are comparatively smooth. The functional unit is a brush of barbed hairs leaning on one another, not a single hair.

Function. The barbed coat collects and holds a heavy pollen load as the bat works through flowers. Some pollen is carried to the next flower, but most is groomed off the fur and eaten, and it is the bat's only reliable nitrogen source.

Mechanism. Angled scales make a hooked, high-friction hair surface that intercepts dry particles and resists sliding them along the shaft, so the coat keeps its load near the surface instead of shedding it, and neighbouring hairs prop each other open to keep that volume available. The 1976 source documents collection plus subsequent grooming and ingestion; it does not measure capture angle, friction or particle size, so the directional-stripping half of this mechanism is inferred.

Scale: organism 5 to 30 mm; proposed brick 15 to 40 mm.

References:
- Feeding adaptations in the hairs and tongues of nectar-feeding bats (1976), doi:10.1002/jmor.1051480305

Notes. Abstract only - no full text was available for this 1976 paper, so it is a hypothesis-grade card and the weakest of the batch: no dimension, angle, hair length or particle size is reported anywhere in what I read, and both scale fields are my estimates (bio_scale_mm is the fur patch that carries the load, not one hair). Overlaps pad_scales (snake ventral scales, anisotropic friction) in that both are angled-friction textures, and pad_bristle in that both are bristle arrays for dry debris; what is new here is putting the barbs on the bristle itself rather than on a pad floor, which is the dry-particle capture analogue of the wetted mop. Confidence is low because the real micro-scales are sub-micron to a few microns and FDM cannot resolve them; only the coarse fletched-bristle surrogate is printable. Worth keeping only as a combined brush-plus-comb pair with the sublingua card.
