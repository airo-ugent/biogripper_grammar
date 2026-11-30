---
id: blk_shear_switched_stress_concentration
name: Shear-switched stress concentration attachment
organism: Climbing animals generally (beetle and gecko claws and adhesive pads; Labonte
  and Federle synthesis)
structure: 'Attachment devices whose contact geometry is asymmetric: a pad or hooked
  array loaded normal, in shear, or in peel, acting together with pretarsal claws
  that carry load where the contact elements cannot reach.'
function: Gives the same foot a strong hold while the animal pushes or pulls along
  the surface and a cheap, damage-free release when it lifts and peels at the end
  of a step.
mechanism: Shear converts a contact that concentrates stress at one edge (which detaches
  easily) into one loaded uniformly across its area (which holds hard), so the holding
  force is set by load direction rather than by a separate clutch. Pad area scales
  close to isometry within clades while efficiency per unit area rises with size,
  so larger animals tune engagement and detachment geometry instead of only growing
  the pad. For a gripper tip this means designing the hook or ridge rake so that jaw
  closure and drag along the fabric load the hooks in the uniform-stress direction
  and pure lift starts an edge peel, giving self-release with no extra actuator.
bio_scale_mm:
- 1.0
- 50.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: ridge or hook rake angle from the pad normal
  min: 10.0
  max: 50.0
  unit: deg
  note: printable design variable controlling the shear/peel asymmetry
- name: release peel angle
  min: 20.0
  max: 90.0
  unit: deg
  note: print proposal; peel from one edge is the cheap detachment mode
- name: shear displacement to full engagement
  min: 0.5
  max: 3.0
  unit: mm
  note: print proposal
- name: contact element aspect ratio (length/depth)
  min: 1.5
  max: 6.0
  unit: ratio
  note: governs stress concentration at one edge
- name: edge radius at the peel starter
  min: 0.2
  max: 0.8
  unit: mm
  note: FDM floor; smaller radii lower release force
- name: hooked zone length along the shear direction
  min: 15.0
  max: 60.0
  unit: mm
  note: print proposal for a fingertip pad
references:
- doi: 10.1098/rstb.2014.0027
  arxiv: null
  title: Scaling and biomechanics of surface attachment in climbing animals
  year: 2014
  resolved: true
- doi: 10.1002/adma.202002758
  arxiv: null
  title: Multiple Mechanical Gradients are Responsible for the Strong Adhesion of
    Spider Attachment Hair
  year: 2020
  resolved: true
- doi: 10.1098/rsif.2014.0499
  arxiv: null
  title: 'Insect adhesion on rough surfaces: analysis of adhesive contact of smooth
    and hairy pads on transparent microstructured substrates'
  year: 2014
  resolved: true
tags:
- adhere
- lock
- conform
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: blk_angled_bristle_array_anisotropic and blk_snake_scale (directional
  friction) plus blk_hinged_microspine_array_in_soft_pad. This one is a design rule
  rather than a discrete anatomical element, so the curator may prefer to fold it
  into the pad_bristle or pad_microspine parameter set instead of promoting a brick.
  Both references are abstract-level reads: the rstb paper states the shear / stress-concentration
  hypothesis explicitly, and the spider paper reports that shearing self-aligns the
  adhesive elements, which is the same effect at the contact level - the spider card''s
  own material-gradient content is already covered by blk_functionally_graded_tarsal_setae
  and blk_graded_resilin_tarsal_setae, so I did not write a separate card for it.
  No mm-scale numbers exist in these sources for a printed version, so the parameter
  ranges are proposals.'
provenance:
  query: beetle claw attachment rough fibrous substrate
  seed: o018
  source: openalex
  worker: o018
  batch: 2
---

# Shear-switched stress concentration attachment

Organism: Climbing animals generally (beetle and gecko claws and adhesive pads; Labonte and Federle synthesis).

Structure. Attachment devices whose contact geometry is asymmetric: a pad or hooked array loaded normal, in shear, or in peel, acting together with pretarsal claws that carry load where the contact elements cannot reach.

Function. Gives the same foot a strong hold while the animal pushes or pulls along the surface and a cheap, damage-free release when it lifts and peels at the end of a step.

Mechanism. Shear converts a contact that concentrates stress at one edge (which detaches easily) into one loaded uniformly across its area (which holds hard), so the holding force is set by load direction rather than by a separate clutch. Pad area scales close to isometry within clades while efficiency per unit area rises with size, so larger animals tune engagement and detachment geometry instead of only growing the pad. For a gripper tip this means designing the hook or ridge rake so that jaw closure and drag along the fabric load the hooks in the uniform-stress direction and pure lift starts an edge peel, giving self-release with no extra actuator.

Scale: organism 1 to 50 mm; proposed brick 30 to 90 mm.

References:
- Scaling and biomechanics of surface attachment in climbing animals (2014), doi:10.1098/rstb.2014.0027
- Multiple Mechanical Gradients are Responsible for the Strong Adhesion of Spider Attachment Hair (2020), doi:10.1002/adma.202002758
- Insect adhesion on rough surfaces: analysis of adhesive contact of smooth and hairy pads on transparent microstructured substrates (2014), doi:10.1098/rsif.2014.0499

Notes. Overlap: blk_angled_bristle_array_anisotropic and blk_snake_scale (directional friction) plus blk_hinged_microspine_array_in_soft_pad. This one is a design rule rather than a discrete anatomical element, so the curator may prefer to fold it into the pad_bristle or pad_microspine parameter set instead of promoting a brick. Both references are abstract-level reads: the rstb paper states the shear / stress-concentration hypothesis explicitly, and the spider paper reports that shearing self-aligns the adhesive elements, which is the same effect at the contact level - the spider card's own material-gradient content is already covered by blk_functionally_graded_tarsal_setae and blk_graded_resilin_tarsal_setae, so I did not write a separate card for it. No mm-scale numbers exist in these sources for a printed version, so the parameter ranges are proposals.
