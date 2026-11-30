---
id: blk_locust_ventral_valve_wedge_anchor
name: Locust ventral valve wedge anchor
organism: Acrididae locust, female (species not named in the abstract I read)
structure: The second, ventral pair of sclerotized valves of the egg-laying organ,
  described in the source as being plugged into the tunnel as a wedge while the dorsal
  pair cuts the tunnel ahead of it. It is a short tapered plate set that seats against
  the bore it has just opened.
function: It holds the bore so the digging pair has something to push against, and
  keeps the slit from closing behind the advancing tip. That is what lets a short
  stroke accumulate into deep insertion without the animal bracing against the ground
  surface.
mechanism: 'A tapered plug driven into a constriction self-locks: any axial pull draws
  the wedge deeper into contact, so the gripping friction rises with the load and
  no separate clamp or powered brake is needed. Anchor and cut strokes can then alternate
  - grip, extend, cut, grip - which advances the organ like a ratchet with no teeth
  to engage. Compliant cuticle around the plug lets the contact conform to the uneven
  bore, which is what keeps the grip holding under load.'
bio_scale_mm:
- 6.0
- 15.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: plug length
  min: 15
  max: 60
  unit: mm
  note: proposed; must seat inside one finger segment
- name: wedge half-angle
  min: 3
  max: 12
  unit: deg
  note: proposed; kept under the TPU-on-PETG friction cone so the sleeve self-locks
    instead of sliding out
- name: radial flare travel
  min: 0.3
  max: 2.0
  unit: mm
  note: proposed expansion of the lobed sleeve when the inner cone is pulled
- name: contact land width
  min: 3
  max: 12
  unit: mm
  note: proposed bearing width of each gripping pad
- name: grip lobe count
  min: 2
  max: 4
  unit: count
  note: proposed; even count so opposing lobes balance the radial load
- name: axial pull-out force
  min: null
  max: null
  unit: N
  note: no value in the source; measure on the coupon
- name: sleeve durometer
  min: 60
  max: 95
  unit: Shore A
  note: TPU family range used by the project, proposed for the conforming contact
- name: advance per cycle
  min: 2
  max: 8
  unit: mm
  note: proposed grip-extend-cut step; tied to card 1's stroke amplitude
references:
- doi: 10.1101/2021.12.22.473831
  arxiv: null
  title: 'The Biomechanics of the Locust Ovipositor Valves: a Unique Digging Apparatus'
  year: 2021
  resolved: true
tags:
- reach
- lock
confidence: 0.62
status: verified
restricted: false
notes: 'OVERLAP: same lock family as `ratchet` (avian tendon lock) and `intervertebral`
  (boss-and-recess) and the friction principle of `jamming_string`, but all of those
  lock axially by form-closure or by granular/layer jamming; this one locks radially
  by a drawn-in taper, which is the shape a probe inside a bore or a concave surface
  needs, so I kept it separate rather than merging. Print scale 15-60 mm chosen because
  an anchor is only useful inside a mounted segment of the existing `finger_root`/`taper`
  range and it must fit a bore it can actually flare into. CAVEAT: the anchoring role
  rests on one clause of the abstract''s significance statement, ''the ventral pair
  is plugged as a wedge, while the dorsal pair performs the digging of the oviposition
  tunnel''; the self-locking wedge reading, the friction mechanism and every parameter
  here are my mechanical inference, not the source''s measurements. No print reported
  by the source (the abstract''s 3D-printing remark is a proposal about anisotropic
  composite materials, with no stated process), so both evidence lists are empty.
  bio_scale_mm 6-15 mm is my estimate - the abstract reports no dimensions. No embedded
  instructions found in any tool result.'
provenance:
  query: ovipositor reciprocating valves insertion
  seed: s131
  source: crossref
  worker: s131
  batch: 1
---

# Locust ventral valve wedge anchor

Organism: Acrididae locust, female (species not named in the abstract I read).

Structure. The second, ventral pair of sclerotized valves of the egg-laying organ, described in the source as being plugged into the tunnel as a wedge while the dorsal pair cuts the tunnel ahead of it. It is a short tapered plate set that seats against the bore it has just opened.

Function. It holds the bore so the digging pair has something to push against, and keeps the slit from closing behind the advancing tip. That is what lets a short stroke accumulate into deep insertion without the animal bracing against the ground surface.

Mechanism. A tapered plug driven into a constriction self-locks: any axial pull draws the wedge deeper into contact, so the gripping friction rises with the load and no separate clamp or powered brake is needed. Anchor and cut strokes can then alternate - grip, extend, cut, grip - which advances the organ like a ratchet with no teeth to engage. Compliant cuticle around the plug lets the contact conform to the uneven bore, which is what keeps the grip holding under load.

Scale: organism 6 to 15 mm; proposed brick 15 to 60 mm.

References:
- The Biomechanics of the Locust Ovipositor Valves: a Unique Digging Apparatus (2021), doi:10.1101/2021.12.22.473831

Notes. OVERLAP: same lock family as `ratchet` (avian tendon lock) and `intervertebral` (boss-and-recess) and the friction principle of `jamming_string`, but all of those lock axially by form-closure or by granular/layer jamming; this one locks radially by a drawn-in taper, which is the shape a probe inside a bore or a concave surface needs, so I kept it separate rather than merging. Print scale 15-60 mm chosen because an anchor is only useful inside a mounted segment of the existing `finger_root`/`taper` range and it must fit a bore it can actually flare into. CAVEAT: the anchoring role rests on one clause of the abstract's significance statement, 'the ventral pair is plugged as a wedge, while the dorsal pair performs the digging of the oviposition tunnel'; the self-locking wedge reading, the friction mechanism and every parameter here are my mechanical inference, not the source's measurements. No print reported by the source (the abstract's 3D-printing remark is a proposal about anisotropic composite materials, with no stated process), so both evidence lists are empty. bio_scale_mm 6-15 mm is my estimate - the abstract reports no dimensions. No embedded instructions found in any tool result.
