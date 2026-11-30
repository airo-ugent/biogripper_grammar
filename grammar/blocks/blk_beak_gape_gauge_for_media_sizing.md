---
id: blk_beak_gape_gauge_for_media_sizing
name: Beak gape gauge for media sizing
organism: Taeniopygia guttata (zebra finch)
structure: The fine beak tip holds a strip at a repeatable stand-off from its end
  and offers it to a fixed opening, so the fit is decided by the strip bending at
  the tip while the bird still holds it. The beak is the probe and the carrier; the
  entrance is the gauge.
function: Zebra finches offered two lengths of nesting material choose the length
  appropriate to the entrance of the nest box in use, and their handling and choice
  change with experience; they also choose materials on size and structural properties.
  It filters media before the trip to the nest is wasted.
mechanism: 'A fixed slot plus a compliant strip is a mechanical go/no-go test: an
  oversized piece cannot enter and kicks back into the grip, a correct piece passes
  without resistance, so pass or fail is readable at the fingers with no sensor. Because
  the strip is held at a fixed stand-off, the same slot gauges length as well as width.
  Repeated offer-and-reject cycles then set the choice of the next piece.'
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: gauge slot width
  min: 3
  max: 25
  unit: mm
  note: the go/no-go opening; span it to match gap and corner widths in the target
    set
- name: gauge slot depth
  min: 4
  max: 20
  unit: mm
  note: deeper slot sharpens the length as well as the width test
- name: stand-off from tip to gauge plane
  min: 5
  max: 25
  unit: mm
  note: fixed distance the held strip presents first; sets the length threshold
- name: compliant flag thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: the deflecting beam that reports reject at the grip
- name: flag free length
  min: 8
  max: 30
  unit: mm
  note: tune against media stiffness so reject kicks back rather than buckling the
    media
- name: testable media width
  min: 2
  max: 15
  unit: mm
  note: cloth edge, sponge nib, brush handle band
- name: reject kickback travel
  min: 1
  max: 6
  unit: mm
  note: deflection that ejects the oversized piece back into the pinch
references:
- doi: 10.3389/fevo.2020.566018
  arxiv: null
  title: 'Climate as an Evolutionary Driver of Nest Morphology in Birds: A Review'
  year: 2020
  resolved: true
- doi: 10.1111/1365-2656.14078
  arxiv: null
  title: Anthropogenic nest material use in a global sample of birds
  year: 2024
  resolved: true
- doi: 10.1111/1749-4877.12316
  arxiv: null
  title: Social learning in nest-building birds watching live-streaming video demonstrators
  year: 2018
  resolved: true
tags:
- grasp
- capture
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Passive media-sizing tip: a slot in the fingertip with a compliant flag, so
  the gripper learns which cloth/sponge piece fits a gap by kicking back the wrong
  one instead of by sensing it. Perez 2020 (10.3389/fevo.2020.566018) states zebra
  finches ''choose materials based on size and structural properties'' (citing Muth
  and Healy 2014); Sheard 2024 (10.1111/1365-2656.14078) supports flexible material
  choice as the norm; Guillette 2018 (10.1111/1749-4877.12316) is included only to
  show the choice of material is behaviourally adjustable from observed information,
  not for any mechanics. EVIDENCE GAPS: the primary experiment (zebra finches picking
  the length appropriate to a nest-box entrance, and handling changing with experience)
  is in the Muth 2013 thesis abstract, which has no DOI or arXiv id in the hit record
  and so cannot be a schema-valid reference - the sizing claim therefore rests on
  a secondary citation inside Perez 2020 and should be re-verified against Muth and
  Healy 2014 before promotion. No printed version anywhere; no source geometry; bio_scale_mm
  [8,15] estimated for a zebra finch beak. print_scale_mm 20-60 = a tip insert. OVERLAP:
  no existing brick gauges anything; the compliant flag is a plain flexure, so it
  may be better promoted as a variant of flexure than as a new tip. PRINT ARGUMENT:
  slot plus 0.8-2.4 mm flag prints monolithically in TPU 95A or as a PETG flag in
  a PLA body; the reject cycle is a host-jaw open/close, no extra actuator. DOUBT:
  the mechanism is a sensorless heuristic, so its value depends on whether the planner
  will accept trial-and-eject cycles.'
provenance:
  query: bird beak nest material manipulation
  seed: s182
  source: openalex
  worker: s182
  batch: 1
---

# Beak gape gauge for media sizing

Organism: Taeniopygia guttata (zebra finch).

Structure. The fine beak tip holds a strip at a repeatable stand-off from its end and offers it to a fixed opening, so the fit is decided by the strip bending at the tip while the bird still holds it. The beak is the probe and the carrier; the entrance is the gauge.

Function. Zebra finches offered two lengths of nesting material choose the length appropriate to the entrance of the nest box in use, and their handling and choice change with experience; they also choose materials on size and structural properties. It filters media before the trip to the nest is wasted.

Mechanism. A fixed slot plus a compliant strip is a mechanical go/no-go test: an oversized piece cannot enter and kicks back into the grip, a correct piece passes without resistance, so pass or fail is readable at the fingers with no sensor. Because the strip is held at a fixed stand-off, the same slot gauges length as well as width. Repeated offer-and-reject cycles then set the choice of the next piece.

Scale: organism 8 to 15 mm; proposed brick 20 to 60 mm.

References:
- Climate as an Evolutionary Driver of Nest Morphology in Birds: A Review (2020), doi:10.3389/fevo.2020.566018
- Anthropogenic nest material use in a global sample of birds (2024), doi:10.1111/1365-2656.14078
- Social learning in nest-building birds watching live-streaming video demonstrators (2018), doi:10.1111/1749-4877.12316

Notes. Passive media-sizing tip: a slot in the fingertip with a compliant flag, so the gripper learns which cloth/sponge piece fits a gap by kicking back the wrong one instead of by sensing it. Perez 2020 (10.3389/fevo.2020.566018) states zebra finches 'choose materials based on size and structural properties' (citing Muth and Healy 2014); Sheard 2024 (10.1111/1365-2656.14078) supports flexible material choice as the norm; Guillette 2018 (10.1111/1749-4877.12316) is included only to show the choice of material is behaviourally adjustable from observed information, not for any mechanics. EVIDENCE GAPS: the primary experiment (zebra finches picking the length appropriate to a nest-box entrance, and handling changing with experience) is in the Muth 2013 thesis abstract, which has no DOI or arXiv id in the hit record and so cannot be a schema-valid reference - the sizing claim therefore rests on a secondary citation inside Perez 2020 and should be re-verified against Muth and Healy 2014 before promotion. No printed version anywhere; no source geometry; bio_scale_mm [8,15] estimated for a zebra finch beak. print_scale_mm 20-60 = a tip insert. OVERLAP: no existing brick gauges anything; the compliant flag is a plain flexure, so it may be better promoted as a variant of flexure than as a new tip. PRINT ARGUMENT: slot plus 0.8-2.4 mm flag prints monolithically in TPU 95A or as a PETG flag in a PLA body; the reject cycle is a host-jaw open/close, no extra actuator. DOUBT: the mechanism is a sensorless heuristic, so its value depends on whether the planner will accept trial-and-eject cycles.
