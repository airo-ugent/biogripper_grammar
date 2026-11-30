---
id: blk_tendril_wrap_then_stiffen_anchor
name: Tendril wrap-then-stiffen anchor
organism: Climbing-plant tendrils (Passiflora caerulea and cucurbit/vitaceous tendrils),
  the coiling organ that thickens and lignifies after anchoring
structure: A slender strip or tube that rests as a loose helix and can be switched
  between a compliant wrapping state and a load-bearing anchored state; in the plant
  the coiled centre thickens and lignifies.
function: It wraps a support while still soft, then locks that wrap and carries the
  plant's weight so the stem can hoist itself and keep prolonged contact.
mechanism: 'Coiling happens in the soft state and the attachment is only secured when
  the coil stiffens. Robotic copies keep a helical equilibrium shape and switch the
  stiffness another way: a silicone-elastomer bilayer encapsulating a thermoplastic
  core plus a heating element is driven through a solid-to-liquid phase transition
  by resistive heating, or water is pumped osmotically across a membrane to raise
  turgor, giving about a five-fold reversible change in bending stiffness and a large
  curvature change that can hook and hold.'
bio_scale_mm:
- 1.0
- 200.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- hydraulic
- other
parameters:
- name: helix_diameter_mm
  min: 10
  max: 40
  unit: mm
  note: wrap range for pipes and jar necks; not stated as a design value by any source
- name: coil_pitch_mm
  min: 3
  max: 14
  unit: mm
  note: chosen to stack with library jamming_string (4-14 mm) and log_spiral (3-16
    mm)
- name: wall_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: printed tube wall that still lets the coil curl freely
- name: core_diameter_mm
  min: 1
  max: 8
  unit: mm
  note: the ~1 mm artificial tendril of Must 2019 scaled up to brick size
- name: stiffness_ratio
  min: 1
  max: 5
  unit: ratio
  note: ~5-fold reversible increase in bending stiffness measured in Must 2019
- name: curvature_change
  min: 1
  max: 5
  unit: ratio
  note: the strong ~5-times change in curvature that the same paper proposes for hooking/anchoring
- name: tip_rotation_deg
  min: 0
  max: 500
  unit: deg
  note: reversible tip-angle span demonstrated by Must 2019
- name: switch_temperature_C
  min: 57
  max: 70
  unit: degC
  note: Meder 2022 does not state its melting core temperature; bracketed from the
    thermally triggered tendril bilayer of Wang 2016 (clearing points 57 and 67 degC,
    surface reaching 65.5-67.5 degC)
references:
- doi: 10.1109/lra.2022.3153713
  arxiv: null
  title: A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its
    Material Arrangement
  year: 2022
  resolved: true
- doi: 10.1038/s41467-018-08173-y
  arxiv: null
  title: A variable-stiffness tendril-like soft robot based on reversible osmotic
    actuation
  year: 2019
  resolved: true
- doi: 10.1002/advs.202301496
  arxiv: null
  title: Force Generation in the Coiling Tendrils of Passiflora caerulea
  year: 2023
  resolved: true
tags:
- wrap
- lock
- stiffen
- grasp
- reach
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Meder 2022 is abstract-only for me (no text_file): ''off-the-shelf materials
  and easy fabrication methods'', a bilayer of silicone elastomers encapsulating a
  thermoplastic core and a heating element, a spontaneously helically coiled equilibrium
  state, controlled by the core''s solid-to-liquid transition under resistive heating,
  with electrical control. The process is not named, so it goes in neither evidence
  list - I did not infer FDM. Must 2019 (full text read) also printed nothing: activated
  carbon cloth electrodes, a porous polysulfone tube with a polyamide osmotic membrane
  on its inner wall, and a polyethylene terephthalate effector tube. MEASURED VALUES
  from Must 2019: drive voltage 1.3 V, electrolyte 0.1 M sodium sulfate, tendril diameter
  ~1 mm, ~5-fold reversible stiffening, ~500 deg tip angle, ~5-times curvature change,
  ~85 % of pressure-per-charge retained after 100 cycles, 90 % of injected charge
  recovered on short-circuit, actuator characteristic size ~1 cm with a characteristic
  time on the order of 10 min, and ~20 N in ~2 min for the earlier 2 M sodium-chloride
  osmotic actuator it builds on. Overlap: jamming_string and wrist_buckle_ring already
  deliver variable stiffness, but by bead jamming and beam buckling; this adds a coil
  that wraps an anchor and then locks it, and an electrical/thermal switch route.
  Doubt: needs an embedded heater or fluid line - the printable version I would template
  is a TPU helix around a low-melt filament core, or a layer-jamming sleeve replacing
  the phase change.'
provenance:
  query: 3D printed tendril
  seed: c001
  source: openalex
  worker: c001
  batch: 4
---

# Tendril wrap-then-stiffen anchor

Organism: Climbing-plant tendrils (Passiflora caerulea and cucurbit/vitaceous tendrils), the coiling organ that thickens and lignifies after anchoring.

Structure. A slender strip or tube that rests as a loose helix and can be switched between a compliant wrapping state and a load-bearing anchored state; in the plant the coiled centre thickens and lignifies.

Function. It wraps a support while still soft, then locks that wrap and carries the plant's weight so the stem can hoist itself and keep prolonged contact.

Mechanism. Coiling happens in the soft state and the attachment is only secured when the coil stiffens. Robotic copies keep a helical equilibrium shape and switch the stiffness another way: a silicone-elastomer bilayer encapsulating a thermoplastic core plus a heating element is driven through a solid-to-liquid phase transition by resistive heating, or water is pumped osmotically across a membrane to raise turgor, giving about a five-fold reversible change in bending stiffness and a large curvature change that can hook and hold.

Scale: organism 1 to 200 mm; proposed brick 50 to 150 mm.

References:
- A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its Material Arrangement (2022), doi:10.1109/lra.2022.3153713
- A variable-stiffness tendril-like soft robot based on reversible osmotic actuation (2019), doi:10.1038/s41467-018-08173-y
- Force Generation in the Coiling Tendrils of Passiflora caerulea (2023), doi:10.1002/advs.202301496

Notes. Meder 2022 is abstract-only for me (no text_file): 'off-the-shelf materials and easy fabrication methods', a bilayer of silicone elastomers encapsulating a thermoplastic core and a heating element, a spontaneously helically coiled equilibrium state, controlled by the core's solid-to-liquid transition under resistive heating, with electrical control. The process is not named, so it goes in neither evidence list - I did not infer FDM. Must 2019 (full text read) also printed nothing: activated carbon cloth electrodes, a porous polysulfone tube with a polyamide osmotic membrane on its inner wall, and a polyethylene terephthalate effector tube. MEASURED VALUES from Must 2019: drive voltage 1.3 V, electrolyte 0.1 M sodium sulfate, tendril diameter ~1 mm, ~5-fold reversible stiffening, ~500 deg tip angle, ~5-times curvature change, ~85 % of pressure-per-charge retained after 100 cycles, 90 % of injected charge recovered on short-circuit, actuator characteristic size ~1 cm with a characteristic time on the order of 10 min, and ~20 N in ~2 min for the earlier 2 M sodium-chloride osmotic actuator it builds on. Overlap: jamming_string and wrist_buckle_ring already deliver variable stiffness, but by bead jamming and beam buckling; this adds a coil that wraps an anchor and then locks it, and an electrical/thermal switch route. Doubt: needs an embedded heater or fluid line - the printable version I would template is a TPU helix around a low-melt filament core, or a layer-jamming sleeve replacing the phase change.
