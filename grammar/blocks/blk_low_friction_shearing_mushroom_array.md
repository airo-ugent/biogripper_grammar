---
id: blk_low_friction_shearing_mushroom_array
name: Low-friction shearing mushroom array
organism: Chrysomelidae (leaf beetles), tarsal mushroom-shaped setae
structure: 'Mushroom-shaped contact elements on a soft polymer, used as a surface
  that is loaded in shear: the contact is discretised into many thin plates that attach
  and release locally instead of one continuous pad dragging as a whole.'
function: Produces the full attachment force in a binary on/off state while sliding
  tangentially over the counterface with low, smooth friction, which is what a pad
  that must be seated, dragged and released repeatedly needs. The authors name stabilising
  and minimising elastomer friction as a use in its own right.
mechanism: Effective adhesion measured roughly twice that of a flat control of the
  same soft polymer, while the friction coefficient was about four times lower; the
  flat control showed pronounced stick-slip and the textured one slid smoothly. Breaking
  the interface into independent elements prevents the continuous contact from welding
  and tearing as one patch, so tangential load is shared by many small plates that
  peel and re-seat progressively. Normal tack and tangential drag are therefore decoupled
  by geometry rather than by a lubricant.
bio_scale_mm:
- 0.1
- 2.0
print_scale_mm:
- 25.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Biomimetic mushroom-shaped fibrillar microstructure in a soft synthetic polymer
  tested in adhesion and friction (fabrication process not stated in the abstract
  I read), Varenberg & Gorb 2007
actuation:
- passive
- host_jaw
parameters:
- name: pillar_height
  min: 0.1
  max: 0.1
  unit: mm
  note: shared mushroom-array geometry from the sibling sources
- name: contact_plate_diameter
  min: 0.05
  max: 0.05
  unit: mm
  note: shared mushroom-array geometry
- name: pillar_pitch
  min: null
  max: null
  unit: mm
  note: hexagonal packing is reported, pitch is not; it is the parameter that sets
    shear stiffness
- name: adhesion_vs_smooth_ratio
  min: 2
  max: 2
  unit: ratio
  note: about twice a flat control of the same polymer
- name: friction_vs_smooth_ratio
  min: 0.25
  max: 0.25
  unit: ratio
  note: about four times lower than the flat control
- name: normal_preload
  min: 60
  max: 90
  unit: mN
  note: from the sibling mushroom-array papers on 2 mm discs
references:
- doi: 10.1115/ijtc2007-44193
  arxiv: null
  title: Adhesion and Friction of a Biomimetic Mushroom-Shaped Fibrillar Microstructure
  year: 2007
  resolved: true
- doi: 10.1098/rsif.2010.0420
  arxiv: null
  title: Suction component in adhesion of mushroom-shaped microstructure
  year: 2010
  resolved: true
tags:
- adhere
- wipe
- brush
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Practically the best-shaped wiping brick of the batch: high normal tack to
  hold a cloth or medium against a curved surface, low and stick-slip-free tangential
  force for the stroke itself. It is the same element field as the first card but
  the claim is frictional, not adhesive, so it is filed as a separate brick with its
  own span (pitch and plate stiffness). Overlaps pad_plain directly (a drop-in face
  texture) and pad_scales in intent, but pad_scales is directional/anisotropic ratchet
  friction whereas this is high normal tack with low isotropic shear - worth keeping
  both and stating the contrast. print_scale_mm chosen larger than the pad cards because
  it is proposed as the finger-face wipe patch rather than a fingertip tip. Confidence
  limited by the same resolution problem plus a thinner evidence base: the friction
  claim rests on one ASME conference abstract that gives only ratios, no absolute
  coefficients, no normal load and no dimensions, so the two ratio parameters are
  the only source numbers for the friction effect and pitch is left null.'
provenance:
  query: mushroom-shaped microstructures adhesion
  seed: s127
  source: openalex
  worker: s127
  batch: 1
---

# Low-friction shearing mushroom array

Organism: Chrysomelidae (leaf beetles), tarsal mushroom-shaped setae.

Structure. Mushroom-shaped contact elements on a soft polymer, used as a surface that is loaded in shear: the contact is discretised into many thin plates that attach and release locally instead of one continuous pad dragging as a whole.

Function. Produces the full attachment force in a binary on/off state while sliding tangentially over the counterface with low, smooth friction, which is what a pad that must be seated, dragged and released repeatedly needs. The authors name stabilising and minimising elastomer friction as a use in its own right.

Mechanism. Effective adhesion measured roughly twice that of a flat control of the same soft polymer, while the friction coefficient was about four times lower; the flat control showed pronounced stick-slip and the textured one slid smoothly. Breaking the interface into independent elements prevents the continuous contact from welding and tearing as one patch, so tangential load is shared by many small plates that peel and re-seat progressively. Normal tack and tangential drag are therefore decoupled by geometry rather than by a lubricant.

Scale: organism 0.1 to 2 mm; proposed brick 25 to 50 mm.

Other print evidence (not FDM):
- Biomimetic mushroom-shaped fibrillar microstructure in a soft synthetic polymer tested in adhesion and friction (fabrication process not stated in the abstract I read), Varenberg & Gorb 2007

References:
- Adhesion and Friction of a Biomimetic Mushroom-Shaped Fibrillar Microstructure (2007), doi:10.1115/ijtc2007-44193
- Suction component in adhesion of mushroom-shaped microstructure (2010), doi:10.1098/rsif.2010.0420

Notes. Practically the best-shaped wiping brick of the batch: high normal tack to hold a cloth or medium against a curved surface, low and stick-slip-free tangential force for the stroke itself. It is the same element field as the first card but the claim is frictional, not adhesive, so it is filed as a separate brick with its own span (pitch and plate stiffness). Overlaps pad_plain directly (a drop-in face texture) and pad_scales in intent, but pad_scales is directional/anisotropic ratchet friction whereas this is high normal tack with low isotropic shear - worth keeping both and stating the contrast. print_scale_mm chosen larger than the pad cards because it is proposed as the finger-face wipe patch rather than a fingertip tip. Confidence limited by the same resolution problem plus a thinner evidence base: the friction claim rests on one ASME conference abstract that gives only ratios, no absolute coefficients, no normal load and no dimensions, so the two ratio parameters are the only source numbers for the friction effect and pitch is left null.
