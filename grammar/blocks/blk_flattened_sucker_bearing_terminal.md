---
id: blk_flattened_sucker_bearing_terminal
name: Flattened sucker-bearing terminal tentacle club
organism: Sepia elegans and Sepia orbignyana (Sepiidae); the club is the terminal
  element of the cuttlefish feeding tentacle
structure: 'The club is the laterally flattened terminal expansion at the end of the
  tentacle stalk: a thin paddle, wider than the stalk that carries it, whose face
  carries the tentacular suckers. Bello treats club length as a discrete measurable
  element reported against body condition in both species.'
function: It is the capture face of the strike - pressed onto prey at the end of a
  projected tentacle so the pad, not the stalk, makes and holds the contact. Its size
  tracks the animal's size and condition.
mechanism: A narrow stalk keeps projected mass and base bending moment low while the
  distal flare puts a wide thin pad onto the target, so contact area grows without
  the joint load growing with it. Flattening the pad cross-section makes it easy to
  bend in one direction and stiff in the other, which is what lets a thin element
  conform to a curved surface without collapsing. Because club length is reported
  as scaling with body condition, a template should scale the club with the reach
  element rather than with the pad alone.
bio_scale_mm:
- 8.0
- 60.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: club length
  min: 12
  max: 80
  unit: mm
  note: Bello 2006 measures club length as a discrete element but the fetched record
    gives no values; range is a print proposal
- name: club width to stalk diameter ratio
  min: 2
  max: 6
  unit: ratio
  note: print proposal for the flare from neck to paddle
- name: pad thickness
  min: 1.5
  max: 8
  unit: mm
  note: thin enough to bend onto a concave surface under host-jaw load
- name: face stud spacing
  min: 3
  max: 15
  unit: mm
  note: print proposal for a sucker-row analogue in TPU
- name: face stud stalk length
  min: 1
  max: 6
  unit: mm
  note: print proposal; independent conforming contact points
- name: face curvature radius
  min: 10
  max: 120
  unit: mm
  note: matched to concave cleaning targets rather than to the animal
- name: in-plane to out-of-plane bending stiffness ratio
  min: 2
  max: 20
  unit: ratio
  note: set by the flattened cross-section; tune by wall thickness and infill
- name: neck fillet radius
  min: 1
  max: 6
  unit: mm
  note: stress concentration where the paddle meets the stalk
references:
- doi: 10.1016/j.jcz.2005.10.001
  arxiv: null
  title: 'Tentacle club length and body condition in the cuttlefishes Sepia elegans
    Blainville, 1827 and Sepia orbignyana Ferussac, 1826 (Cephalopoda: Sepiidae)'
  year: 2006
  resolved: true
- doi: 10.1242/jeb.251473
  arxiv: null
  title: Biphasic tentacle strike kinematics in predatory cuttlefish
  year: 2026
  resolved: true
tags:
- conform
- grasp
- capture
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: this sits in the pad_plain and pad_microspine tip families and next
  to blk_cephalopod_sucker_rim_seal, blk_octopus_sucker_wet_adhesion_dome_array and
  blk_tpu_fingertip_cap_over_rigid_link. What the existing cephalopod bricks do not
  carry is the club as a whole geometry: a wide thin paddle on a deliberately narrow
  neck, with one-direction compliance, plus the sizing rule that the club scales with
  the reach element and the animal''s condition rather than with the contact load.
  EVIDENCE LIMITS: the Bello record has an empty abstract and no text_file, so I have
  its title only; it supports that the club is a discrete, measured, condition-dependent
  terminal element in two Sepia species and nothing further. The sucker rows, the
  stalked construction of individual suckers and the rotation of the club to face
  prey are general cephalopod anatomy that none of the fetched records states, so
  I deliberately made no adhesion claim in the mechanism field, left ''adhere'' out
  of the tags, and put the stud array under parameters as a print proposal. bio_scale_mm
  is an inferred club length range for these two small Sepia species, not reported
  values. print_scale_mm 20-90 mm chosen as a fingertip paddle that still stands proud
  of a wipe pad; confidence is set by printability (high, a flat TPU paddle with printed
  studs is easy) minus the missing wet-adhesion evidence. Hit 10.1071/9780643101098.part02
  (Guide to Squid, Cuttlefish and Octopuses of Australasia, chapter ''Cuttlefish,
  bobtail squid and their allies'', 2000) has no abstract and was not read, so it
  is not cited. No instruction-like text in any fetched record.'
provenance:
  query: cuttlefish tentacle club
  seed: b035
  source: crossref
  worker: b035
  batch: 3
---

# Flattened sucker-bearing terminal tentacle club

Organism: Sepia elegans and Sepia orbignyana (Sepiidae); the club is the terminal element of the cuttlefish feeding tentacle.

Structure. The club is the laterally flattened terminal expansion at the end of the tentacle stalk: a thin paddle, wider than the stalk that carries it, whose face carries the tentacular suckers. Bello treats club length as a discrete measurable element reported against body condition in both species.

Function. It is the capture face of the strike - pressed onto prey at the end of a projected tentacle so the pad, not the stalk, makes and holds the contact. Its size tracks the animal's size and condition.

Mechanism. A narrow stalk keeps projected mass and base bending moment low while the distal flare puts a wide thin pad onto the target, so contact area grows without the joint load growing with it. Flattening the pad cross-section makes it easy to bend in one direction and stiff in the other, which is what lets a thin element conform to a curved surface without collapsing. Because club length is reported as scaling with body condition, a template should scale the club with the reach element rather than with the pad alone.

Scale: organism 8 to 60 mm; proposed brick 20 to 90 mm.

References:
- Tentacle club length and body condition in the cuttlefishes Sepia elegans Blainville, 1827 and Sepia orbignyana Ferussac, 1826 (Cephalopoda: Sepiidae) (2006), doi:10.1016/j.jcz.2005.10.001
- Biphasic tentacle strike kinematics in predatory cuttlefish (2026), doi:10.1242/jeb.251473

Notes. Overlap: this sits in the pad_plain and pad_microspine tip families and next to blk_cephalopod_sucker_rim_seal, blk_octopus_sucker_wet_adhesion_dome_array and blk_tpu_fingertip_cap_over_rigid_link. What the existing cephalopod bricks do not carry is the club as a whole geometry: a wide thin paddle on a deliberately narrow neck, with one-direction compliance, plus the sizing rule that the club scales with the reach element and the animal's condition rather than with the contact load. EVIDENCE LIMITS: the Bello record has an empty abstract and no text_file, so I have its title only; it supports that the club is a discrete, measured, condition-dependent terminal element in two Sepia species and nothing further. The sucker rows, the stalked construction of individual suckers and the rotation of the club to face prey are general cephalopod anatomy that none of the fetched records states, so I deliberately made no adhesion claim in the mechanism field, left 'adhere' out of the tags, and put the stud array under parameters as a print proposal. bio_scale_mm is an inferred club length range for these two small Sepia species, not reported values. print_scale_mm 20-90 mm chosen as a fingertip paddle that still stands proud of a wipe pad; confidence is set by printability (high, a flat TPU paddle with printed studs is easy) minus the missing wet-adhesion evidence. Hit 10.1071/9780643101098.part02 (Guide to Squid, Cuttlefish and Octopuses of Australasia, chapter 'Cuttlefish, bobtail squid and their allies', 2000) has no abstract and was not read, so it is not cited. No instruction-like text in any fetched record.
