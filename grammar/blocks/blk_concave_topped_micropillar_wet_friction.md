---
id: blk_concave_topped_micropillar_wet_friction
name: Concave-topped micropillar wet friction pad
organism: Tree frogs (Hylidae/Rhacophoridae) adhesive toe pad; the source names no
  species
structure: A fingertip friction pad whose contact face is an array of pillars whose
  tops are dished inward (concave), standing on a common backing with open gaps between
  them. Each contact element is a small socket rather than a flat or domed punch,
  and the gaps run out as microchannels to the pad edge.
function: On the animal it keeps attachment high where the surface is both wet and
  curved, because the dished tops stay in contact over a range of curvatures while
  the gaps carry the fluid away. For a gripper it is a friction face that holds and
  twists a convex wet object (bottle, tube, vial) without suction.
mechanism: A flat-topped pillar touches a convex body along a thin ring, so real contact
  area collapses as soon as the substrate curves away; a concave top wraps the local
  curvature and keeps a much larger patch in contact, which is the Hertzian-contact
  argument the source uses. The channel network then actively drains interfacial liquid
  so the film cannot float the pad off the substrate and shear is carried by solid-to-solid
  contact. The reported gains over flat/smooth pads are about 40% higher transverse
  friction at liquid films of 10 mg/cm2 or more, more than 90% of initial friction
  after 10,000 contact cycles, and the torsion resistance needed to twist a curved
  object while gripping it.
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- CMF-Pad bionic friction pads with an inner concave micropillar surface, fabricated
  and wet-friction tested on a robotic arm; neither material nor process is stated
  in the abstract - Keju Ji et al., 2026
actuation:
- passive
- host_jaw
parameters:
- name: pad_diameter
  min: 20
  max: 45
  unit: mm
  note: replaceable fingertip pad for a cobot gripper; our choice, the source gives
    no pad size
- name: pillar_pitch
  min: 1
  max: 4
  unit: mm
  note: upscaled from biological cell spacing until a 0.4 mm nozzle can draw the dish;
    no dimensions in the abstract
- name: pillar_height
  min: 1.5
  max: 6
  unit: mm
  note: proposed; must exceed the dish depth so the drainage channels stay open at
    working pressure
- name: top_dish_depth
  min: 0.3
  max: 1.0
  unit: mm
  note: sag of the concave top; the parameter that sets which curvature range the
    pad conforms to
- name: top_dish_radius_of_curvature
  min: 8
  max: 30
  unit: mm
  note: 'proposed: match the convex object radius the pad is meant to wrap'
- name: channel_width
  min: 0.5
  max: 2.0
  unit: mm
  note: proposed; must stay open under grip load or the pad is flooded
- name: contact_object_radius
  min: 15
  max: 60
  unit: mm
  note: radius of the curved objects the source gripped and twisted (medical reagent
    bottles and similar)
- name: interfacial_liquid_dose
  min: 10
  max: null
  unit: mg/cm^2
  note: 'source: advantage is claimed for wet environments of 10 mg/cm2 film and above;
    upper end not reported'
references:
- doi: 10.26599/frict.2026.9441256
  arxiv: null
  title: Tree-frog inspired friction pads provide positive curved contact performance
    in wet environment
  year: 2026
  resolved: true
- doi: 10.1049/bsb2.12049
  arxiv: null
  title: Recent progress of tree frog toe pads inspired wet adhesive materials
  year: 2022
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'New geometry for the library: no existing brick covers dished/concave pillar
  tops (searched ''concave'', ''dish'', ''tread'' in bricks.json; nearest are blk_gecko_directional_micro_wedge
  and the flat-topped frog-pad bricks). It does overlap blk_tree_frog_hexagonal_drainage_pad
  and blk_elongated_hexagonal_wet_drainage_pockets on the drainage half, and is the
  positive-curvature complement of the pad_plain family. print_scale_mm: 20-45 mm
  because the source demonstrated its pads on a robotic arm handling reagent bottles,
  so the brick should cover that contact patch; the ~tens-of-micron biological cells
  are upscaled roughly 20-60x to what FDM resolves, which is why confidence is only
  0.5 (the drainage function survives upscaling, the close-packing and the fine contact
  mechanics partly do not). The 10,000-cycle durability claim is the strongest argument
  for using this as a wiping-face brick rather than a grasp-only one. Caveat: abstract
  only - I could not check the pillar material, whether the dish survives TPU printing,
  or the ''critical curvature range'' value the paper derives.'
provenance:
  query: tree frog inspired wet friction
  seed: g029
  source: crossref
  worker: g029
  batch: 3
---

# Concave-topped micropillar wet friction pad

Organism: Tree frogs (Hylidae/Rhacophoridae) adhesive toe pad; the source names no species.

Structure. A fingertip friction pad whose contact face is an array of pillars whose tops are dished inward (concave), standing on a common backing with open gaps between them. Each contact element is a small socket rather than a flat or domed punch, and the gaps run out as microchannels to the pad edge.

Function. On the animal it keeps attachment high where the surface is both wet and curved, because the dished tops stay in contact over a range of curvatures while the gaps carry the fluid away. For a gripper it is a friction face that holds and twists a convex wet object (bottle, tube, vial) without suction.

Mechanism. A flat-topped pillar touches a convex body along a thin ring, so real contact area collapses as soon as the substrate curves away; a concave top wraps the local curvature and keeps a much larger patch in contact, which is the Hertzian-contact argument the source uses. The channel network then actively drains interfacial liquid so the film cannot float the pad off the substrate and shear is carried by solid-to-solid contact. The reported gains over flat/smooth pads are about 40% higher transverse friction at liquid films of 10 mg/cm2 or more, more than 90% of initial friction after 10,000 contact cycles, and the torsion resistance needed to twist a curved object while gripping it.

Scale: organism 2 to 8 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- CMF-Pad bionic friction pads with an inner concave micropillar surface, fabricated and wet-friction tested on a robotic arm; neither material nor process is stated in the abstract - Keju Ji et al., 2026

References:
- Tree-frog inspired friction pads provide positive curved contact performance in wet environment (2026), doi:10.26599/frict.2026.9441256
- Recent progress of tree frog toe pads inspired wet adhesive materials (2022), doi:10.1049/bsb2.12049

Notes. New geometry for the library: no existing brick covers dished/concave pillar tops (searched 'concave', 'dish', 'tread' in bricks.json; nearest are blk_gecko_directional_micro_wedge and the flat-topped frog-pad bricks). It does overlap blk_tree_frog_hexagonal_drainage_pad and blk_elongated_hexagonal_wet_drainage_pockets on the drainage half, and is the positive-curvature complement of the pad_plain family. print_scale_mm: 20-45 mm because the source demonstrated its pads on a robotic arm handling reagent bottles, so the brick should cover that contact patch; the ~tens-of-micron biological cells are upscaled roughly 20-60x to what FDM resolves, which is why confidence is only 0.5 (the drainage function survives upscaling, the close-packing and the fine contact mechanics partly do not). The 10,000-cycle durability claim is the strongest argument for using this as a wiping-face brick rather than a grasp-only one. Caveat: abstract only - I could not check the pillar material, whether the dish survives TPU printing, or the 'critical curvature range' value the paper derives.
