---
id: blk_expand_to_protrude_setae_traction_anchor
name: Expand-to-protrude setae traction anchor
organism: Lumbricus terrestris (nightcrawler), the four pairs of retractable setae
  on the ventral and lateral walls of one metamere
structure: Setae are stiff microscopic bristles let into the body wall of each metamere;
  in a crawling nightcrawler they occur in four ventral and lateral pairs only, whereas
  most purely geophagous earthworms carry a full ring of setae around every segment.
  Ge et al. build the analogue as two extremal silicone-rubber actuators that expand
  and contract inside hard 3D-printed smooth casings, held by elastomeric O-rings,
  with a single central linear actuator playing the role of the longitudinal muscle.
function: 'Traction: an anchored metamere cannot slip, so the worm can pull adjacent
  segments forward or push them back without losing ground, above ground and inside
  a burrow. In the robot the same switching is what makes crawling possible at all,
  and the authors prove with a controllability argument that with zero friction no
  input can move the centre of mass.'
mechanism: 'When the longitudinal muscle contracts the metamere expands radially,
  and that radial expansion drives the setae out into the substratum; when the circular
  muscle contracts the segment narrows and the setae lift clear, letting it slide
  forward. The robot does not move bristles: inflating the sleeve pushes its high-friction
  silicone surface down onto the ground, deflating withdraws it so that only the low-friction
  machined edges of the hard casing touch, which switches the contact coefficient
  between a low and a high value while the normal load stays essentially constant.
  The two anchors alternate, one holding while the central actuator shifts the body.'
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Extremal friction-switching anchor casings described only as a hard 3D-printed smooth
  casing around a silicone-rubber sleeve; filament or resin process not stated in
  the portion of the paper I could read, Ge, Calderon and Perez-Arancibia 2017 (arXiv
  1707.04084)
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: setae_pairs_per_metamere
  min: 4
  max: 4
  unit: pairs
  note: ventral and lateral only in nightcrawlers; ring arrangement in geophagous
    species
- name: contact_state_low_friction
  min: null
  max: null
  unit: null
  note: hard smooth casing edge only; the paper's own bracket runs from Teflon-on-steel
    at the low end to rubber-on-something at the high end, but the numeric values
    are missing from the text I received
- name: contact_state_high_friction
  min: null
  max: null
  unit: null
  note: silicone-rubber sleeve wall pressed onto the substrate
- name: anchor_normal_force_N
  min: null
  max: null
  unit: N
  note: modelled as m g per anchor block; friction is modulated through the normal
    force and the coefficient
- name: anchor_force_from_pressure
  min: null
  max: null
  unit: N
  note: driving force estimated as internal pressure times constant actuator cross-sectional
    area, eq. 1 of the paper
- name: protrusion_clearance_mm
  min: null
  max: null
  unit: mm
  note: radial gap the sleeve must bulge through the casing to reach the ground; not
    given in the text I received
- name: protrusion_time_over_stride_period
  min: null
  max: null
  unit: null
  note: the paper defines stride length, protrusion time, stance time and stride period
    as the four gait variables; no values in the portion I read
- name: metamere_count
  min: 2
  max: 2
  unit: segments
  note: the prototype is an abstracted two-metamere worm
references:
- doi: null
  arxiv: '1707.04084'
  title: An Earthworm-Inspired Soft Crawling Robot Controlled by Friction
  year: 2017
  resolved: true
- doi: 10.1007/978-3-032-07448-5_15
  arxiv: '2511.01347'
  title: Design and development of an electronics-free earthworm robot
  year: 2025
  resolved: true
tags:
- lock
- conform
- wipe
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the printed brick would sit next to pad_tread (its directional faces
  give a passive one-way friction bias) and pad_plain (material and infill choices
  set the friction face); this card differs because friction is switched actively
  rather than being fixed by geometry, so it is a candidate for a new anchor or brake
  function on a wiping pad: press and grip on one half of the stroke, lift and glide
  on the other, which is how a squeegee avoids dragging grit backwards. Also overlaps
  host_jaw in that it needs a rigid shell around a soft bulging element. FDM STATUS:
  deliberately empty. The anchor sleeve is silicone, not printable, and the casing''s
  print process is not named in the 20,000-character text I had, so per the batch
  rule the FDM list is blank and the casing is listed under other_print_evidence instead;
  a printable version, a rigid PETG ring sliding over a TPU sleeve or the reverse,
  is my proposal and not the paper''s. MEASURED VALUES reported by the sources for
  this mechanism: the friction-coefficient bracket runs from Teflon on steel up to
  rubber on an unnamed surface (the numeric values are lost in the text extraction,
  only the material pair names survive), the driving force model is pressure times
  constant cross-sectional area, and the friction force model is coefficient times
  m g. A printed brick can be tested as a binary friction pad on a force gauge, which
  would give the missing numbers. bio_scale_mm [5, 30] is a flagged placeholder: no
  source I read gives a size for a nightcrawler metamere or its setal band; the bracket
  is my guess for the functional unit, one segment''s setal group, and should not
  be quoted. print_scale_mm 15 to 45 mm chosen to fit a fingertip anchor pad within
  the library''s existing 8 to 40 mm pad bodies. RISK: a bulging sleeve inside a ring
  will walk out of the ring under repeated strokes unless the O-ring preload of the
  original design is copied in printed TPU.'
