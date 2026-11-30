---
id: blk_pumping_lateral_grooved_bat_tongue
name: Pumping lateral grooved bat tongue
organism: 'Lonchophylla robusta and groove-tongued relatives (Lonchophyllinae: Lonchophylla,
  Lionycteris, Platalina, Xeronycteris)'
structure: An almost hairless tongue with a deep longitudinal canal running along
  each lateral side for its whole length. The canal edges are unconnected, so it stays
  a semi-open trough rather than a sealed tube, and a row of elongated triangular
  papillae springs from the ventral edge and lies loosely across the opening.
function: The bat submerges the tongue tip once and keeps it there for the whole visit
  while liquid rises continuously along the canals into the mouth. This beats lapping
  where a flower or feeder holds one deeper pool that can be fully submerged, and
  it works down to 50 mm of fluid depth.
mechanism: 'Peristaltic motion along the groove edges drives fluid mouthward and capillary
  rise in the narrow trough carries it, so the canal is pumped rather than sucked:
  an open channel cannot hold the pressure difference suction needs. The papillae
  row loosely bridges the two edges and limits backward leakage, acting as a soft
  one-way cover over an open channel.'
bio_scale_mm:
- 2.0
- 60.0
print_scale_mm:
- 35.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
- pneumatic
parameters:
- name: groove_depth_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: source reports canal edges up to 2 mm deep; smaller depths favour capillary
    rise
- name: groove_width_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed sweep tied to the reported depth; width sets capillary height versus
    flow resistance
- name: channel_length_mm
  min: 25
  max: 60
  unit: mm
  note: derived from the tongue scale of card 1; the canal runs the whole tongue length
- name: canal_pair_spacing_mm
  min: 4
  max: 10
  unit: mm
  note: 'proposed: the two canals lie on opposite lateral edges of a blade of finger-like
    width'
- name: cover_bristle_height_mm
  min: 1.5
  max: 3.0
  unit: mm
  note: proposed proxy for the triangular papillae that loosely cover the canal; must
    overhang without sealing
- name: cover_bristle_pitch_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; sparse enough to stay semi-open, dense enough to cut leakage
- name: submersion_depth_mm
  min: 10
  max: 50
  unit: mm
  note: fluid depths at which uptake was measured (Tschapka 2015); a proxy for how
    deep the printed tip can reach
- name: fluid_sugar_percent
  min: 4
  max: 30
  unit: '% m/m'
  note: nectar sugar range quoted by the source; pumping is favoured at the dilute,
    low-viscosity end
references:
- doi: 10.1126/sciadv.1500525
  arxiv: null
  title: Nectar uptake in bats using a pumping-tongue mechanism
  year: 2015
  resolved: true
- doi: 10.2988/0006-324x(2007)120[340:ansonb]2.0.co;2
  arxiv: null
  title: 'A new species of nectar-feeding bat, genus Lonchophylla, from western Colombia
    and western Ecuador (Mammalia: Chiroptera: Phyllostomidae)'
  year: 2007
  resolved: true
tags:
- wipe
- capture
- conform
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'Nothing printed by any source. No existing brick carries a fluid channel,
  so this is the most novel geometry of the batch: it sits between the wiping and
  media-handling classes (a fingertip that both wets a surface and returns liquid,
  or feeds cleaning fluid to a wipe face). Closest existing bricks are pad_plain (conforming
  pad) and pad_bristle (only for the covering bristle row). bio_scale_mm mixes two
  reported quantities on purpose: 2 mm is the measured canal depth, 60 mm is the derived
  whole-tongue length; the printed 35-90 mm is deliberately finger-length because
  a short tile cannot show a travelling squeeze. Confidence is capped because the
  geometry prints trivially while the pumping action needs an actuator: passive capillarity
  alone in a 1-2 mm open trough lifts only a few millimetres, so a peristaltic or
  squeezed backing (pneumatic/hydraulic chamber under the groove) is what actually
  moves fluid. Woodman 2007 is a taxonomic paper read only to confirm which genera
  belong to the groove-tongued clade; it contributes no functional or dimensional
  data (its tables are skull measurements).'
provenance:
  query: bat tongue hairs nectar feeding
  seed: s088
  source: openalex
  worker: s088
  batch: 1
---

# Pumping lateral grooved bat tongue

Organism: Lonchophylla robusta and groove-tongued relatives (Lonchophyllinae: Lonchophylla, Lionycteris, Platalina, Xeronycteris).

Structure. An almost hairless tongue with a deep longitudinal canal running along each lateral side for its whole length. The canal edges are unconnected, so it stays a semi-open trough rather than a sealed tube, and a row of elongated triangular papillae springs from the ventral edge and lies loosely across the opening.

Function. The bat submerges the tongue tip once and keeps it there for the whole visit while liquid rises continuously along the canals into the mouth. This beats lapping where a flower or feeder holds one deeper pool that can be fully submerged, and it works down to 50 mm of fluid depth.

Mechanism. Peristaltic motion along the groove edges drives fluid mouthward and capillary rise in the narrow trough carries it, so the canal is pumped rather than sucked: an open channel cannot hold the pressure difference suction needs. The papillae row loosely bridges the two edges and limits backward leakage, acting as a soft one-way cover over an open channel.

Scale: organism 2 to 60 mm; proposed brick 35 to 90 mm.

References:
- Nectar uptake in bats using a pumping-tongue mechanism (2015), doi:10.1126/sciadv.1500525
- A new species of nectar-feeding bat, genus Lonchophylla, from western Colombia and western Ecuador (Mammalia: Chiroptera: Phyllostomidae) (2007), doi:10.2988/0006-324x(2007)120[340:ansonb]2.0.co;2

Notes. Nothing printed by any source. No existing brick carries a fluid channel, so this is the most novel geometry of the batch: it sits between the wiping and media-handling classes (a fingertip that both wets a surface and returns liquid, or feeds cleaning fluid to a wipe face). Closest existing bricks are pad_plain (conforming pad) and pad_bristle (only for the covering bristle row). bio_scale_mm mixes two reported quantities on purpose: 2 mm is the measured canal depth, 60 mm is the derived whole-tongue length; the printed 35-90 mm is deliberately finger-length because a short tile cannot show a travelling squeeze. Confidence is capped because the geometry prints trivially while the pumping action needs an actuator: passive capillarity alone in a 1-2 mm open trough lifts only a few millimetres, so a peristaltic or squeezed backing (pneumatic/hydraulic chamber under the groove) is what actually moves fluid. Woodman 2007 is a taxonomic paper read only to confirm which genera belong to the groove-tongued clade; it contributes no functional or dimensional data (its tables are skull measurements).
