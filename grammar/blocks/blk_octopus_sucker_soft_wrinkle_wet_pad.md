---
id: blk_octopus_sucker_soft_wrinkle_wet_pad
name: Octopus sucker soft-wrinkle wet pad
organism: Octopoda (octopus arm suckers)
structure: Suckers are soft domed cups whose walls carry fine folds and wrinkles,
  giving a seal that drains liquid from the contact. The review's copies are a wrinkle-ridged
  adhesive patch inspired by the soft folds of an octopus sucker, and sucker mimics
  direct 3D microprinted with a PEGDA hydrogel outer wall and an aligned pNIPAM hydrogel
  core.
function: Suckers attach reversibly to wet, rough and slippery surfaces so the animal
  holds prey and pulls against suction. The printed patches conform to sweating skin
  and bond to organs under both dry and wet conditions, and the microprinted suckers
  actuate as soft robotic elements.
mechanism: The soft dome flattens so the gap to the surface closes, and wrinkles plus
  channels drain the liquid film out of the contact so capillary bridges and a mild
  pressure drop can carry the load. Wrinkle geometry and shell stiffness set drainage
  rate and holding force, so the same dome releases when peeled from one edge.
bio_scale_mm:
- 2.0
- 25.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Adhesive patch with octopus-sucker-inspired soft wrinkles (fabrication process unstated
  in the review), Baik et al. as reviewed in Hossain 2026
- Direct 3D microprinted octopus-sucker mimics, PEGDA hydrogel outer wall with aligned
  pNIPAM hydrogel inside, Hossain 2026 (review)
actuation:
- passive
- vacuum
parameters:
- name: sucker / cup diameter
  min: null
  max: null
  unit: mm
  note: not reported; propose 4-10 mm cups arrayed over a 20-40 mm pad
- name: cup depth to diameter ratio
  min: null
  max: null
  unit: ratio
  note: not reported; propose 0.3-0.6 so a printed TPU cup still seals
- name: wrinkle amplitude
  min: null
  max: null
  unit: mm
  note: microscale in nature; FDM floor is roughly 0.2 mm, so print coarser ridges
    and rely on soft bulk conformation
- name: wrinkle pitch
  min: null
  max: null
  unit: mm
  note: not reported; propose 0.8-2 mm ridge spacing as drainage channels
- name: seal land width
  min: null
  max: null
  unit: mm
  note: 'our proposal: 1-2 mm continuous rim per cup, the feature that decides wet
    holding'
- name: shell softness
  min: null
  max: null
  unit: shore
  note: not reported; TPU 95A to Shore 00A silicone, both conform at wipe loads
- name: wet/dry condition
  min: null
  max: null
  unit: binary
  note: adhesion is demonstrated in both states, which is the point of the wrinkle
    drainage
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- adhere
- conform
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Belongs as much to the adhesion-without-vacuum class as to conforming pads;
  the library has no adhesion brick yet (pad_plain is untextured and pad_pocket is
  a sensor brick), so this is a candidate new tip family. Weakness: every print claim
  is a review citation to hydrogel and microprint work, and none of the printed copies
  is a thermoplastic filament part, so the FDM route to a wet capillary seal is unproven
  and this is the reason for the low confidence. bio_scale_mm [2,25] is our estimate
  of sucker size across octopus species; the review only says the wrinkles are microscopic.'
provenance:
  query: printed soft skin anisotropic friction gripper
  seed: s064
  source: s2
  worker: s064
  batch: 1
---

# Octopus sucker soft-wrinkle wet pad

Organism: Octopoda (octopus arm suckers).

Structure. Suckers are soft domed cups whose walls carry fine folds and wrinkles, giving a seal that drains liquid from the contact. The review's copies are a wrinkle-ridged adhesive patch inspired by the soft folds of an octopus sucker, and sucker mimics direct 3D microprinted with a PEGDA hydrogel outer wall and an aligned pNIPAM hydrogel core.

Function. Suckers attach reversibly to wet, rough and slippery surfaces so the animal holds prey and pulls against suction. The printed patches conform to sweating skin and bond to organs under both dry and wet conditions, and the microprinted suckers actuate as soft robotic elements.

Mechanism. The soft dome flattens so the gap to the surface closes, and wrinkles plus channels drain the liquid film out of the contact so capillary bridges and a mild pressure drop can carry the load. Wrinkle geometry and shell stiffness set drainage rate and holding force, so the same dome releases when peeled from one edge.

Scale: organism 2 to 25 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Adhesive patch with octopus-sucker-inspired soft wrinkles (fabrication process unstated in the review), Baik et al. as reviewed in Hossain 2026
- Direct 3D microprinted octopus-sucker mimics, PEGDA hydrogel outer wall with aligned pNIPAM hydrogel inside, Hossain 2026 (review)

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Belongs as much to the adhesion-without-vacuum class as to conforming pads; the library has no adhesion brick yet (pad_plain is untextured and pad_pocket is a sensor brick), so this is a candidate new tip family. Weakness: every print claim is a review citation to hydrogel and microprint work, and none of the printed copies is a thermoplastic filament part, so the FDM route to a wet capillary seal is unproven and this is the reason for the low confidence. bio_scale_mm [2,25] is our estimate of sucker size across octopus species; the review only says the wrinkles are microscopic.