provenance:
  query: earthworm robot
  seed: c018
  source: arxiv
  worker: c018
  batch: 4
---

# Expand-to-protrude setae traction anchor

Organism: Lumbricus terrestris (nightcrawler), the four pairs of retractable setae on the ventral and lateral walls of one metamere.

Structure. Setae are stiff microscopic bristles let into the body wall of each metamere; in a crawling nightcrawler they occur in four ventral and lateral pairs only, whereas most purely geophagous earthworms carry a full ring of setae around every segment. Ge et al. build the analogue as two extremal silicone-rubber actuators that expand and contract inside hard 3D-printed smooth casings, held by elastomeric O-rings, with a single central linear actuator playing the role of the longitudinal muscle.

Function. Traction: an anchored metamere cannot slip, so the worm can pull adjacent segments forward or push them back without losing ground, above ground and inside a burrow. In the robot the same switching is what makes crawling possible at all, and the authors prove with a controllability argument that with zero friction no input can move the centre of mass.

Mechanism. When the longitudinal muscle contracts the metamere expands radially, and that radial expansion drives the setae out into the substratum; when the circular muscle contracts the segment narrows and the setae lift clear, letting it slide forward. The robot does not move bristles: inflating the sleeve pushes its high-friction silicone surface down onto the ground, deflating withdraws it so that only the low-friction machined edges of the hard casing touch, which switches the contact coefficient between a low and a high value while the normal load stays essentially constant. The two anchors alternate, one holding while the central actuator shifts the body.

Scale: organism 5 to 30 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Extremal friction-switching anchor casings described only as a hard 3D-printed smooth casing around a silicone-rubber sleeve; filament or resin process not stated in the portion of the paper I could read, Ge, Calderon and Perez-Arancibia 2017 (arXiv 1707.04084)

References:
- An Earthworm-Inspired Soft Crawling Robot Controlled by Friction (2017), arXiv:1707.04084
- Design and development of an electronics-free earthworm robot (2025), doi:10.1007/978-3-032-07448-5_15

Notes. OVERLAP: the printed brick would sit next to pad_tread (its directional faces give a passive one-way friction bias) and pad_plain (material and infill choices set the friction face); this card differs because friction is switched actively rather than being fixed by geometry, so it is a candidate for a new anchor or brake function on a wiping pad: press and grip on one half of the stroke, lift and glide on the other, which is how a squeegee avoids dragging grit backwards. Also overlaps host_jaw in that it needs a rigid shell around a soft bulging element. FDM STATUS: deliberately empty. The anchor sleeve is silicone, not printable, and the casing's print process is not named in the 20,000-character text I had, so per the batch rule the FDM list is blank and the casing is listed under other_print_evidence instead; a printable version, a rigid PETG ring sliding over a TPU sleeve or the reverse, is my proposal and not the paper's. MEASURED VALUES reported by the sources for this mechanism: the friction-coefficient bracket runs from Teflon on steel up to rubber on an unnamed surface (the numeric values are lost in the text extraction, only the material pair names survive), the driving force model is pressure times constant cross-sectional area, and the friction force model is coefficient times m g. A printed brick can be tested as a binary friction pad on a force gauge, which would give the missing numbers. bio_scale_mm [5, 30] is a flagged placeholder: no source I read gives a size for a nightcrawler metamere or its setal band; the bracket is my guess for the functional unit, one segment's setal group, and should not be quoted. print_scale_mm 15 to 45 mm chosen to fit a fingertip anchor pad within the library's existing 8 to 40 mm pad bodies. RISK: a bulging sleeve inside a ring will walk out of the ring under repeated strokes unless the O-ring preload of the original design is copied in printed TPU.
