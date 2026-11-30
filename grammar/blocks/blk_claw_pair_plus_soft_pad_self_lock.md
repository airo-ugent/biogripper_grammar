---
id: blk_claw_pair_plus_soft_pad_self_lock
name: Claw pair plus soft pad self-lock
organism: Clawed insects with smooth tarsal pads, e.g. leaf beetle (Chrysomelidae);
  paired tarsal claws plus arolial/pulvillar adhesive pads
structure: Two stiff curved claws flanking a soft smooth pad on the same tarsal tip.
  The claw height h and tip radius r_tip set the largest surface bump the pair can
  straddle; the pad conforms to whatever the claws cannot reach.
function: Keeps the animal attached on substrates whose protrusions span many orders
  of magnitude, from leaf wax to tree bark, on inclines, vertical and inverted. Claws
  dominate on bumps comparable to or smaller than the claw; the pad carries the load
  on large or smooth ones.
mechanism: A claw self-locks by friction while its contact angle theta = asin(1 -
  h/R) on a protrusion of radius R stays below the friction angle phi = atan(mu_s);
  with R only slightly larger than h the angle is ~1.85 deg against a 7.79 deg friction
  angle, so the hook cannot slip off until the claw or the bump fails. Past R ~ 8
  mm the contact angle exceeds phi, locking fails and claw force collapses, while
  the pad's Hertzian contact area (S = 4 F_N R / Y*) grows in proportion to R, so
  the two organs hand the load over instead of merely adding. Measured together they
  beat claw alone, pad alone and their arithmetic sum.
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: protrusion_radius_mm
  min: 7
  max: 15
  unit: mm
  note: steel sphere radii tested; claw force collapses and pad force grows across
    exactly this range (Song 2016)
- name: protrusion_radius_over_claw_height
  min: 1.0
  max: 2.2
  unit: '-'
  note: R/h ~ 1 is the self-lock sweet spot; theta = asin(1 - h/R) must stay below
    phi = 7.79 deg, and R/h < 1 means the claw fully encircles the bump
- name: implied_claw_height_mm
  min: 6.5
  max: 7.2
  unit: mm
  note: h back-calculated from R = 7.00 mm and theta = 1.85 +/- 0.33 deg for the artificial
    device, using the source's own relation; the biological claw height is only a
    symbol in the text
- name: friction_coefficient
  min: 0.127
  max: 0.139
  unit: '-'
  note: dynamic mu_d = 0.127 +/- 0.016 and maximum static mu_s = 0.139 +/- 0.018,
    n = 36, P = 0.034 (Song 2016); sets the friction angle that the printed prong
    material must exceed
- name: contact_angle_deg
  min: 1.85
  max: 90
  unit: deg
  note: grows monotonically with protrusion radius; 90 deg is the flat-plane limit
    where only the pad works
- name: prong_spacing_mm
  min: 4
  max: 12
  unit: mm
  note: proposed so the pair straddles a 14-30 mm rod, rail or tubular frame section;
    not a value from the source
- name: pad_standoff_behind_prongs_mm
  min: 0.5
  max: 2.5
  unit: mm
  note: proposed protrusion of the soft pad past the rigid hook tips, so the pad only
    loads after the hooks seat; not reported
references:
- doi: 10.1038/srep26219
  arxiv: null
  title: The synergy between the insect-inspired claws and adhesive pads increases
    the attachment ability on various rough surfaces
  year: 2016
  resolved: true
- doi: 10.1088/1748-3190/ac78b5
  arxiv: null
  title: A robotic leg inspired from an insect leg
  year: 2022
  resolved: true
tags:
- adhere
- grasp
- lock
- conform
- wipe
confidence: 0.65
status: verified
restricted: false
notes: 'All measured values from Song 2016 (lateral / normal peak force, and dissipated
  detachment energy): claw 4.17 +/- 0.47 N / -0.49 +/- 0.13 N at R = 7.00 mm; claw
  1.57 +/- 0.19 N at R = 8.00 mm (normal sign 60% positive, 40% negative); pad 0.60
  +/- 0.11 N / -0.16 +/- 0.05 N at R = 7.00 mm rising to 1.39 +/- 0.13 N / -0.39 +/-
  0.06 N at R = 15.00 mm; combined device 4.46 +/- 0.74 N / -0.71 +/- 0.31 N at R
  = 7.00 mm falling to 1.52 +/- 0.16 N at R = 15.00 mm. Dissipated energy at R = 7.00
  mm: claw 1.64 +/- 0.32 mJ, combined 1.81 +/- 0.57 mJ, pad 0.07 +/- 0.02 mJ; at R
  = 15.00 mm: claw 0.02 +/- 0.01 mJ, combined 0.29 +/- 0.05 mJ, pad 0.26 +/- 0.02
  mJ. mu_s max 0.139 +/- 0.018, mu_d 0.127 +/- 0.016 (n = 36), friction angle 7.79
  deg, real vs analytical contact angle agreeing to <5%. NO PRINT EVIDENCE AT ALL
  for the artificial device - the stored text ends before Materials and Methods and
  contains no fabrication statement, so both evidence lists are empty; the geometry
  is however trivially FDM-able (two rigid PETG/PLA prongs plus a moulded-or-printed
  TPU pad between them), which is why confidence is 0.65 rather than lower. Bio scale
  0.5-3 mm is NOT from this source (it gives h and r_tip only as symbols); it is the
  claw-bearing tarsus scale taken from Tran-Ngoc 2022 (20 mm artificial tarsus at
  8x beetle trajectory). Caveat worth flagging for the curator: capillary adhesion
  of a real arolium does not scale to a 20 mm printed pad, so the printed brick gets
  the geometric self-lock (which does scale, since it is set by R/h and mu) but the
  pad term contributes soft-contact friction, not wet adhesion. Overlaps: pad_plain/pad_core
  own the soft pad, pad_microspine owns the hooked spines in a soft pad, pad_tread
  owns the friction face - this card''s distinct content is the sizing rule theta
  < atan(mu) that links prong inner height to the rod/ridge radius it can hold, which
  is the design equation for gripping and wiping curved and concave surfaces. Sibling
  adhesion/friction classes are already covered by pad_tread and pad_microspine; this
  is the insect-claw entry for the same territory.'
