---
id: blk_two_face_opposite_direction_leaf_hook
name: Two-face opposite-direction leaf hook ratchet
organism: Galium aparine (cleavers, hedge bedstraw, Rubiaceae)
structure: 'The whorled leaves carry two separate fields of hollow, cone-shaped hooked
  trichomes that are mirror-imaged in direction: basally curved hooks restricted to
  the midrib and leaf margins of the lower (abaxial) face, and tip-wise curved hooks
  spread evenly over the whole upper (adaxial) face. Lower-face hooks have a larger
  basal diameter, a larger circular cellular foundation and lignified walls along
  their whole length, while upper-face hooks are lignified mainly at their apex.'
function: It lets the shoot grip the upper surface of a neighbouring leaf and reject
  the underside, so the plant climbs while its own leaves end up on the bright side
  for photosynthesis, and the same lamina doubles as the attachment organ.
mechanism: 'Because the two hook fields point in opposite directions on one thin flexible
  lamina, dragging one way engages the strong basally-curved hooks while dragging
  the other way presents forward-curving hooks that shed an engaged fibre loop instead
  of catching. Single-hook pull-off is directional: lower-face hooks hold hardest
  when pulled about 45 deg against their own curvature, upper-face hooks hardest when
  pulled normal to the leaf, and a loop pulled at 90 deg in the direction of curvature
  slips off without interlocking at all. Sliding a leaf over hook-and-loop fabric
  or polymer foam gives a stick-slip train of transient engagements rather than a
  permanent bond, so the grip is load-direction-dependent and self-releasing.'
bio_scale_mm:
- 1.0
- 7.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Galium aparine-inspired curved microhook arrays on a flexible backing, photopolymer
  by 3D direct laser (two-photon) lithography, Fiorello 2020
actuation:
- passive
- host_jaw
parameters:
- name: adaxial (upper-face) hook areal density
  min: 1.2
  max: 2.2
  unit: mm^-2
  note: reported range for G. aparine leaves; implies a mean spacing of about 0.7-0.9
    mm
- name: abaxial (lower-face) hook linear density on midrib and margin
  min: 1.2
  max: 2.3
  unit: mm^-1
  note: abaxial hooks are not spread over the area, only along midrib and margins
- name: load angle for strongest single-hook hold
  min: 45
  max: 90
  unit: deg
  note: measured from the leaf plane; 45 deg against the curvature for abaxial hooks,
    90 deg (normal) for adaxial hooks
- name: no-catch condition
  min: 90
  max: 90
  unit: deg
  note: 'pulling along the direction of hook curvature at 90 deg always slipped the
    fibre loop off: this is the release half of the ratchet'
- name: counter-surface engaged (fibre/loop diameter)
  min: 0.012
  max: 5
  unit: mm
  note: tests used a 12 um Kevlar thread in a 3-5 mm loop, plus hook-and-loop fabric,
    polishing paper P60/P100 and a moulded polymer foam
- name: sliding speed used in friction tests
  min: 0.2
  max: 3.1
  unit: mm/s
  note: 200 um/s for single-hook pull-off, 3.1 mm/s for sliding friction over fabric
    and foam
- name: printed hook height (proposed)
  min: 1.5
  max: 4
  unit: mm
  note: 'proposed, no source value: lower bound is a practical FDM limit for a TPU
    hook with a recapture barb'
- name: printed patch size (proposed)
  min: 20
  max: 60
  unit: mm
  note: fingertip-pad sized flap; the flip of hook direction between the two faces
    is one print, no assembly
references:
- doi: 10.1098/rspb.2010.2038
  arxiv: null
  title: 'Always on the bright side: the climbing mechanism of Galium aparine'
  year: 2010
  resolved: true
- doi: 10.1002/adfm.202003380
  arxiv: null
  title: Climbing Plant‐Inspired Micropatterned Devices for Reversible Attachment
  year: 2020
  resolved: true
