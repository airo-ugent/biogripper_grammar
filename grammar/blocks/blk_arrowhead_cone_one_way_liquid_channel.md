---
id: blk_arrowhead_cone_one_way_liquid_channel
name: Arrowhead cone one-way liquid channel
organism: Nepenthes alata (tropical pitcher plant), peristome cavities redrawn as
  arrowhead cones
structure: 'A row of arrowhead-shaped lanes: a long shallow main cone that widens
  along the flow direction (1.5 mm of an 1.8 mm unit, wall tilt 10 deg) closed by
  a short reverse taper (0.3 mm, 41 deg) acting as a buffer, the channel 1.8 mm long
  overall and 0.8 mm high with a flat bottom.'
function: In the plant the equivalent flat-bottomed conical cavities generate the
  oriented capillarity that delivers liquid up the peristome and floods the trap.
  In the printed version the same geometry moves water along a lane with no external
  energy supply, and a Y-type mixer built from it mixed about five times better than
  a typical Y-channel.
mechanism: While the front crosses the widening main cone the meniscus stays concave
  and its Laplace pressure falls, pulling liquid forward. At the flat junction the
  wall tilting angle plus the advancing contact angle exceeds 90 deg, so the surface
  flips from concave to convex and the contact line pins, arresting backflow; the
  rear taper recovers the flow so the next arrowhead restarts with its speed kept.
  Forward transport measured at 23 mm/s with a transport-length to channel-width ratio
  of about 40, matched by a two-phase level-set simulation.
bio_scale_mm:
- 0.05
- 0.36
print_scale_mm:
- 25.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Arrowhead microstructure array made by photocuring 3D printing (3D Systems ProJet
  3510, 32 um layer thickness, 0.025 mm minimum feature size), lanes then made superhydrophilic
  by Ar:O2 plasma at 6:1 gas ratio, 0.1 L/min, 20 min, Liang 2019
actuation:
- passive
- host_jaw
parameters:
- name: arrowhead_unit_length_mm
  min: 1.8
  max: 4.0
  unit: mm
  note: printed unit 1.8 mm; scale up directly for a 0.4 mm nozzle
- name: main_cone_length_mm
  min: 1.5
  max: 3.3
  unit: mm
  note: 0.83 of the unit length in the printed array
- name: buffer_cone_length_mm
  min: 0.3
  max: 0.7
  unit: mm
  note: transition zone that reduces energy loss between units
- name: main_cone_tilt_deg
  min: 10
  max: 30
  unit: deg
  note: alpha as printed was 10 deg; the widening drives the forward Laplace gradient
- name: buffer_cone_tilt_deg
  min: 41
  max: 60
  unit: deg
  note: beta as printed was 41 deg
- name: channel_height_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: microstructure height 0.8 mm in the print
- name: pinning_rule_deg
  min: 90
  max: 90
  unit: deg
  note: backflow stops only where wall tilt plus advancing contact angle exceeds 90
    deg; below that the lane is two-way. Channel width is symbol w in the model with
    no numeric value in the text window I read, only L/R of about 40, so propose 0.5
    to 2.0 mm
references:
- doi: 10.3390/ma12071043
  arxiv: null
  title: Continuous Directional Water Delivery on the 3D-Printed Arrowhead Microstructure
    Array
  year: 2019
  resolved: true
- doi: 10.1038/s41378-023-00573-5
  arxiv: null
  title: Temperature-responsive peristome-structured smart surface for the unidirectional
    controllable motion of large droplets
  year: 2023
  resolved: true
