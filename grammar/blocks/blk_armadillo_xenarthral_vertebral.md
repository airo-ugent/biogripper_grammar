---
id: blk_armadillo_xenarthral_vertebral
name: Armadillo xenarthral vertebral stiffening
organism: Dasypus novemcinctus (nine-banded armadillo)
structure: Vertebrae behind the diaphragm carry enlarged overlapping intervertebral
  processes, the xenarthrous articulations, which form extra bony bearing facets behind
  the ordinary zygapophyseal joints. These facets stack along the thoracolumbar region,
  the part of the column that braces the animal against reaction forces at the claws.
function: The region stays passively stable while the trunk and hindlimb transmit
  the push of digging, yet the same column still bends substantially under the right
  load. It is therefore both a stiff strut for force transmission and a mobile joint,
  without muscle being held on to keep it stable.
mechanism: Passive bending measurements found lower compliance in the post-diaphragmatic
  xenarthrous vertebrae than in the pre-xenarthrous ones, in both the sagittal and
  lateral planes, while their range of motion was actually higher. The enlarged overlapping
  processes act as a second bearing surface that engages progressively as the joint
  bends, so stiffness rises with deflection with no actuator involved. Which plane
  stiffens is set by how those overlapping facets face, so a printed chain can copy
  the trick as a pair of rigid lugs per joint whose contact - not ligament elasticity
  - draws the load-deflection curve.
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: joint_pitch
  min: 10
  max: 25
  unit: mm
  note: centre-to-centre segment spacing along a finger or wrist chain; print proposal
- name: process_facing_angle
  min: 0
  max: 45
  unit: deg
  note: orientation of the overlapping lug contact face; selects which bending plane
    is stiffened (sagittal vs lateral)
- name: initial_engagement_gap
  min: 0.2
  max: 1.2
  unit: mm
  note: clearance before the lugs touch; sets how free the chain stays at low load,
    and doubles as an FDM fit tolerance
- name: process_height_ratio
  min: 0.15
  max: 0.6
  unit: ratio
  note: lug height over segment height; proxy for the enlarged metapophyses
- name: contact_face_radius
  min: 3
  max: 15
  unit: mm
  note: curvature of the lug face; flatter gives a sharper stiffness ramp as contact
    area grows
- name: per_joint_rom
  min: 5
  max: 25
  unit: deg
  note: bending allowed per joint; the source reports ROM qualitatively (higher in
    the stiffened region), no numbers in the abstract
- name: ligament_shell_thickness
  min: 1.0
  max: 3.0
  unit: mm
  note: TPU webbing that keeps the lugs in registration and returns the joint; print
    proposal
- name: chain_span
  min: 40
  max: 120
  unit: mm
  note: four to eight joints, a finger or a compliant wrist
references:
- doi: 10.1242/jeb.142331
  arxiv: null
  title: Vertebral bending mechanics and xenarthrous morphology in the nine-banded
    armadillo (Dasypus novemcinctus)
  year: 2016
  resolved: true
tags:
- stiffen
- wrap
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Abstract-only reference (no text_file was provided for this hit and I could
  not fetch it), so all mechanics claims here are the abstract''s own words - passive
  compliance and ROM in ventroflexion, dorsiflexion and lateral bending, stiffening
  and increased mobility in the same region, attributed to xenarthrous articulations
  and enlarged metapophyses. Numeric compliance and ROM values are NOT in the abstract:
  the full text (JEB 219:2991) is where the curator should pull real per-joint stiffness
  and angle numbers before a template is parameterised. bio_scale_mm [8,20] mm is
  my inference for one intervertebral joint of this species (the abstract gives no
  dimensions); print_scale_mm is my proposal. OVERLAP: no existing brick does progressive
  two-facet contact stiffening; nearest are jamming_string (blk_beaded_string, tensile
  jamming of beads) and intervertebral (blk_brittle_star_lock, boss-and-recess stop),
  and this card adds a stiffness-switching rationale for a segment chain. Likely collision
  with sibling seed s048 ''vertebrate intervertebral disc stiffness bending'' and
  with the armadillo carapace seed s045 - the vertebra (this card) and the osteoderm
  bands are different structures, so do not merge those two blindly. Relevant to the
  wrist/compliant-mount registry gap as a power-free stiffness gradient.'
provenance:
  query: pangolin scales overlapping articulation
  seed: s038
  source: openalex
  worker: s038
  batch: 1
---

# Armadillo xenarthral vertebral stiffening

Organism: Dasypus novemcinctus (nine-banded armadillo).

Structure. Vertebrae behind the diaphragm carry enlarged overlapping intervertebral processes, the xenarthrous articulations, which form extra bony bearing facets behind the ordinary zygapophyseal joints. These facets stack along the thoracolumbar region, the part of the column that braces the animal against reaction forces at the claws.

Function. The region stays passively stable while the trunk and hindlimb transmit the push of digging, yet the same column still bends substantially under the right load. It is therefore both a stiff strut for force transmission and a mobile joint, without muscle being held on to keep it stable.

Mechanism. Passive bending measurements found lower compliance in the post-diaphragmatic xenarthrous vertebrae than in the pre-xenarthrous ones, in both the sagittal and lateral planes, while their range of motion was actually higher. The enlarged overlapping processes act as a second bearing surface that engages progressively as the joint bends, so stiffness rises with deflection with no actuator involved. Which plane stiffens is set by how those overlapping facets face, so a printed chain can copy the trick as a pair of rigid lugs per joint whose contact - not ligament elasticity - draws the load-deflection curve.

Scale: organism 8 to 20 mm; proposed brick 40 to 120 mm.

References:
- Vertebral bending mechanics and xenarthrous morphology in the nine-banded armadillo (Dasypus novemcinctus) (2016), doi:10.1242/jeb.142331

Notes. Abstract-only reference (no text_file was provided for this hit and I could not fetch it), so all mechanics claims here are the abstract's own words - passive compliance and ROM in ventroflexion, dorsiflexion and lateral bending, stiffening and increased mobility in the same region, attributed to xenarthrous articulations and enlarged metapophyses. Numeric compliance and ROM values are NOT in the abstract: the full text (JEB 219:2991) is where the curator should pull real per-joint stiffness and angle numbers before a template is parameterised. bio_scale_mm [8,20] mm is my inference for one intervertebral joint of this species (the abstract gives no dimensions); print_scale_mm is my proposal. OVERLAP: no existing brick does progressive two-facet contact stiffening; nearest are jamming_string (blk_beaded_string, tensile jamming of beads) and intervertebral (blk_brittle_star_lock, boss-and-recess stop), and this card adds a stiffness-switching rationale for a segment chain. Likely collision with sibling seed s048 'vertebrate intervertebral disc stiffness bending' and with the armadillo carapace seed s045 - the vertebra (this card) and the osteoderm bands are different structures, so do not merge those two blindly. Relevant to the wrist/compliant-mount registry gap as a power-free stiffness gradient.
