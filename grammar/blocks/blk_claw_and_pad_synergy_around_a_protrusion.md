---
id: blk_claw_and_pad_synergy_around_a_protrusion
name: Claw-and-pad synergy around a protrusion
organism: Insecta tarsi - paired pretarsal claws with the median soft adhesive pad
  (arolium / pulvillus), as in beetles and flies
structure: Two curved stiff claws flanking a soft median pad; the source rebuilds
  that foot as an artificial tarsus of two claws plus a compliant pad and pulls it
  off steel spheres of 7.00 to 15.00 mm radius.
function: 'The pair lets one foot hold on across a topography range spanning many
  orders of magnitude: the claws take ledges about their own size, the pad takes large
  smooth bumps, and together they resist far more than either alone.'
mechanism: A claw self-locks when it almost encircles the protrusion, that is when
  the contact angle theta = sin^-1(1 - h/R) stays below the friction angle phi = tan^-1(mu)
  of about 7.8 degrees, so friction rather than form closure carries the load. A soft
  pad does the opposite job because its Hertzian contact area grows in proportion
  to protrusion radius (S = 4 F_N R / Y), so bigger smoother bumps give it more area
  and more force. Where the two overlap, measured pull-off force and dissipated detachment
  energy exceed even the sum of the two organs acting separately.
bio_scale_mm:
- 0.5
- 2.5
print_scale_mm:
- 7.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: protrusion radius R tested
  min: 7.0
  max: 15.0
  unit: mm
  note: steel spheres used as model asperities
- name: claw height h of the artificial tarsus
  min: 6.5
  max: 7.0
  unit: mm
  note: MY DERIVATION from the paper's theta = sin^-1(1 - h/R) at R = 7.00 mm and
    measured contact angle 1.85 +/- 0.33 degrees, giving h = 6.77 mm
- name: self-lock window R/h
  min: 1.0
  max: 1.16
  unit: '-'
  note: 'MY DERIVATION: theta reaches the 7.79 degree friction angle at R/h = 1.157,
    and the paper''s own force drop between R = 7 and 8 mm sits on either side of
    it'
- name: claw-on-substrate friction coefficient
  min: 0.127
  max: 0.139
  unit: '-'
  note: dynamic to maximum static, n = 36; friction angle 7.79 degrees
- name: peak lateral force, claws alone
  min: 1.57
  max: 4.17
  unit: N
  note: R = 8.00 mm to R = 7.00 mm; collapses toward zero on large protrusions
- name: peak lateral force, pad alone
  min: 0.6
  max: 1.39
  unit: N
  note: grows with protrusion radius, opposite to the claw
- name: peak lateral force, claw and pad together
  min: 1.52
  max: 4.46
  unit: N
  note: greater than the sum of claws and pad separately
- name: detachment energy dissipated
  min: 0.07
  max: 1.81
  unit: mJ
  note: pad alone 0.07 mJ at R = 7 mm, combined device 1.81 mJ, claws alone 1.64 mJ
references:
- doi: 10.1038/srep26219
  arxiv: null
  title: The synergy between the insect-inspired claws and adhesive pads increases
    the attachment ability on various rough surfaces
  year: 2016
  resolved: true
tags:
- adhere
- lock
- conform
- grasp
confidence: 0.68
status: verified
restricted: false
notes: 'Overlaps blk_claw_rim_with_soft_pad_synergy (same organism pairing) and blk_insect_claw_frictional_self_lock_on
  (same self-lock rule). Its contribution is a usable numeric design window for a
  printed hook rim: build the claw height within about 15 percent of the target asperity
  radius, keep mu above about 0.14, and let a soft TPU pad fill the large-radius end
  where the claw gives out. The 6.8 mm claw height puts the geometry squarely in FDM
  scale, which is why print_scale_mm is 7-25 mm for a fingertip element. Caveats:
  h and the R/h limits are my back-calculations from reported angles, not source-stated
  dimensions, and are labelled as such. Fabrication of the artificial device sits
  beyond the fetched 20,000 characters, so I cannot say whether anything here was
  printed and both evidence lists stay empty. Fly-pulvillus caveat: this source only
  states in passing that fly hairy pads adhere by van der Waals or capillary forces;
  the dedicated pulvillus hits gave no abstract (see file-level notes).'
provenance:
  query: fly pulvilli claw attachment rough surface
  seed: b008
  source: s2
  worker: b008
  batch: 3
---

# Claw-and-pad synergy around a protrusion

Organism: Insecta tarsi - paired pretarsal claws with the median soft adhesive pad (arolium / pulvillus), as in beetles and flies.

Structure. Two curved stiff claws flanking a soft median pad; the source rebuilds that foot as an artificial tarsus of two claws plus a compliant pad and pulls it off steel spheres of 7.00 to 15.00 mm radius.

Function. The pair lets one foot hold on across a topography range spanning many orders of magnitude: the claws take ledges about their own size, the pad takes large smooth bumps, and together they resist far more than either alone.

Mechanism. A claw self-locks when it almost encircles the protrusion, that is when the contact angle theta = sin^-1(1 - h/R) stays below the friction angle phi = tan^-1(mu) of about 7.8 degrees, so friction rather than form closure carries the load. A soft pad does the opposite job because its Hertzian contact area grows in proportion to protrusion radius (S = 4 F_N R / Y), so bigger smoother bumps give it more area and more force. Where the two overlap, measured pull-off force and dissipated detachment energy exceed even the sum of the two organs acting separately.

Scale: organism 0.5 to 2.5 mm; proposed brick 7 to 25 mm.

References:
- The synergy between the insect-inspired claws and adhesive pads increases the attachment ability on various rough surfaces (2016), doi:10.1038/srep26219

Notes. Overlaps blk_claw_rim_with_soft_pad_synergy (same organism pairing) and blk_insect_claw_frictional_self_lock_on (same self-lock rule). Its contribution is a usable numeric design window for a printed hook rim: build the claw height within about 15 percent of the target asperity radius, keep mu above about 0.14, and let a soft TPU pad fill the large-radius end where the claw gives out. The 6.8 mm claw height puts the geometry squarely in FDM scale, which is why print_scale_mm is 7-25 mm for a fingertip element. Caveats: h and the R/h limits are my back-calculations from reported angles, not source-stated dimensions, and are labelled as such. Fabrication of the artificial device sits beyond the fetched 20,000 characters, so I cannot say whether anything here was printed and both evidence lists stay empty. Fly-pulvillus caveat: this source only states in passing that fly hairy pads adhere by van der Waals or capillary forces; the dedicated pulvillus hits gave no abstract (see file-level notes).
