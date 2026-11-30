---
id: blk_shearing_skin_of_the_finger_pad
name: Shearing skin of the finger pad
organism: Homo sapiens (glabrous fingertip skin stretched over the pad pulp)
structure: Fingertip skin is a thin flexible membrane stretched over the soft pulp
  underneath and left free to bulge near the pad edge, so it deforms locally wherever
  something presses on or drags across it.
function: 'That local deformation carries the contact''s own geometry and direction,
  which is how a finger reads an edge, a texture or an incipient slip while it is
  still moving. Robotic fingertip skins copy exactly this role: a compliant layer
  whose measured deformation stands in for the contact wrench, so the same surface
  both touches and senses.'
mechanism: 'A soft layer over a stiffer core deforms where the load arrives and springs
  back when it is released, so the shape of the deformed patch encodes normal force,
  shear and contact location. FingerEye reads that deformation with markers tracked
  through a compliant ring, which gives it close-range stereo vision before contact
  and a contact-wrench proxy after it, from the same tip. Recovery between contacts
  is a geometry problem: a compliant 3D-printed contact structure with a relief gap
  and a bump cuts recovery time by 74 percent against a flush-contact baseline (Adwani
  2026), which matters when the pad is dragged across a surface during wiping.'
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Compliant 3D-printed contact structure with a gap and a bump mounted over a Velostat
  fingertip tactile array; 74 percent shorter recovery time than a flush-contact baseline;
  print process and material not stated (Adwani 2026)
actuation:
- passive
- host_jaw
parameters:
- name: length_mm
  min: 8.0
  max: 30.0
  unit: mm
  note: library tip range; a sensing skin has to fit it and still clear the optics
    or taxel behind it
- name: relief_gap_mm
  min: null
  max: null
  unit: mm
  note: the gap that lets the compliant patch spring back; Adwani 2026 tests a gap-plus-bump
    structure but the abstract gives no dimension, so this is the first parameter
    a template should sweep
- name: recovery_time_change
  min: 74.0
  max: 74.0
  unit: percent
  note: measured cut in recovery time after release versus a flush contact (Adwani
    2026); the one hard number in these hits for pad geometry
- name: skin_layer_thickness_mm
  min: null
  max: null
  unit: mm
  note: no source value; set by the 0.8 mm min wall for tpu95a and by how much marker
    travel the optics need
- name: pocket_z_mm
  min: 4.0
  max: 4.0
  unit: mm
  note: existing pad_pocket taxel depth (grammar/bricks/pad_pocket.yaml), the height
    the compliant skin must bridge over a sensor
- name: min_object_diameter
  min: 3.0
  max: null
  unit: mm
  note: VTAP singulates clustered objects down to 3 mm with compliant reconfigurable
    fingers plus tactile arrays (Zhou 2026), a practical lower size for a conforming
    sensing pad to work on
references:
- doi: null
  arxiv: '2604.20689'
  title: 'FingerEye: Learning Dexterous Manipulation with Continuous Vision-Tactile
    Sensing'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2609.30506'
  title: Tactile Sensing Array for Multi-Phalanx Sensing in Humanoid Hands
  year: 2026
  resolved: true
- doi: null
  arxiv: '2607.15448'
  title: 'VTAP Gripper: Synergizing Fingertip Sensing and a Visuo-Tactile Active Palm
    for Dexterous In-Hand Manipulation'
  year: 2026
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Honesty flag for the curator: the three sources are robotic implementations
  and only abstracts were available; the biological framing (skin stretched over pulp,
  local shear as the sensing signal) is my own analogy, standard finger anatomy but
  not measured or claimed in these papers, so the organism field should not be read
  as sourced. Adwani 2026 says its gap-and-bump structure is ''inspired by similar
  designs in prior work'', not by biology. Overlap: this is the biological basis plus
  the geometry parameter that brick pad_pocket lacks (it is currently biology: none,
  a Hall taxel pocket with a Halberd header, sources: []); the recovery-time and relief-gap
  parameters are directly transferable to it, and FingerEye''s compliant ring is an
  optical variant of the same pocket. Confidence 0.7 is for printing a compliant skin
  with a relief gap over a rigid core, not for the sensing performance, which none
  of these abstracts quantifies for a print in TPU.'
provenance:
  query: compliant fingertip design
  seed: s052
  source: arxiv
  worker: s052
  batch: 1
---

# Shearing skin of the finger pad

Organism: Homo sapiens (glabrous fingertip skin stretched over the pad pulp).

Structure. Fingertip skin is a thin flexible membrane stretched over the soft pulp underneath and left free to bulge near the pad edge, so it deforms locally wherever something presses on or drags across it.

Function. That local deformation carries the contact's own geometry and direction, which is how a finger reads an edge, a texture or an incipient slip while it is still moving. Robotic fingertip skins copy exactly this role: a compliant layer whose measured deformation stands in for the contact wrench, so the same surface both touches and senses.

Mechanism. A soft layer over a stiffer core deforms where the load arrives and springs back when it is released, so the shape of the deformed patch encodes normal force, shear and contact location. FingerEye reads that deformation with markers tracked through a compliant ring, which gives it close-range stereo vision before contact and a contact-wrench proxy after it, from the same tip. Recovery between contacts is a geometry problem: a compliant 3D-printed contact structure with a relief gap and a bump cuts recovery time by 74 percent against a flush-contact baseline (Adwani 2026), which matters when the pad is dragged across a surface during wiping.

Scale: organism 10 to 20 mm; proposed brick 15 to 30 mm.

Other print evidence (not FDM):
- Compliant 3D-printed contact structure with a gap and a bump mounted over a Velostat fingertip tactile array; 74 percent shorter recovery time than a flush-contact baseline; print process and material not stated (Adwani 2026)

References:
- FingerEye: Learning Dexterous Manipulation with Continuous Vision-Tactile Sensing (2026), arXiv:2604.20689
- Tactile Sensing Array for Multi-Phalanx Sensing in Humanoid Hands (2026), arXiv:2609.30506
- VTAP Gripper: Synergizing Fingertip Sensing and a Visuo-Tactile Active Palm for Dexterous In-Hand Manipulation (2026), arXiv:2607.15448

Notes. Honesty flag for the curator: the three sources are robotic implementations and only abstracts were available; the biological framing (skin stretched over pulp, local shear as the sensing signal) is my own analogy, standard finger anatomy but not measured or claimed in these papers, so the organism field should not be read as sourced. Adwani 2026 says its gap-and-bump structure is 'inspired by similar designs in prior work', not by biology. Overlap: this is the biological basis plus the geometry parameter that brick pad_pocket lacks (it is currently biology: none, a Hall taxel pocket with a Halberd header, sources: []); the recovery-time and relief-gap parameters are directly transferable to it, and FingerEye's compliant ring is an optical variant of the same pocket. Confidence 0.7 is for printing a compliant skin with a relief gap over a rigid core, not for the sensing performance, which none of these abstracts quantifies for a print in TPU.
