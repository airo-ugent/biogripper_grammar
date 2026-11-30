---
id: blk_cushion_embedded_mechanoreceptor_pad
name: Cushion-embedded mechanoreceptor pad
organism: Loxodonta africana (African elephant) foot cushion
structure: Vater-Pacinian corpuscles are embedded inside the collagenous tissue of
  the cushion and in the dermis, while Meissner corpuscles sit in the dermal papillae
  of the sole skin. The pad therefore carries two receptor populations at two depths
  inside a load-bearing fibrous mesh.
function: The shallow population reports touch on the contact surface; the deep one
  sits in tissue that itself strains under load, so it reports cushion deformation
  and vibration while being shielded from abrasion. Weissengruber et al. conclude
  the elephant cushion is a very sensitive structure as well as a mechanical one.
mechanism: 'An encapsulated, layered inclusion inside a strained mesh converts bulk
  deformation into shear on the inclusion, and the onion-like shell filters that strain
  into a directional, band-pass response. Depth is the separating variable: a shallow
  inclusion follows surface contact and a deep one follows pad strain. The same collagen
  mesh that carries the load also fixes the inclusions in place, so sensing and support
  share one structure.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: deep inclusion burial depth
  min: 2
  max: 8
  unit: mm
  note: proposed; the source says the corpuscles lie within the collagenous cushion,
    with no depth given
- name: shallow inclusion burial depth
  min: 0.5
  max: 2
  unit: mm
  note: analogue of corpuscles in the dermal papillae (Weissengruber 2006)
- name: inclusion diameter
  min: 2
  max: 6
  unit: mm
  note: print size; the biological corpuscle is sub-millimetre and is deliberately
    not the scaled unit here
- name: shell layers on the inclusion
  min: 2
  max: 5
  unit: count
  note: design knob for the encapsulating capsule; the source names the capsule, not
    its geometry
- name: mesh strand diameter around the inclusion
  min: 0.8
  max: 3
  unit: mm
  note: proposed collagen-mesh analogue; also the load path, so it couples sensing
    to stiffness
- name: inclusion spacing
  min: 5
  max: 20
  unit: mm
  note: proposed receptor-field pitch across a fingertip pad
- name: dermal papilla ridge height
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; raises local strain at the shallow inclusion and adds friction
references:
- doi: 10.1111/j.1469-7580.2006.00648.x
  arxiv: null
  title: The structure of the cushions in the feet of African elephants (Loxodonta
    africana)
  year: 2006
  resolved: true
tags:
- conform
- wipe
- grasp
confidence: 0.42
status: parked
restricted: false
notes: 'Weakest card of the set, offered as a tip-sensing variant, not a promote candidate.
  Overlap: blk_friction_ridge_tactile_vibration_skin, blk_human_palm_shear_sensing_wipe_pad,
  blk_shear_reading_elastomeric_skin_pad, blk_anisotropic_fingertip_shear_strain_field,
  and the pad_pocket brick, which already buries a Hall taxel in a compliant pocket;
  the elephant addition is the two-depth layout inside one shared load-bearing mesh.
  Only one reference, since no other hit in this seed reports the receptors. Scale
  caveat: the sources give no dimensions and a corpuscle alone is far below print
  scale, so bio_scale_mm brackets an innervated cushion chamber plus its overlying
  skin field rather than the receptor. Confidence is low because nothing here has
  been printed and the sensing function needs electronics no source covers; only the
  mechanical capsule and its burial depth are printable.'
provenance:
  query: elephant foot pad structure
  seed: z004
  source: openalex
  worker: z004
  batch: 2
---

# Cushion-embedded mechanoreceptor pad

Organism: Loxodonta africana (African elephant) foot cushion.

Structure. Vater-Pacinian corpuscles are embedded inside the collagenous tissue of the cushion and in the dermis, while Meissner corpuscles sit in the dermal papillae of the sole skin. The pad therefore carries two receptor populations at two depths inside a load-bearing fibrous mesh.

Function. The shallow population reports touch on the contact surface; the deep one sits in tissue that itself strains under load, so it reports cushion deformation and vibration while being shielded from abrasion. Weissengruber et al. conclude the elephant cushion is a very sensitive structure as well as a mechanical one.

Mechanism. An encapsulated, layered inclusion inside a strained mesh converts bulk deformation into shear on the inclusion, and the onion-like shell filters that strain into a directional, band-pass response. Depth is the separating variable: a shallow inclusion follows surface contact and a deep one follows pad strain. The same collagen mesh that carries the load also fixes the inclusions in place, so sensing and support share one structure.

Scale: organism 10 to 40 mm; proposed brick 25 to 60 mm.

References:
- The structure of the cushions in the feet of African elephants (Loxodonta africana) (2006), doi:10.1111/j.1469-7580.2006.00648.x

Notes. Weakest card of the set, offered as a tip-sensing variant, not a promote candidate. Overlap: blk_friction_ridge_tactile_vibration_skin, blk_human_palm_shear_sensing_wipe_pad, blk_shear_reading_elastomeric_skin_pad, blk_anisotropic_fingertip_shear_strain_field, and the pad_pocket brick, which already buries a Hall taxel in a compliant pocket; the elephant addition is the two-depth layout inside one shared load-bearing mesh. Only one reference, since no other hit in this seed reports the receptors. Scale caveat: the sources give no dimensions and a corpuscle alone is far below print scale, so bio_scale_mm brackets an innervated cushion chamber plus its overlying skin field rather than the receptor. Confidence is low because nothing here has been printed and the sensing function needs electronics no source covers; only the mechanical capsule and its burial depth are printable.
