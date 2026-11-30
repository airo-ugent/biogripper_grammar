---
id: blk_knotted_fibre_pop_rivet_leaf_anchor
name: Knotted-fibre pop-rivet leaf anchor
organism: Arachnothera longirostra (little spiderhunter)
structure: The suspended cup is hung from the underside of a banana leaf by bundles
  of vegetable fibre and spider silk that are forced upwards through the leaf blade
  and knotted above it, the knot working as a makeshift pop rivet. The knot bears
  on the far face of the sheet while the strands run back down to the nest.
function: It suspends the whole nest from a single smooth, waxy leaf that neither
  hook nor glue would hold, keeping the cup hanging clear of the leaf edge.
mechanism: 'Pass-through and upset: a flexible strand is pushed through an aperture
  and its free end is knotted or bulbed larger than that aperture, so axial load converts
  into bearing on the far face of the sheet. Silk wetting the puncture binds the hole
  and adds friction, and pull-through is resisted until the head enters the hole and
  deforms. It is a one-way fastening of a soft medium to a thin sheet - removable
  only by cutting.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: head diameter / hole diameter
  min: 1.4
  max: 3.0
  unit: ratio
  note: must exceed the aperture after elastic recovery; estimate from the knot-larger-than-hole
    description
- name: sheet thickness capturable
  min: 0.2
  max: 3
  unit: mm
  note: leaf-blank thickness range; estimate
- name: stem length behind the head
  min: 5
  max: 25
  unit: mm
  note: gives the head room to upset inside the hole
- name: strand bundle count
  min: 4
  max: 20
  unit: count
  note: the bird doubles the fibre to raise bearing area; a printed equivalent is
    a slit or split head
- name: head compression allowance
  min: 20
  max: 80
  unit: '%'
  note: how far the head squashes to pass the hole, set by wall thickness and TPU
    shore
- name: rivets per pad
  min: 2
  max: 6
  unit: count
  note: shares the hang load and resists rotation of the pad
references:
- doi: 10.1007/s10336-015-1214-5
  arxiv: null
  title: 'From neurons to nests: nest-building behaviour as a model in behavioural
    and comparative neuroscience'
  year: 2015
  resolved: true
tags:
- adhere
- lock
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Whole seed evidence is one sentence in the Hall review, itself citing Hansell
  2005 - no morphometry at all, so every value is an estimate and the primary source
  should be checked before this is promoted. Nothing in the library fastens a pad
  to a thin sheet or a handle through a hole from one side, so this is a distinct
  adhering/locking brick (a one-way TPU stud that clips a cloth pad over a perforation,
  or an anchor the gripper drives through a gap to snag a sheet). Expected to be compared
  with the burdock/hook card from seed s119: that is a hook array on a surface, this
  is a pass-through upset rivet, so keep separate and cross-reference. No print evidence
  in any process; confidence sits at 0.6 because a printed split-head stud is ordinary
  FDM geometry, not because anything was built.'
provenance:
  query: weaver bird knot nest building
  seed: s190
  source: openalex
  worker: s190
  batch: 1
---

# Knotted-fibre pop-rivet leaf anchor

Organism: Arachnothera longirostra (little spiderhunter).

Structure. The suspended cup is hung from the underside of a banana leaf by bundles of vegetable fibre and spider silk that are forced upwards through the leaf blade and knotted above it, the knot working as a makeshift pop rivet. The knot bears on the far face of the sheet while the strands run back down to the nest.

Function. It suspends the whole nest from a single smooth, waxy leaf that neither hook nor glue would hold, keeping the cup hanging clear of the leaf edge.

Mechanism. Pass-through and upset: a flexible strand is pushed through an aperture and its free end is knotted or bulbed larger than that aperture, so axial load converts into bearing on the far face of the sheet. Silk wetting the puncture binds the hole and adds friction, and pull-through is resisted until the head enters the hole and deforms. It is a one-way fastening of a soft medium to a thin sheet - removable only by cutting.

Scale: organism 10 to 40 mm; proposed brick 12 to 30 mm.

References:
- From neurons to nests: nest-building behaviour as a model in behavioural and comparative neuroscience (2015), doi:10.1007/s10336-015-1214-5

Notes. Whole seed evidence is one sentence in the Hall review, itself citing Hansell 2005 - no morphometry at all, so every value is an estimate and the primary source should be checked before this is promoted. Nothing in the library fastens a pad to a thin sheet or a handle through a hole from one side, so this is a distinct adhering/locking brick (a one-way TPU stud that clips a cloth pad over a perforation, or an anchor the gripper drives through a gap to snag a sheet). Expected to be compared with the burdock/hook card from seed s119: that is a hook array on a surface, this is a pass-through upset rivet, so keep separate and cross-reference. No print evidence in any process; confidence sits at 0.6 because a printed split-head stud is ordinary FDM geometry, not because anything was built.