provenance:
  query: beetle claw inspired robot
  seed: c030
  source: openalex
  worker: c030
  batch: 4
---

# Claw pair plus soft pad self-lock

Organism: Clawed insects with smooth tarsal pads, e.g. leaf beetle (Chrysomelidae); paired tarsal claws plus arolial/pulvillar adhesive pads.

Structure. Two stiff curved claws flanking a soft smooth pad on the same tarsal tip. The claw height h and tip radius r_tip set the largest surface bump the pair can straddle; the pad conforms to whatever the claws cannot reach.

Function. Keeps the animal attached on substrates whose protrusions span many orders of magnitude, from leaf wax to tree bark, on inclines, vertical and inverted. Claws dominate on bumps comparable to or smaller than the claw; the pad carries the load on large or smooth ones.

Mechanism. A claw self-locks by friction while its contact angle theta = asin(1 - h/R) on a protrusion of radius R stays below the friction angle phi = atan(mu_s); with R only slightly larger than h the angle is ~1.85 deg against a 7.79 deg friction angle, so the hook cannot slip off until the claw or the bump fails. Past R ~ 8 mm the contact angle exceeds phi, locking fails and claw force collapses, while the pad's Hertzian contact area (S = 4 F_N R / Y*) grows in proportion to R, so the two organs hand the load over instead of merely adding. Measured together they beat claw alone, pad alone and their arithmetic sum.

Scale: organism 0.5 to 3 mm; proposed brick 20 to 45 mm.

References:
- The synergy between the insect-inspired claws and adhesive pads increases the attachment ability on various rough surfaces (2016), doi:10.1038/srep26219
- A robotic leg inspired from an insect leg (2022), doi:10.1088/1748-3190/ac78b5

Notes. All measured values from Song 2016 (lateral / normal peak force, and dissipated detachment energy): claw 4.17 +/- 0.47 N / -0.49 +/- 0.13 N at R = 7.00 mm; claw 1.57 +/- 0.19 N at R = 8.00 mm (normal sign 60% positive, 40% negative); pad 0.60 +/- 0.11 N / -0.16 +/- 0.05 N at R = 7.00 mm rising to 1.39 +/- 0.13 N / -0.39 +/- 0.06 N at R = 15.00 mm; combined device 4.46 +/- 0.74 N / -0.71 +/- 0.31 N at R = 7.00 mm falling to 1.52 +/- 0.16 N at R = 15.00 mm. Dissipated energy at R = 7.00 mm: claw 1.64 +/- 0.32 mJ, combined 1.81 +/- 0.57 mJ, pad 0.07 +/- 0.02 mJ; at R = 15.00 mm: claw 0.02 +/- 0.01 mJ, combined 0.29 +/- 0.05 mJ, pad 0.26 +/- 0.02 mJ. mu_s max 0.139 +/- 0.018, mu_d 0.127 +/- 0.016 (n = 36), friction angle 7.79 deg, real vs analytical contact angle agreeing to <5%. NO PRINT EVIDENCE AT ALL for the artificial device - the stored text ends before Materials and Methods and contains no fabrication statement, so both evidence lists are empty; the geometry is however trivially FDM-able (two rigid PETG/PLA prongs plus a moulded-or-printed TPU pad between them), which is why confidence is 0.65 rather than lower. Bio scale 0.5-3 mm is NOT from this source (it gives h and r_tip only as symbols); it is the claw-bearing tarsus scale taken from Tran-Ngoc 2022 (20 mm artificial tarsus at 8x beetle trajectory). Caveat worth flagging for the curator: capillary adhesion of a real arolium does not scale to a 20 mm printed pad, so the printed brick gets the geometric self-lock (which does scale, since it is set by R/h and mu) but the pad term contributes soft-contact friction, not wet adhesion. Overlaps: pad_plain/pad_core own the soft pad, pad_microspine owns the hooked spines in a soft pad, pad_tread owns the friction face - this card's distinct content is the sizing rule theta < atan(mu) that links prong inner height to the rod/ridge radius it can hold, which is the design equation for gripping and wiping curved and concave surfaces. Sibling adhesion/friction classes are already covered by pad_tread and pad_microspine; this is the insect-claw entry for the same territory.
