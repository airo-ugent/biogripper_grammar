---
id: blk_wrinkled_anisotropic_vine_robot_skin
name: Wrinkled anisotropic vine-robot skin sleeve
organism: Climbing vine shoots (Vitaceae/Cucurbitaceae type stem); body part the elongating
  stem cortex on one side of the shoot. The source calls the robot vine-inspired and
  names no species
structure: A tubular body skin that is a composite with fine wrinkles or ribs running
  around its circumference, so it stretches far along the tube axis and almost not
  at all in hoop direction. Inner laminate plies can be pressed together to jam the
  wall after the fact.
function: In the shoot, lengthening one side of the circumference more than the other
  curves the axis toward a support, so the plant climbs with no rigid backbone. In
  the robot this steers a soft tube into tight curvatures while it still pushes large
  forces on the environment, instead of the two fighting each other.
mechanism: Because the skin takes essentially no hoop strain, pressurising the tube
  inflates nothing axially useless; extending one side of the skin about a circumference
  that stays fixed bends the axis, so body pressure and steering are compatible. The
  wrinkles give that axial extension reversibly, and controlled layer jamming of the
  plies turns the steered shape into a load-carrying one. The abstract reports elastic
  moduli differing by about 400x in orthogonal directions, with over 120% axial and
  only 3% circumferential strain.
bio_scale_mm:
- 2.0
- 30.0
print_scale_mm:
- 20.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: axial strain capability
  min: 20
  max: 120
  unit: '%'
  note: 'source value: the film stretches over 120% axially'
- name: circumferential strain limit
  min: 0
  max: 3
  unit: '%'
  note: 'source value: only 3% circumferentially'
- name: orthogonal modulus ratio
  min: 100
  max: 400
  unit: '-'
  note: 'source value: moduli 400x different in the two directions; lower bound my
    proposal for a weaker print'
- name: wrinkle or rib pitch
  min: 0.4
  max: 3
  unit: mm
  note: printed proposal; sets how the hoop direction is made stiff in one TPU print
- name: skin wall thickness
  min: 0.2
  max: 1.2
  unit: mm
  note: printed proposal; FDM minimum for a pressurised patterned tube
- name: sleeve inner diameter
  min: 15
  max: 45
  unit: mm
  note: printed proposal; finger or wrist bore of a cobot gripper
- name: sleeve length
  min: 40
  max: 140
  unit: mm
  note: printed proposal; one to two segments of a continuum finger
- name: jamming laminate count
  min: 2
  max: 8
  unit: plies
  note: printed proposal; the abstract cites controlled layer jamming without a count
references:
- doi: 10.1109/icra57147.2024.10610845
  arxiv: '2310.00851'
  title: High-curvature, high-force, vine robot for inspection
  year: 2023
  resolved: true
tags:
- reach
- conform
- stiffen
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Abstract-only: this entry has no text_file, so the film''s own manufacturing
  route is unknown to me and both evidence lists are empty rather than guessed. bio_scale_mm
  [2,30] is my typical vine-stem diameter, not a source figure. print_scale_mm 20-100
  mm is a printed sleeve around a continuum finger or wrist, i.e. gripper scale with
  the wrinkle pitch dropped to sub-millimetre FDM range. Overlaps: ''Circumnutation
  by one-sided growth'' (same biological idea, differential one-side lengthening,
  but no structure), ''Twist-to-wrap inextensible fabric sleeve'', ''FDM-printed TPU
  woven fabric skin'' and ''Overlapping laminate layer-jamming sheath'' (hoop-inextensible
  / laminate-jamming skins), ''Octopoda crossed muscle lamellae in an inextensible
  skin''. What this card adds is a quantified anisotropy target (400x, 120% axial
  vs 3% hoop) and the design rule that steering and body pressure should not work
  against each other - useful for a printed scraping finger that must bend in one
  plane only. FDM route I would try: anisotropic ridged TPU sleeve, untested by the
  source, which is why confidence is moderate.'
provenance:
  query: plant-inspired robot
  seed: b023
  source: arxiv
  worker: b023
  batch: 3
---

# Wrinkled anisotropic vine-robot skin sleeve

Organism: Climbing vine shoots (Vitaceae/Cucurbitaceae type stem); body part the elongating stem cortex on one side of the shoot. The source calls the robot vine-inspired and names no species.

Structure. A tubular body skin that is a composite with fine wrinkles or ribs running around its circumference, so it stretches far along the tube axis and almost not at all in hoop direction. Inner laminate plies can be pressed together to jam the wall after the fact.

Function. In the shoot, lengthening one side of the circumference more than the other curves the axis toward a support, so the plant climbs with no rigid backbone. In the robot this steers a soft tube into tight curvatures while it still pushes large forces on the environment, instead of the two fighting each other.

Mechanism. Because the skin takes essentially no hoop strain, pressurising the tube inflates nothing axially useless; extending one side of the skin about a circumference that stays fixed bends the axis, so body pressure and steering are compatible. The wrinkles give that axial extension reversibly, and controlled layer jamming of the plies turns the steered shape into a load-carrying one. The abstract reports elastic moduli differing by about 400x in orthogonal directions, with over 120% axial and only 3% circumferential strain.

Scale: organism 2 to 30 mm; proposed brick 20 to 100 mm.

References:
- High-curvature, high-force, vine robot for inspection (2023), doi:10.1109/icra57147.2024.10610845

Notes. Abstract-only: this entry has no text_file, so the film's own manufacturing route is unknown to me and both evidence lists are empty rather than guessed. bio_scale_mm [2,30] is my typical vine-stem diameter, not a source figure. print_scale_mm 20-100 mm is a printed sleeve around a continuum finger or wrist, i.e. gripper scale with the wrinkle pitch dropped to sub-millimetre FDM range. Overlaps: 'Circumnutation by one-sided growth' (same biological idea, differential one-side lengthening, but no structure), 'Twist-to-wrap inextensible fabric sleeve', 'FDM-printed TPU woven fabric skin' and 'Overlapping laminate layer-jamming sheath' (hoop-inextensible / laminate-jamming skins), 'Octopoda crossed muscle lamellae in an inextensible skin'. What this card adds is a quantified anisotropy target (400x, 120% axial vs 3% hoop) and the design rule that steering and body pressure should not work against each other - useful for a printed scraping finger that must bend in one plane only. FDM route I would try: anisotropic ridged TPU sleeve, untested by the source, which is why confidence is moderate.