tags:
- clean
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Values the source reports: transport speed 23 mm/s; ratio of transport length
  to channel width up to about 40; unit length 1.8 mm with main cone 1.5 mm and second
  cone 0.3 mm; microstructure height 0.8 mm; alpha 10 deg and beta 41 deg; printer
  layer thickness 32 um with 0.025 mm minimum feature; plasma Ar:O2 6:1 at 0.1 L/min
  for 20 min; Y-mixer about 5x a typical Y-channel; the cited gradient-surface-tension
  routes reach about 80 mm/s but over short distances. The post-treatment contact
  angle was cut off in the 20k-character text window, so it is not quoted. Geometry
  scales up cleanly to FDM (units of 2 to 4 mm, walls of 0.4 to 0.8 mm), which is
  why confidence is higher than the 120 to 360 um pocket card; the loss term is that
  Laplace driving falls as the channel widens, so at mm scale expect slow film drainage
  unless the lane is tilted or squeezed by the host jaw, and the pinning condition
  then depends on a wet surface, not a dry one. Process is photocuring, not filament,
  so fdm_evidence is empty. Use as a one-way swill lane inside a squeegee or wiper
  insert; print scale 25 to 50 mm chosen as a jaw-width insert carrying several parallel
  lanes. Overlap: pad_tread''s hexagon-channel and layer-ridge faces are dry-friction
  ridges making no transport claim, so this is the liquid-valve counterpart and the
  library has no one-way channel brick. Not a snap mechanism.'
provenance:
  query: pitcher plant peristome 3D printed
  seed: c008
  source: openalex
  worker: c008
  batch: 4
---

# Arrowhead cone one-way liquid channel

Organism: Nepenthes alata (tropical pitcher plant), peristome cavities redrawn as arrowhead cones.

Structure. A row of arrowhead-shaped lanes: a long shallow main cone that widens along the flow direction (1.5 mm of an 1.8 mm unit, wall tilt 10 deg) closed by a short reverse taper (0.3 mm, 41 deg) acting as a buffer, the channel 1.8 mm long overall and 0.8 mm high with a flat bottom.

Function. In the plant the equivalent flat-bottomed conical cavities generate the oriented capillarity that delivers liquid up the peristome and floods the trap. In the printed version the same geometry moves water along a lane with no external energy supply, and a Y-type mixer built from it mixed about five times better than a typical Y-channel.

Mechanism. While the front crosses the widening main cone the meniscus stays concave and its Laplace pressure falls, pulling liquid forward. At the flat junction the wall tilting angle plus the advancing contact angle exceeds 90 deg, so the surface flips from concave to convex and the contact line pins, arresting backflow; the rear taper recovers the flow so the next arrowhead restarts with its speed kept. Forward transport measured at 23 mm/s with a transport-length to channel-width ratio of about 40, matched by a two-phase level-set simulation.

Scale: organism 0.05 to 0.36 mm; proposed brick 25 to 50 mm.

Other print evidence (not FDM):
- Arrowhead microstructure array made by photocuring 3D printing (3D Systems ProJet 3510, 32 um layer thickness, 0.025 mm minimum feature size), lanes then made superhydrophilic by Ar:O2 plasma at 6:1 gas ratio, 0.1 L/min, 20 min, Liang 2019

References:
- Continuous Directional Water Delivery on the 3D-Printed Arrowhead Microstructure Array (2019), doi:10.3390/ma12071043
- Temperature-responsive peristome-structured smart surface for the unidirectional controllable motion of large droplets (2023), doi:10.1038/s41378-023-00573-5

Notes. Values the source reports: transport speed 23 mm/s; ratio of transport length to channel width up to about 40; unit length 1.8 mm with main cone 1.5 mm and second cone 0.3 mm; microstructure height 0.8 mm; alpha 10 deg and beta 41 deg; printer layer thickness 32 um with 0.025 mm minimum feature; plasma Ar:O2 6:1 at 0.1 L/min for 20 min; Y-mixer about 5x a typical Y-channel; the cited gradient-surface-tension routes reach about 80 mm/s but over short distances. The post-treatment contact angle was cut off in the 20k-character text window, so it is not quoted. Geometry scales up cleanly to FDM (units of 2 to 4 mm, walls of 0.4 to 0.8 mm), which is why confidence is higher than the 120 to 360 um pocket card; the loss term is that Laplace driving falls as the channel widens, so at mm scale expect slow film drainage unless the lane is tilted or squeezed by the host jaw, and the pinning condition then depends on a wet surface, not a dry one. Process is photocuring, not filament, so fdm_evidence is empty. Use as a one-way swill lane inside a squeegee or wiper insert; print scale 25 to 50 mm chosen as a jaw-width insert carrying several parallel lanes. Overlap: pad_tread's hexagon-channel and layer-ridge faces are dry-friction ridges making no transport claim, so this is the liquid-valve counterpart and the library has no one-way channel brick. Not a snap mechanism.
