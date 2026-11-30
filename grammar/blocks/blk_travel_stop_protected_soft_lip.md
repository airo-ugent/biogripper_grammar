---
id: blk_travel_stop_protected_soft_lip
name: Travel-stop protected soft lip
organism: None reported (rubber wiper brush worked against UNECE R43 deflection limits)
structure: A 5 mm-high soft lamina standing proud of a rigid shoulder set a fixed
  distance behind its land, so the mount, not the lamina, takes any further travel.
function: Keeps the wiping edge inside the deflection window in which it stays continuous
  with the surface, which is what prevents streaks, blind patches and ejected dirt
  at the end of a stroke.
mechanism: 'Holenko et al. measure 1.48 mm of blade deflection at 24 N against a 1.5
  mm regulatory ceiling, with 33.4 kPa contact pressure on an immobilized wiper. Extra
  frame load buys no more pressure: local displacement runs to 1.82 mm and the land
  takes on a sliced profile that throws thin jets of dirt, while global bending lifts
  the brush until a 5.7 mm standoff gap opens and a blind zone appears. A printed
  shoulder at the 1.5 mm mark converts overload into mount load instead of lip damage.'
bio_scale_mm:
- 1.48
- 5.7
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: deflection at 24 N
  min: 1.48
  max: 1.48
  unit: mm
  note: Holenko et al. 2024 working point just below the limit
- name: permitted deflection, R43
  min: 1.5
  max: 1.5
  unit: mm
  note: the ceiling; the load-deflection curve is only usable up to here
- name: overload local displacement
  min: 1.82
  max: 1.82
  unit: mm
  note: edge goes sliced and throws thin jets of dirt
- name: global standoff gap
  min: 5.7
  max: 5.7
  unit: mm
  note: brush bends clear of the surface and opens a blind zone
- name: frame load band
  min: 20
  max: 30
  unit: N
  note: keep the normal load here and the lip stays inside its window
- name: contact pressure
  min: 30
  max: 50
  unit: kPa
  note: target band, with 33.4 kPa measured immobilized
- name: lamina height
  min: 5.0
  max: 5.0
  unit: mm
  note: R43 brush height; the compliant column in front of the stop
- name: stop shoulder clearance
  min: 1.5
  max: 1.5
  unit: mm
  note: my proposal, derived from the R43 limit; no source prints a stop
references:
- doi: 10.15587/1729-4061.2024.298204
  arxiv: null
  title: Determining the characteristics of contact interaction between the two-row
    windshield wiper and a curvilinear glass surface
  year: 2024
  resolved: true
tags:
- wipe
- scrape
- clean
- conform
confidence: 0.82
status: verified
restricted: false
notes: 'Highest-confidence brick in the set because it is only geometry: a TPU lip
  with a rigid PETG or PLA shoulder behind it, printable as one part on a dual extruder
  or as a two-part slip fit. Overlap: the same hard-back-soft-edge family as blk_nail_backed_slanted_peeling_lip,
  blk_one_way_compliant_fingertip_edge and blk_metal_doped_hard_edge_compliant_base;
  what it adds is a numeric travel window of 1.48, 1.5 and 1.82 mm, the 5.7 mm standoff
  failure mode, and the 20 to 30 N load band, none of which those bricks carry. Doubt:
  those limits are for a steel-reinforced rubber brush at automotive loads, so the
  window must be re-measured on a TPU print rather than copied. No FDM evidence in
  the seed and no embedded instructions in the fetched text.'
provenance:
  query: squeegee wiper blade contact pressure mechanics
  seed: p011
  source: s2
  worker: p011
  batch: 3
---

# Travel-stop protected soft lip

Organism: None reported (rubber wiper brush worked against UNECE R43 deflection limits).

Structure. A 5 mm-high soft lamina standing proud of a rigid shoulder set a fixed distance behind its land, so the mount, not the lamina, takes any further travel.

Function. Keeps the wiping edge inside the deflection window in which it stays continuous with the surface, which is what prevents streaks, blind patches and ejected dirt at the end of a stroke.

Mechanism. Holenko et al. measure 1.48 mm of blade deflection at 24 N against a 1.5 mm regulatory ceiling, with 33.4 kPa contact pressure on an immobilized wiper. Extra frame load buys no more pressure: local displacement runs to 1.82 mm and the land takes on a sliced profile that throws thin jets of dirt, while global bending lifts the brush until a 5.7 mm standoff gap opens and a blind zone appears. A printed shoulder at the 1.5 mm mark converts overload into mount load instead of lip damage.

Scale: organism 1.48 to 5.7 mm; proposed brick 20 to 60 mm.

References:
- Determining the characteristics of contact interaction between the two-row windshield wiper and a curvilinear glass surface (2024), doi:10.15587/1729-4061.2024.298204

Notes. Highest-confidence brick in the set because it is only geometry: a TPU lip with a rigid PETG or PLA shoulder behind it, printable as one part on a dual extruder or as a two-part slip fit. Overlap: the same hard-back-soft-edge family as blk_nail_backed_slanted_peeling_lip, blk_one_way_compliant_fingertip_edge and blk_metal_doped_hard_edge_compliant_base; what it adds is a numeric travel window of 1.48, 1.5 and 1.82 mm, the 5.7 mm standoff failure mode, and the 20 to 30 N load band, none of which those bricks carry. Doubt: those limits are for a steel-reinforced rubber brush at automotive loads, so the window must be re-measured on a TPU print rather than copied. No FDM evidence in the seed and no embedded instructions in the fetched text.
