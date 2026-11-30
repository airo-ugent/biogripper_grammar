---
id: blk_perversion_connected_tendril_coil_spring
name: Perversion-connected tendril coil spring
organism: Passiflora discophora (climbing passion flower)
structure: The main axis of the branched tendril self-coils into a run of helices
  with alternating handedness, the reversals being short perversion segments, so the
  flattened tendril stem itself forms the spring wire. Helix diameter and tendril
  cross-section give a coil with a low spring index and a high pitch angle compared
  with a technical coil spring.
function: It tethers the plant to the support while absorbing pull and slack instead
  of passing shocks into the adhesive pads, and it keeps working after the tendril
  dies back, so the plant pays no metabolic cost to stay attached.
mechanism: Axial load enters a coil made of the same viscoelastic material as the
  wire, so each turn carries tension together with bending and torsion - the low index
  and steep pitch make the loading state more complex than a metal spring's. Fresh
  (turgescent) coils are compliant and store energy; senescent coils change tensile
  modulus, tendril and helix diameter and winding count, and become prone to delamination,
  yet they keep high energy dissipation and a high break force, which is what makes
  the attachment a fail-safe system.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 15.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: spring_index
  min: 2
  max: 6
  unit: '-'
  note: mean coil diameter / wire diameter; source says tendril springs sit below
    typical metal-spring indices but gives no number
- name: pitch_angle
  min: 10
  max: 45
  unit: deg
  note: source reports a high pitch angle qualitatively; range is a proposed template
    span
- name: helix_mean_diameter_mm
  min: 4
  max: 20
  unit: mm
  note: template span, not stated in the abstract
- name: wire_section_mm
  min: 2
  max: 5
  unit: mm
  note: tendril main-axis cross-section; source scales force with cross-sectional
    area
- name: n_windings
  min: 3
  max: 15
  unit: count
  note: winding count changes between turgescent and senescent stages
- name: free_length_mm
  min: 15
  max: 70
  unit: mm
  note: spring segment between anchor and pad, template span
- name: max_load_N
  min: 0.1
  max: 2.0
  unit: N
  note: force at failure of the P. discophora attachment system, up to 2 N (Klimm
    2021)
- name: energy_dissipation_duty
  min: 1
  max: 5
  unit: pull-out events per straightening
  note: senescent coils retain high dissipation and high break force; my template
    count, not the source's
references:
- doi: 10.1016/j.actbio.2024.10.002
  arxiv: null
  title: 'Natural coil springs: biomechanics and morphology of the coiled tendrils
    of the climbing passion flower Passiflora discophora.'
  year: 2024
  resolved: true
- doi: 10.1093/jxb/erab456
  arxiv: null
  title: Biomechanics of tendrils and adhesive pads of the climbing passion flower
    Passiflora discophora
  year: 2021
  resolved: true
tags:
- conform
- reach
- wipe
- grasp
confidence: 0.72
status: verified
restricted: false
notes: Overlaps blk_tendril_coil_spring_with_perversion (same organism) and blk_tendril_spring_buffered_tether;
  what this card adds is the low-spring-index / high-pitch loading contrast with technical
  coil springs and the turgescent-to-senescent property shift (modulus, helix and
  tendril diameter, winding count, delamination susceptibility) with retained dissipation.
  bricks.json carries only id/name/organism/status and no Klimm/Thielen DOI appears
  in it, so I could not check what those bricks cite. bio_scale_mm is inferred from
  'long thin tendrils with pads at their tips' plus the 2 N failure load, not reported
  numerically in the abstract. print_scale_mm chosen as a printed finger-segment or
  wrist spring that buffers pull-out during wiping on a 15-70 mm scale, inside the
  5-150 mm brick window. Two materials suffice (all-TPU compliant coil, or PETG core
  for the stiffened senescent analogue); no source printed it, so stiffness numbers
  must come from a calibration print.
provenance:
  query: passion flower tendril attachment
  seed: b021
  source: s2
  worker: b021
  batch: 3
---

# Perversion-connected tendril coil spring

Organism: Passiflora discophora (climbing passion flower).

Structure. The main axis of the branched tendril self-coils into a run of helices with alternating handedness, the reversals being short perversion segments, so the flattened tendril stem itself forms the spring wire. Helix diameter and tendril cross-section give a coil with a low spring index and a high pitch angle compared with a technical coil spring.

Function. It tethers the plant to the support while absorbing pull and slack instead of passing shocks into the adhesive pads, and it keeps working after the tendril dies back, so the plant pays no metabolic cost to stay attached.

Mechanism. Axial load enters a coil made of the same viscoelastic material as the wire, so each turn carries tension together with bending and torsion - the low index and steep pitch make the loading state more complex than a metal spring's. Fresh (turgescent) coils are compliant and store energy; senescent coils change tensile modulus, tendril and helix diameter and winding count, and become prone to delamination, yet they keep high energy dissipation and a high break force, which is what makes the attachment a fail-safe system.

Scale: organism 5 to 60 mm; proposed brick 15 to 70 mm.

References:
- Natural coil springs: biomechanics and morphology of the coiled tendrils of the climbing passion flower Passiflora discophora. (2024), doi:10.1016/j.actbio.2024.10.002
- Biomechanics of tendrils and adhesive pads of the climbing passion flower Passiflora discophora (2021), doi:10.1093/jxb/erab456

Notes. Overlaps blk_tendril_coil_spring_with_perversion (same organism) and blk_tendril_spring_buffered_tether; what this card adds is the low-spring-index / high-pitch loading contrast with technical coil springs and the turgescent-to-senescent property shift (modulus, helix and tendril diameter, winding count, delamination susceptibility) with retained dissipation. bricks.json carries only id/name/organism/status and no Klimm/Thielen DOI appears in it, so I could not check what those bricks cite. bio_scale_mm is inferred from 'long thin tendrils with pads at their tips' plus the 2 N failure load, not reported numerically in the abstract. print_scale_mm chosen as a printed finger-segment or wrist spring that buffers pull-out during wiping on a 15-70 mm scale, inside the 5-150 mm brick window. Two materials suffice (all-TPU compliant coil, or PETG core for the stiffened senescent analogue); no source printed it, so stiffness numbers must come from a calibration print.
