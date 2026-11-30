---
id: blk_chiton_girdle_band_binding_plates
name: Chiton girdle band binding plates
organism: Polyplacophora (chitons), Mopalia muscosa and Acanthopleura spp.
structure: Eight aragonite valves overlap in a dorsal row and are sunk into a tough
  collenchymatous girdle of mineralised connective tissue whose edge is stiffened
  by a felt of interlocking arboriform and miliary sclerites; each plate's free edge
  is gripped along its whole captured rim by that band.
function: It keeps a loose row of armour plates on the animal while it clamps and
  even rolls into a ball over a compound-curved rock, and stops a prying or peeling
  force at the edge from stripping the armour off.
mechanism: The compliant band holds each plate by captured-edge friction plus sclerite
  interlock instead of by a hinge or a fastener, so load into the plate is shared
  over the whole rim and peel at the leading edge is converted into sliding resistance.
  Because the band is flexible, the plate row articulates and stays seated on a surface
  that a rigid flange could not follow. Printed as a TPU skirt with ridged inner face
  clamping a rigid or foam face plate.
bio_scale_mm:
- 30.0
- 130.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Sponge block carried on a UR7e by a 3D-printed mounting adapter with no specialised
  mechanism, material and process unstated, Lu et al. 2026
actuation:
- passive
- host_jaw
parameters:
- name: Captured rim width (band overlap on plate)
  min: 3
  max: 10
  unit: mm
  note: the girdle grips a band of plate edge, not a point; scaled to a 50 mm face
- name: Band thickness
  min: 1.0
  max: 4.0
  unit: mm
  note: my choice; must stay flexible over a curved face
- name: Sclerite ridge pitch inside the band
  min: 0.8
  max: 3.0
  unit: mm
  note: interlocking sclerite felt of the girdle, abstracted as printed ridges; FDM-feature
    sized
- name: Sclerite ridge height
  min: 0.4
  max: 1.5
  unit: mm
  note: printed bead height for peel resistance
- name: Plate overlap fraction
  min: 15
  max: 40
  unit: '%'
  note: valve overlap of the chiton row; governs articulation vs leakage
- name: Band hardness
  min: 60
  max: 95
  unit: Shore A
  note: TPU range I propose; no seed source reports a durometer
- name: Surface radius to stay seated on
  min: 30
  max: 300
  unit: mm
  note: Lu et al. 2026 generalises to curved surfaces of varying geometry; Zhang et
    al. 2026 wipes a torso back
- name: Holding normal force
  min: 5
  max: 45
  unit: N
  note: wiping forces measured by Tsuji et al. 2025
references:
- doi: null
  arxiv: '2608.00730'
  title: 'Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains
    and Surfaces with Segmented Pushing Trajectories'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.03137'
  title: RL-Based Coverage Path Planning for Deformable Objects on 3D Surfaces
  year: 2026
  resolved: true
- doi: 10.1109/lra.2024.3497713
  arxiv: '2505.06451'
  title: 'Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation
    learning with Force-Torque feedback and pre-trained object representations'
  year: 2025
  resolved: true
tags:
- conform
- lock
- wrap
- wipe
confidence: 0.62
status: verified
restricted: false
notes: 'PROVENANCE: chiton biology is my own grounding; no seed paper names an organism.
  The papers justify only the requirement that the wiping face must stay seated and
  loaded on compound-curved and vertical surfaces (Lu 2026 curved-surface transfer;
  Tsuji 2025 low/high/sloped tables plus a vertical wall; Zhang 2026 wiping the back
  of a torso model with a deformable medium). bio_scale_mm is the whole animal with
  its girdle band, from general knowledge. Overlaps: blk_armadillo_banded_plate_chain,
  blk_chiton_radula_conveyor_belt_tooth_rows and blk_chiton_magnetite_capped_self_sharpening_tooth
  already carry chiton plates and teeth, but none carries the girdle; blk_snake_overlapping_flake_low_friction
  is overlapping flakes for LOW friction, the opposite purpose; blk_lateral_confinement_ring_for_soft_pad
  confines a soft pad with a ring, whereas this band captures a rigid or foam face
  plate and is the flexure itself. New content: peel resistance of a wiping face from
  a ridged compliant rim band rather than from a fastener. Print scale 30-70 mm as
  a fingertip-mounted face plate with an overmoulded-in-one-print skirt.'
provenance:
  query: sponge wiping robot
  seed: m005
  source: arxiv
  worker: m005
  batch: 3
---

# Chiton girdle band binding plates

Organism: Polyplacophora (chitons), Mopalia muscosa and Acanthopleura spp..

Structure. Eight aragonite valves overlap in a dorsal row and are sunk into a tough collenchymatous girdle of mineralised connective tissue whose edge is stiffened by a felt of interlocking arboriform and miliary sclerites; each plate's free edge is gripped along its whole captured rim by that band.

Function. It keeps a loose row of armour plates on the animal while it clamps and even rolls into a ball over a compound-curved rock, and stops a prying or peeling force at the edge from stripping the armour off.

Mechanism. The compliant band holds each plate by captured-edge friction plus sclerite interlock instead of by a hinge or a fastener, so load into the plate is shared over the whole rim and peel at the leading edge is converted into sliding resistance. Because the band is flexible, the plate row articulates and stays seated on a surface that a rigid flange could not follow. Printed as a TPU skirt with ridged inner face clamping a rigid or foam face plate.

Scale: organism 30 to 130 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Sponge block carried on a UR7e by a 3D-printed mounting adapter with no specialised mechanism, material and process unstated, Lu et al. 2026

References:
- Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains and Surfaces with Segmented Pushing Trajectories (2026), arXiv:2608.00730
- RL-Based Coverage Path Planning for Deformable Objects on 3D Surfaces (2026), arXiv:2603.03137
- Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation learning with Force-Torque feedback and pre-trained object representations (2025), doi:10.1109/lra.2024.3497713

Notes. PROVENANCE: chiton biology is my own grounding; no seed paper names an organism. The papers justify only the requirement that the wiping face must stay seated and loaded on compound-curved and vertical surfaces (Lu 2026 curved-surface transfer; Tsuji 2025 low/high/sloped tables plus a vertical wall; Zhang 2026 wiping the back of a torso model with a deformable medium). bio_scale_mm is the whole animal with its girdle band, from general knowledge. Overlaps: blk_armadillo_banded_plate_chain, blk_chiton_radula_conveyor_belt_tooth_rows and blk_chiton_magnetite_capped_self_sharpening_tooth already carry chiton plates and teeth, but none carries the girdle; blk_snake_overlapping_flake_low_friction is overlapping flakes for LOW friction, the opposite purpose; blk_lateral_confinement_ring_for_soft_pad confines a soft pad with a ring, whereas this band captures a rigid or foam face plate and is the flexure itself. New content: peel resistance of a wiping face from a ridged compliant rim band rather than from a fastener. Print scale 30-70 mm as a fingertip-mounted face plate with an overmoulded-in-one-print skirt.