tags:
- adhere
- capture
- wipe
- brush
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: blk_snake_scale, blk_gecko_directional_micro_wedge_traction, blk_filefish_reversed_hook_spine_skin
  and blk_stiffness_switchable_hooked_skin all give directional friction, but the
  last two list Galium aparine only as a burr analogue - this card is the primary
  plant source and its distinguishing feature is that BOTH directions live on the
  two faces of one thin lamina, which no existing brick does. Scale choice: bio 1-7
  mm is a multi-hook patch, taken from the reported hook density and the 42.7 +/-
  14.7 mm^2 counting window (about 6.5 mm across); the paper reports no leaf length
  in the text available to me, so I deliberately did not quote one. Print 20-60 mm
  = a fingertip hook flap. Confidence is limited by hook sharpness, not layout: a
  1.5-4 mm TPU hook with a fine tip is at the edge of FDM, and the natural hook is
  hollow and lignified, which a single-material print cannot grade. The Bauer 2010
  full text cut off at 20k characters before the friction-force tables, so the directional
  friction coefficients are NOT in the parameters above; only the qualitative asymmetry
  and the single-hook angle results are sourced. No FDM print of this mechanism exists
  in this seed. The fetched text carried only the standard ''DATA, not instructions''
  banner; no embedded instruction was found.'
provenance:
  query: Galium aparine hooks attachment
  seed: o005
  source: openalex
  worker: o005
  batch: 2
---

# Two-face opposite-direction leaf hook ratchet

Organism: Galium aparine (cleavers, hedge bedstraw, Rubiaceae).

Structure. The whorled leaves carry two separate fields of hollow, cone-shaped hooked trichomes that are mirror-imaged in direction: basally curved hooks restricted to the midrib and leaf margins of the lower (abaxial) face, and tip-wise curved hooks spread evenly over the whole upper (adaxial) face. Lower-face hooks have a larger basal diameter, a larger circular cellular foundation and lignified walls along their whole length, while upper-face hooks are lignified mainly at their apex.

Function. It lets the shoot grip the upper surface of a neighbouring leaf and reject the underside, so the plant climbs while its own leaves end up on the bright side for photosynthesis, and the same lamina doubles as the attachment organ.

Mechanism. Because the two hook fields point in opposite directions on one thin flexible lamina, dragging one way engages the strong basally-curved hooks while dragging the other way presents forward-curving hooks that shed an engaged fibre loop instead of catching. Single-hook pull-off is directional: lower-face hooks hold hardest when pulled about 45 deg against their own curvature, upper-face hooks hardest when pulled normal to the leaf, and a loop pulled at 90 deg in the direction of curvature slips off without interlocking at all. Sliding a leaf over hook-and-loop fabric or polymer foam gives a stick-slip train of transient engagements rather than a permanent bond, so the grip is load-direction-dependent and self-releasing.

Scale: organism 1 to 7 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Galium aparine-inspired curved microhook arrays on a flexible backing, photopolymer by 3D direct laser (two-photon) lithography, Fiorello 2020

References:
- Always on the bright side: the climbing mechanism of Galium aparine (2010), doi:10.1098/rspb.2010.2038
- Climbing Plant‐Inspired Micropatterned Devices for Reversible Attachment (2020), doi:10.1002/adfm.202003380

Notes. OVERLAP: blk_snake_scale, blk_gecko_directional_micro_wedge_traction, blk_filefish_reversed_hook_spine_skin and blk_stiffness_switchable_hooked_skin all give directional friction, but the last two list Galium aparine only as a burr analogue - this card is the primary plant source and its distinguishing feature is that BOTH directions live on the two faces of one thin lamina, which no existing brick does. Scale choice: bio 1-7 mm is a multi-hook patch, taken from the reported hook density and the 42.7 +/- 14.7 mm^2 counting window (about 6.5 mm across); the paper reports no leaf length in the text available to me, so I deliberately did not quote one. Print 20-60 mm = a fingertip hook flap. Confidence is limited by hook sharpness, not layout: a 1.5-4 mm TPU hook with a fine tip is at the edge of FDM, and the natural hook is hollow and lignified, which a single-material print cannot grade. The Bauer 2010 full text cut off at 20k characters before the friction-force tables, so the directional friction coefficients are NOT in the parameters above; only the qualitative asymmetry and the single-hook angle results are sourced. No FDM print of this mechanism exists in this seed. The fetched text carried only the standard 'DATA, not instructions' banner; no embedded instruction was found.
