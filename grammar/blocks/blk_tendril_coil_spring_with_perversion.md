---
id: blk_tendril_coil_spring_with_perversion
name: Tendril coil spring with perversion
organism: Passiflora discophora (climbing passion flower)
structure: 'The main axis of a branched climbing tendril between its anchoring pads
  and the stem: at least two helices of opposite handedness joined by a short straight
  segment (a perversion), so the tendril hangs as a closed coil spring. Tendrils are
  long and thin and end in several adhesive pads.'
function: It springs the shoot away from its support and soaks up pull and impact
  energy while the plant grows, and it keeps working after the tendril dies. That
  makes the attachment long-lived at almost no metabolic cost, and the whole system
  behaves fail-safe.
mechanism: Tensile tests show the coiled axis works like a technical coil spring,
  but with a low spring index and a high pitch angle, so the strand sees combined
  torsion, bending and shear instead of clean torsion. Straightening the coil under
  tension stores and dissipates a large amount of energy, and the opposite-handed
  windings meeting at a perversion resist unwinding. Drying and senescence change
  elastic modulus, helix diameter, winding count and tissue composition, cutting elasticity
  and strain at failure while keeping high break force and high energy dissipation,
  with delamination as the new failure mode.
bio_scale_mm:
- 0.6
- 50.0
print_scale_mm:
- 15.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: coil_mean_diameter
  min: 8
  max: 40
  unit: mm
  note: No dimension in the abstract; proposed span for a printed wrap coil, anchored
    on the 5 mm coil diameter that Meder 2022 reproduced from tendrils.
- name: strand_diameter
  min: 2
  max: 6
  unit: mm
  note: Proposed; solid or hollow printed strand.
- name: spring_index_mean_over_strand
  min: 2
  max: 6
  unit: '-'
  note: Klimm 2024 report tendrils have a LOW spring index compared with metal coil
    springs; the numeric limit is not in the abstract, so this is a proposed low-index
    span.
- name: helix_pitch_angle
  min: 15
  max: 70
  unit: deg
  note: Reported qualitatively as high pitch angle vs technical springs; numeric span
    proposed.
- name: active_windings
  min: 2
  max: 8
  unit: count
  note: Klimm 2024 require at least two helices; Wang 2013 counted 7-8 coils in one
    hand of a gourd tendril helix.
- name: perversions
  min: 1
  max: 2
  unit: count
  note: One perversion joins two opposite-handed helices; extra perversions appear
    in longer tendrils.
- name: free_length
  min: 20
  max: 120
  unit: mm
  note: Proposed; matches the 120 mm springy strip Meder 2022 built.
- name: stiffness_shift_fresh_to_dry
  min: null
  max: null
  unit: ratio
  note: Klimm 2024 report a drastic drop of tensile modulus, elasticity and strain
    at failure from turgescent to senescent state while break force and dissipation
    stay high; no number in the abstract. Worth testing as a two-state printed spring
    (filler/void content or wall thickness change).
references:
- doi: 10.1016/j.actbio.2024.10.002
  arxiv: null
  title: 'Natural coil springs: Biomechanics and morphology of the coiled tendrils
    of the climbing passion flower Passiflora discophora'
  year: 2024
  resolved: true
- doi: 10.1093/jxb/erab456
  arxiv: null
  title: Biomechanics of tendrils and adhesive pads of the climbing passion flower
    Passiflora discophora
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Abstract-only evidence (no text_file for this hit), so the geometry numbers
  are my proposals and are labelled as such; the mechanism itself (coil-spring behaviour,
  perversion, low spring index, high pitch angle, senescent stiffening) is stated
  in the two Klimm abstracts. print_scale_mm: 15-80 mm chosen so a multi-turn coil
  prints self-supporting in TPU on a 0.2-0.4 mm nozzle and still reads as a finger
  or wrist element on a cobot gripper; below about 15 mm mean diameter the adjacent
  strands fuse at normal FDM detail. bio_scale_mm is an assumption: neither abstract
  gives a size, the 0.6 mm floor is the tendril filament cross-section reported by
  Wang 2013 for a comparable gourd tendril and the 50 mm ceiling is an order-of-magnitude
  estimate of a coiled tendril spring. Overlap: fills the empty tendril-coiling slot
  that blk_log_spiral (octopus/elephant, SpiRobs) does not cover, since that brick
  is a tapered bending chain, not an energy-storing coil; functionally it competes
  with return_strip (stored-energy antagonist) and with wrist/dxl_wrist as a compliant
  shock-absorbing element. The fresh-to-dry stiffness change is a stiffness-switching
  idea inside the wrap class, so the curator may want it cross-listed against seeds
  s033-s048.'
provenance:
  query: plant tendril coiling mechanics
  seed: s008
  source: openalex
  worker: s008
  batch: 1
---

# Tendril coil spring with perversion

Organism: Passiflora discophora (climbing passion flower).

Structure. The main axis of a branched climbing tendril between its anchoring pads and the stem: at least two helices of opposite handedness joined by a short straight segment (a perversion), so the tendril hangs as a closed coil spring. Tendrils are long and thin and end in several adhesive pads.

Function. It springs the shoot away from its support and soaks up pull and impact energy while the plant grows, and it keeps working after the tendril dies. That makes the attachment long-lived at almost no metabolic cost, and the whole system behaves fail-safe.

Mechanism. Tensile tests show the coiled axis works like a technical coil spring, but with a low spring index and a high pitch angle, so the strand sees combined torsion, bending and shear instead of clean torsion. Straightening the coil under tension stores and dissipates a large amount of energy, and the opposite-handed windings meeting at a perversion resist unwinding. Drying and senescence change elastic modulus, helix diameter, winding count and tissue composition, cutting elasticity and strain at failure while keeping high break force and high energy dissipation, with delamination as the new failure mode.

Scale: organism 0.6 to 50 mm; proposed brick 15 to 80 mm.

References:
- Natural coil springs: Biomechanics and morphology of the coiled tendrils of the climbing passion flower Passiflora discophora (2024), doi:10.1016/j.actbio.2024.10.002
- Biomechanics of tendrils and adhesive pads of the climbing passion flower Passiflora discophora (2021), doi:10.1093/jxb/erab456

Notes. Abstract-only evidence (no text_file for this hit), so the geometry numbers are my proposals and are labelled as such; the mechanism itself (coil-spring behaviour, perversion, low spring index, high pitch angle, senescent stiffening) is stated in the two Klimm abstracts. print_scale_mm: 15-80 mm chosen so a multi-turn coil prints self-supporting in TPU on a 0.2-0.4 mm nozzle and still reads as a finger or wrist element on a cobot gripper; below about 15 mm mean diameter the adjacent strands fuse at normal FDM detail. bio_scale_mm is an assumption: neither abstract gives a size, the 0.6 mm floor is the tendril filament cross-section reported by Wang 2013 for a comparable gourd tendril and the 50 mm ceiling is an order-of-magnitude estimate of a coiled tendril spring. Overlap: fills the empty tendril-coiling slot that blk_log_spiral (octopus/elephant, SpiRobs) does not cover, since that brick is a tapered bending chain, not an energy-storing coil; functionally it competes with return_strip (stored-energy antagonist) and with wrist/dxl_wrist as a compliant shock-absorbing element. The fresh-to-dry stiffness change is a stiffness-switching idea inside the wrap class, so the curator may want it cross-listed against seeds s033-s048.
