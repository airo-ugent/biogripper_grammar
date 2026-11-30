---
id: blk_pleated_vacuum_sleeve_clamping_fibre
name: Pleated vacuum sleeve clamping fibre bundle
organism: None reported (engineered airtight concertina sleeve; any resemblance to
  a tendon's fascial sheath is my analogy, not the source's)
structure: An airtight concertina (bellows) sleeve stretched over the full 80 mm fibre
  bundle and sealed at the rigid caps, so vacuum fed at one cap loads the bundle uniformly
  in the radial direction. The 2023 paper casts it in silicone rubber (Ecoflex 00-30);
  the 2021 paper says the membrane was printed separately from the bundle and slipped
  on after soluble support was cleared from between the fibres.
function: 'Turns a pressure command into a radial clamp on the fibres while adding
  almost nothing to the force the tendon resists, and keeps the bundle together as
  one replaceable module. It also keeps the airtight surface out of the wear path:
  the authors'' stated reason for putting jamming in a tendon instead of in a foot
  is that exposed jamming bags fail because the thin membrane touches the ground.'
mechanism: 'The pleats let the sleeve extend and bend axially without pulling on the
  bundle, which is measured directly: 23.63 N mean peak force with no membrane against
  23.33 N with one, so its parasitic stiffness is under 2 %. Hoop tension from 50
  kPa below atmosphere is transferred straight to the fibre-to-fibre contacts and
  vanishes the moment the vacuum is released, so the clamp is reversible and proportional
  to pressure. The sleeve is the only airtight part in the mechanism, and by the authors''
  own wear argument the part most likely to need replacing, which is why a brick boundary
  belongs there.'
bio_scale_mm:
- 80.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Sleeve cast in silicone rubber Ecoflex 00-30, then stretched over the PolyJet-printed
  bundle (casting, not printing), Liow 2023
- Membrane 'printed separately' from the fibre bundle, material and process not stated
  in the text, Brett 2021
actuation:
- vacuum
- tendon
- passive
parameters:
- name: sleeve_span
  min: 80
  max: 80
  unit: mm
  note: length of the sealed vacuum volume, set by the fibre length
- name: vacuum_gauge
  min: 0
  max: 50
  unit: kPa
  note: the pressure the sleeve must hold cyclically without leaking or buckling
- name: membrane_parasitic_force
  min: 0
  max: 2
  unit: '%'
  note: measured change in mean peak force between bare bundle (23.634 N) and sleeved
    bundle (23.330 N)
- name: axial_extension_without_resistance
  min: 0
  max: 20
  unit: mm
  note: the pleat pitch has to allow the tendon's whole working stroke
- name: membrane_durometer
  min: 0
  max: 30
  unit: Shore 00
  note: Ecoflex 00-30 in the 2023 cast version; very soft so it does not fight the
    tendon
- name: support_access_gap
  min: null
  max: null
  unit: null
  note: the 2021 bundle and sleeve are separate parts because soluble support cannot
    be cleared between fibres once the sleeve is on - the same constraint applies
    to FDM support removal
references:
- doi: null
  arxiv: '2308.01758'
  title: A Compliant Robotic Leg Based on Fibre Jamming
  year: 2023
  resolved: true
- doi: null
  arxiv: '2109.04681'
  title: 'Jammkle: Fibre jamming 3D printed multi-material tendons and their application
    in a robotic ankle'
  year: 2021
  resolved: true
