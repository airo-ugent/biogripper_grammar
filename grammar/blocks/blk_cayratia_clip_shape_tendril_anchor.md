---
id: blk_cayratia_clip_shape_tendril_anchor
name: Cayratia clip-shape tendril anchor
organism: Cayratia japonica (bushkiller vine, Vitaceae), tendril tip and coiled shaft
structure: A slender coiling tendril whose contact point migrates toward the tip on
  thick supports, so the strip re-coils from a secondary contact point near its root
  and closes into a spring-clip shape instead of a helix around the support.
function: It lets the vine still hold supports it cannot wrap - thick stems, walls,
  corners - and drops the ones it cannot hold, avoiding the cost of coiling round
  an unsuitable host.
mechanism: Coiling always starts around the contact point and always runs to a minimum
  coiling angle. On a small-diameter, high-curvature support that angle is reached
  in place and the tendril wraps continuously; on a large-diameter, low-curvature
  support the strip must leave the contact point to reach that angle, walking it tipward
  until a second contact near the root restarts the coil and forms the clip.
bio_scale_mm:
- 10.0
- 200.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: target_diameter_mm
  min: 10
  max: 35
  unit: mm
  note: support diameters tested (10, 12, 15, 18, 20, 24, 30, 32, 35 mm); coiling
    success fell as diameter rose
- name: coiled_diameter_mm
  min: 16.1
  max: 20.4
  unit: mm
  note: coil diameter measured in the stop stage from 3D tracking on 1 mm and 40 mm
    rods
- name: min_coiling_angle_deg
  min: 25
  max: 25
  unit: deg
  note: mean coiling angle the tendril reached after a 60 s contact, even once detached
    - the threshold the geometry must satisfy
- name: rod_diameter_mm
  min: 1
  max: 40
  unit: mm
  note: range the 3D motion tracking covered; wraps below, clips above
- name: arm_length_mm
  min: 30
  max: 120
  unit: mm
  note: longer tendrils succeeded more often; no numeric lengths reached me, bracketed
    from the 5 mm marker spacing and the tested lengths
- name: clip_gap_mm
  min: 8
  max: 30
  unit: mm
  note: not reported; the gap a printed clip must spring open to hook a pipe or an
    edge
- name: hold_time_min
  min: 18
  max: 63
  unit: min
  note: detach time 18 +/- 12.20 min for tip contact versus 63 +/- 28.31 min for clip-shape
    coiling - the clip holds about three times longer
references:
- doi: 10.1038/s41598-022-08314-w
  arxiv: null
  title: A study on diameter-dependent support selection of the tendrils of Cayratia
    japonica
  year: 2022
  resolved: true
- doi: 10.21203/rs.3.rs-1029815/v1
  arxiv: null
  title: A study On Support Selection Mechanism In Tendrils of Cayratia Japonica
  year: 2021
  resolved: true
- doi: 10.1038/s41467-018-08173-y
  arxiv: null
  title: A variable-stiffness tendril-like soft robot based on reversible osmotic
    actuation
  year: 2019
  resolved: true
tags:
- grasp
- lock
- wrap
- reach
- capture
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'MEASURED VALUES (Saito 2022, full text read): 87 tendril trials; supports
  10/12/15/18/20/24/30/32/35 mm; contact stimulus applied 60 s; initial response classified
  within 5 min of coiling start; minimum coiling angle 25 deg on average; coiling
  diameters in the stop stage about 20.4 and 16.1 mm from 3D tracking with 1 mm and
  40 mm rods and 5 mm marker spacing; detach time 18 +/- 12.20 min (tip contact) and
  63 +/- 28.31 min (clip-shape coiling); plants at least 20 cm tall with rhizome segments
  cut to 30-40 cm; tests at 20-30 degC. My bio_scale_mm [10, 200] is inferred from
  those tested support diameters and the marker spacing - the paper plots tendril
  length but no tendril length in mm reached me. Must 2019 is the second reference
  because it states that some tendrils have a hook-like tip that clips on and off
  supports like a carabiner, which is the same clip function. No printing in any of
  these sources. Overlap: pad_microspine owns small hooks at 1.5-6 mm protrusion for
  fabric and foam; this is a centimetre-scale clip that hooks a pipe, rail or corner,
  and nothing in bricks.json does that. Doubt: the paper puts the continuous-coiling
  to moving-contact bifurcation ''around 10-15 cm in diameter'', which cannot be right
  against a 10-35 mm tested range - I read it as mm and flagged it; the mechanism
  is pure geometry so the brick is printable, but the switch diameter must be re-measured
  on prints.'
provenance:
  query: 3D printed tendril
  seed: c001
  source: openalex
  worker: c001
  batch: 4
---

# Cayratia clip-shape tendril anchor

Organism: Cayratia japonica (bushkiller vine, Vitaceae), tendril tip and coiled shaft.

Structure. A slender coiling tendril whose contact point migrates toward the tip on thick supports, so the strip re-coils from a secondary contact point near its root and closes into a spring-clip shape instead of a helix around the support.

Function. It lets the vine still hold supports it cannot wrap - thick stems, walls, corners - and drops the ones it cannot hold, avoiding the cost of coiling round an unsuitable host.

Mechanism. Coiling always starts around the contact point and always runs to a minimum coiling angle. On a small-diameter, high-curvature support that angle is reached in place and the tendril wraps continuously; on a large-diameter, low-curvature support the strip must leave the contact point to reach that angle, walking it tipward until a second contact near the root restarts the coil and forms the clip.

Scale: organism 10 to 200 mm; proposed brick 30 to 90 mm.

References:
- A study on diameter-dependent support selection of the tendrils of Cayratia japonica (2022), doi:10.1038/s41598-022-08314-w
- A study On Support Selection Mechanism In Tendrils of Cayratia Japonica (2021), doi:10.21203/rs.3.rs-1029815/v1
- A variable-stiffness tendril-like soft robot based on reversible osmotic actuation (2019), doi:10.1038/s41467-018-08173-y

Notes. MEASURED VALUES (Saito 2022, full text read): 87 tendril trials; supports 10/12/15/18/20/24/30/32/35 mm; contact stimulus applied 60 s; initial response classified within 5 min of coiling start; minimum coiling angle 25 deg on average; coiling diameters in the stop stage about 20.4 and 16.1 mm from 3D tracking with 1 mm and 40 mm rods and 5 mm marker spacing; detach time 18 +/- 12.20 min (tip contact) and 63 +/- 28.31 min (clip-shape coiling); plants at least 20 cm tall with rhizome segments cut to 30-40 cm; tests at 20-30 degC. My bio_scale_mm [10, 200] is inferred from those tested support diameters and the marker spacing - the paper plots tendril length but no tendril length in mm reached me. Must 2019 is the second reference because it states that some tendrils have a hook-like tip that clips on and off supports like a carabiner, which is the same clip function. No printing in any of these sources. Overlap: pad_microspine owns small hooks at 1.5-6 mm protrusion for fabric and foam; this is a centimetre-scale clip that hooks a pipe, rail or corner, and nothing in bricks.json does that. Doubt: the paper puts the continuous-coiling to moving-contact bifurcation 'around 10-15 cm in diameter', which cannot be right against a 10-35 mm tested range - I read it as mm and flagged it; the mechanism is pure geometry so the brick is printable, but the switch diameter must be re-measured on prints.
