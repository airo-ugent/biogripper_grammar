---
id: blk_three_chamber_finger_with_granular_core
name: Three-chamber finger with granular core
organism: none (soft robotic finger with chambers at the MCP, PIP and DIP joint positions;
  the source studies no organism)
structure: A soft finger whose envelope carries three interconnected fluid chambers
  stacked at the three finger-joint positions with fibre reinforcement on one face,
  a loose bio-based granular substrate in its core, and a microphone in the fingertip;
  the body is cast in silicone around 3D-printed moulds.
function: A single pressure input bends the finger progressively through the three
  joints; after the pose is reached, evacuating the granular core locks it so the
  finger can push with up to 60 per cent more applied force without having been stiff
  all along, and the fingertip microphone separates contacted surfaces from their
  vibration signal.
mechanism: The inextensible reinforced face makes each chamber grow the other way,
  so pressurisation becomes bending whose distribution along the finger follows the
  three-chamber layout. Evacuating the core pulls the granular bed together until
  the particles jam and carry shear, converting a conforming finger into a load-bearing
  one. The hyperelastic and fibre-composite finite-element model and the measured
  bending agree to about 8 degrees on average.
bio_scale_mm:
- 50.0
- 110.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Silicone finger cast in 3D-printed moulds; mould material and print process not
  stated, Karagiannis 2026
actuation:
- pneumatic
- vacuum
- passive
parameters:
- name: chamber_count
  min: 3
  max: 3
  unit: count
  note: 'from source: three interconnected chambers at the MCP, PIP and DIP positions'
- name: envelope_wall_thickness
  min: 1
  max: 4
  unit: mm
  note: proposed; cast silicone wall, moulded from a printed mandrel
- name: granule_diameter
  min: 2
  max: 6
  unit: mm
  note: proposed; source says a bio-based granular substrate without a size
- name: reinforcement_fibre_angle
  min: 0
  max: 90
  unit: deg
  note: proposed; sets bend versus extend on the reinforced face
- name: jamming_vacuum
  min: -85
  max: -10
  unit: kPa
  note: proposed; source states vacuum-induced granular jamming without a value
- name: stiffened_force_gain
  min: 60
  max: 60
  unit: '%'
  note: 'from source: applied forces up to 60 per cent above the unstiffened state'
- name: bend_model_error
  min: 0
  max: 8
  unit: deg
  note: 'from source: average deviation between FEM and experiment'
references:
- doi: 10.20944/preprints202609.2013.v1
  arxiv: null
  title: Design, Simulation, and Experimental Validation of a Soft Robotic Finger
    with Variable Stiffness and Embedded Sensing
  year: 2026
  resolved: true
tags:
- conform
- stiffen
- grasp
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'Recorded truthfully as pneumatic plus vacuum: it fails promotion criterion
  2 (no pneumatics, vacuum lines or SMA) and the body is cast elastomer, so under
  this batch it is parked evidence, not a brick. Only other-process print evidence
  exists (3D-printed moulds, process unstated), so fdm_evidence is empty. Overlap:
  brick jamming_string and blk_soft_particle_bed_wraps_then_jams, blk_cross_layer_jamming_finger_body,
  blk_conform_then_lock_dual_layer_jamming, blk_granular_jamming_growing_spine, and
  the already tendon-driven blk_tendon_driven_finger_with_jamming_sheath, which is
  the version we would actually build; the three-chamber stack also overlaps blk_septate_per_segment_hydrostatic_chambers,
  and the fingertip microphone overlaps blk_friction_ridge_tactile_vibration_skin.
  What the card still adds: a 2026 reference with the post-deformation stiffening
  measured as a force gain, chamber placement at joint positions, and an acoustic
  contact-discrimination channel in the fingertip for telling surfaces apart during
  a wipe stroke. It is a preprint, so the numbers are unrefereed.'
provenance:
  query: stiffness switching mechanism robotic finger
  seed: j032
  source: crossref
  worker: j032
  batch: 3
---

# Three-chamber finger with granular core

Organism: none (soft robotic finger with chambers at the MCP, PIP and DIP joint positions; the source studies no organism).

Structure. A soft finger whose envelope carries three interconnected fluid chambers stacked at the three finger-joint positions with fibre reinforcement on one face, a loose bio-based granular substrate in its core, and a microphone in the fingertip; the body is cast in silicone around 3D-printed moulds.

Function. A single pressure input bends the finger progressively through the three joints; after the pose is reached, evacuating the granular core locks it so the finger can push with up to 60 per cent more applied force without having been stiff all along, and the fingertip microphone separates contacted surfaces from their vibration signal.

Mechanism. The inextensible reinforced face makes each chamber grow the other way, so pressurisation becomes bending whose distribution along the finger follows the three-chamber layout. Evacuating the core pulls the granular bed together until the particles jam and carry shear, converting a conforming finger into a load-bearing one. The hyperelastic and fibre-composite finite-element model and the measured bending agree to about 8 degrees on average.

Scale: organism 50 to 110 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Silicone finger cast in 3D-printed moulds; mould material and print process not stated, Karagiannis 2026

References:
- Design, Simulation, and Experimental Validation of a Soft Robotic Finger with Variable Stiffness and Embedded Sensing (2026), doi:10.20944/preprints202609.2013.v1

Notes. Recorded truthfully as pneumatic plus vacuum: it fails promotion criterion 2 (no pneumatics, vacuum lines or SMA) and the body is cast elastomer, so under this batch it is parked evidence, not a brick. Only other-process print evidence exists (3D-printed moulds, process unstated), so fdm_evidence is empty. Overlap: brick jamming_string and blk_soft_particle_bed_wraps_then_jams, blk_cross_layer_jamming_finger_body, blk_conform_then_lock_dual_layer_jamming, blk_granular_jamming_growing_spine, and the already tendon-driven blk_tendon_driven_finger_with_jamming_sheath, which is the version we would actually build; the three-chamber stack also overlaps blk_septate_per_segment_hydrostatic_chambers, and the fingertip microphone overlaps blk_friction_ridge_tactile_vibration_skin. What the card still adds: a 2026 reference with the post-deformation stiffening measured as a force gain, chamber placement at joint positions, and an acoustic contact-discrimination channel in the fingertip for telling surfaces apart during a wipe stroke. It is a preprint, so the numbers are unrefereed.