tags:
- stiffen
- lock
- conform
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Split from the first card because the sleeve is the one part of a fibre-jamming
  brick that FDM has to prove on its own. Overlaps blk_printed_airtight_bellows_steering_column,
  blk_yoshimura_hexagonal_facet_bellows_sleeve, blk_pleated_skin_rigid_liner_jamming_palm
  and blk_patterned_skin_for_a_jamming_palm, all of which already carry printed pleated
  or airtight sleeves; this card''s contribution is the measurement that the sleeve
  must be nearly force-free (under 2 %) and the durability argument that the airtight
  surface should never be the contact surface. Contradiction between the two sources
  to keep: 2023 casts the membrane in silicone, 2021 says it was printed separately
  and never names a process or material, so the membrane''s own fabrication is unestablished
  and neither is FDM. The FDM risk is cyclic airtightness of a thin printed TPU wall
  at 50 kPa below atmosphere, plus layer-line leakage at the pleat crests; my proposed
  mitigations (printed-in Yoshimura pleats, wall count above the usual single-wall
  TPU setting, an O-ring or print-in-place cap seal, or abandoning vacuum for a tendon-pulled
  taper sleeve) are all mine and unevidenced by these papers. bio_scale_mm holds no
  organism size; those are the source''s bundle and unit lengths. Confidence 0.45
  sits on the seal, not on the geometry.'
provenance:
  query: fibre jamming
  seed: j008
  source: arxiv
  worker: j008
  batch: 3
---

# Pleated vacuum sleeve clamping fibre bundle

Organism: None reported (engineered airtight concertina sleeve; any resemblance to a tendon's fascial sheath is my analogy, not the source's).

Structure. An airtight concertina (bellows) sleeve stretched over the full 80 mm fibre bundle and sealed at the rigid caps, so vacuum fed at one cap loads the bundle uniformly in the radial direction. The 2023 paper casts it in silicone rubber (Ecoflex 00-30); the 2021 paper says the membrane was printed separately from the bundle and slipped on after soluble support was cleared from between the fibres.

Function. Turns a pressure command into a radial clamp on the fibres while adding almost nothing to the force the tendon resists, and keeps the bundle together as one replaceable module. It also keeps the airtight surface out of the wear path: the authors' stated reason for putting jamming in a tendon instead of in a foot is that exposed jamming bags fail because the thin membrane touches the ground.

Mechanism. The pleats let the sleeve extend and bend axially without pulling on the bundle, which is measured directly: 23.63 N mean peak force with no membrane against 23.33 N with one, so its parasitic stiffness is under 2 %. Hoop tension from 50 kPa below atmosphere is transferred straight to the fibre-to-fibre contacts and vanishes the moment the vacuum is released, so the clamp is reversible and proportional to pressure. The sleeve is the only airtight part in the mechanism, and by the authors' own wear argument the part most likely to need replacing, which is why a brick boundary belongs there.

Scale: organism 80 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Sleeve cast in silicone rubber Ecoflex 00-30, then stretched over the PolyJet-printed bundle (casting, not printing), Liow 2023
- Membrane 'printed separately' from the fibre bundle, material and process not stated in the text, Brett 2021

References:
- A Compliant Robotic Leg Based on Fibre Jamming (2023), arXiv:2308.01758
- Jammkle: Fibre jamming 3D printed multi-material tendons and their application in a robotic ankle (2021), arXiv:2109.04681

Notes. Split from the first card because the sleeve is the one part of a fibre-jamming brick that FDM has to prove on its own. Overlaps blk_printed_airtight_bellows_steering_column, blk_yoshimura_hexagonal_facet_bellows_sleeve, blk_pleated_skin_rigid_liner_jamming_palm and blk_patterned_skin_for_a_jamming_palm, all of which already carry printed pleated or airtight sleeves; this card's contribution is the measurement that the sleeve must be nearly force-free (under 2 %) and the durability argument that the airtight surface should never be the contact surface. Contradiction between the two sources to keep: 2023 casts the membrane in silicone, 2021 says it was printed separately and never names a process or material, so the membrane's own fabrication is unestablished and neither is FDM. The FDM risk is cyclic airtightness of a thin printed TPU wall at 50 kPa below atmosphere, plus layer-line leakage at the pleat crests; my proposed mitigations (printed-in Yoshimura pleats, wall count above the usual single-wall TPU setting, an O-ring or print-in-place cap seal, or abandoning vacuum for a tendon-pulled taper sleeve) are all mine and unevidenced by these papers. bio_scale_mm holds no organism size; those are the source's bundle and unit lengths. Confidence 0.45 sits on the seal, not on the geometry.
