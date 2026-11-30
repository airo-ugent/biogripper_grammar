---
id: blk_twin_galeae_zip_seam_interlock
name: Twin galeae zip seam interlock
organism: Lepidoptera (butterflies and moths)
structure: Two separate half-tubes lie edge to edge along their whole length, their
  matching crescent rims closing one canal between them. Each half is a self-contained
  tube, and the pair is held in register by tension plus close conformity of the rims.
function: Only the united pair makes a watertight canal the animal can drink through,
  and the halves re-unite after total separation, as they first do when the organ
  is assembled after emergence. Selection favoured the united tube because it has
  to be inserted into restricted floral openings and kept compactly coiled for flight.
mechanism: 'The rims are drawn together along the length and their matching curvature
  makes a continuous conforming seam that seals the canal. Because the two halves
  are identically shaped, misalignment self-corrects: probing movements walk the seam
  shut again, so repair needs no regrowth. United, the pair carries pressure as one
  tube and can function; separated, each half loses the sealed canal.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: halves per tube
  min: 2
  max: 2
  unit: count
  note: paired galeae; the brick is a two-shell body
- name: rim conformity (self-alignment)
  min: null
  max: null
  unit: null
  note: continuous matching-curve seam rather than discrete teeth; clearance values
    not in retrieved text - FDM target is a slip fit that still seals
- name: seam length
  min: 30
  max: 120
  unit: mm
  note: 'proposed printed brick: an openable two-half sleeve over the full finger
    or probe length'
- name: separation-then-reunion events
  min: 1
  max: 1
  unit: count
  note: sources demonstrate complete reunion after total separation with fluid uptake
    restored; no fatigue count reported
- name: rim curvature radius
  min: null
  max: null
  unit: mm
  note: crescent rim geometry; measured sections not present in the abstract or retrieved
    text
references:
- doi: 10.1093/aesa/saz041
  arxiv: null
  title: Self-repair of the Lepidopteran Proboscis
  year: 2019
  resolved: true
- doi: 10.1016/j.actbio.2025.09.034
  arxiv: null
  title: The crescent cross-section and dichotomous chitin structure make the proboscis
    of butterflies and moths a hydraulic spring.
  year: 2025
  resolved: true
tags:
- lock
- conform
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'Brick value: a two-half finger/probe shell that self-aligns and snaps into
  a leak-tight stiff tube, openable for cleaning, media reload or swapping a bristle
  tip - which suits a cleaning gripper better than a monolithic finger. Overlap: intervertebral
  (boss-and-recess) and ratchet (tendon lock) are both positive-form discrete locks;
  this one is a continuous conforming seam that is re-closeable and sealing, so no
  library duplicate. host_jaw listed because jaw squeeze is the obvious way to clamp
  the halves closed on a real gripper. No print evidence in either source (SEM and
  repair-behaviour study), so both evidence lists are empty; bio_scale_mm is the same
  estimate as card 1 and seam clearances are unmeasured in the retrieved material.'
provenance:
  query: butterfly proboscis coiling uncoiling
  seed: s133
  source: s2
  worker: s133
  batch: 1
---

# Twin galeae zip seam interlock

Organism: Lepidoptera (butterflies and moths).

Structure. Two separate half-tubes lie edge to edge along their whole length, their matching crescent rims closing one canal between them. Each half is a self-contained tube, and the pair is held in register by tension plus close conformity of the rims.

Function. Only the united pair makes a watertight canal the animal can drink through, and the halves re-unite after total separation, as they first do when the organ is assembled after emergence. Selection favoured the united tube because it has to be inserted into restricted floral openings and kept compactly coiled for flight.

Mechanism. The rims are drawn together along the length and their matching curvature makes a continuous conforming seam that seals the canal. Because the two halves are identically shaped, misalignment self-corrects: probing movements walk the seam shut again, so repair needs no regrowth. United, the pair carries pressure as one tube and can function; separated, each half loses the sealed canal.

Scale: organism 10 to 50 mm; proposed brick 30 to 120 mm.

References:
- Self-repair of the Lepidopteran Proboscis (2019), doi:10.1093/aesa/saz041
- The crescent cross-section and dichotomous chitin structure make the proboscis of butterflies and moths a hydraulic spring. (2025), doi:10.1016/j.actbio.2025.09.034

Notes. Brick value: a two-half finger/probe shell that self-aligns and snaps into a leak-tight stiff tube, openable for cleaning, media reload or swapping a bristle tip - which suits a cleaning gripper better than a monolithic finger. Overlap: intervertebral (boss-and-recess) and ratchet (tendon lock) are both positive-form discrete locks; this one is a continuous conforming seam that is re-closeable and sealing, so no library duplicate. host_jaw listed because jaw squeeze is the obvious way to clamp the halves closed on a real gripper. No print evidence in either source (SEM and repair-behaviour study), so both evidence lists are empty; bio_scale_mm is the same estimate as card 1 and seam clearances are unmeasured in the retrieved material.
