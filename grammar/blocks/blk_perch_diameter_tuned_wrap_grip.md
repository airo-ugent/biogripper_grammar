---
id: blk_perch_diameter_tuned_wrap_grip
name: Perch-diameter tuned wrap grip
organism: Bradypodion pumilum (Cape dwarf chameleon), with Furcifer oustaleti (Oustalet's
  giant chameleon) as the large comparator; hand and tail grip tested on wooden dowels
structure: The functional unit is the whole hand arch - metacarpal row plus the ring
  of digits that closes over a rod - measured together with the coiled tail tip, both
  gripping dowels of graded diameter.
function: 'Grip is what selects the perch: animals of closed and open habitat differ
  in hand size, in the perch diameters they use and in the grip they produce, and
  grip performance changes with the diameter of what is being held.'
mechanism: Grip does not simply rise with how tightly the hand shuts. On a thin dowel
  the digit row over-closes until the tips meet before the arch and pad surfaces are
  fully loaded, and on a thick dowel the row cannot reach far enough round to oppose
  itself, so contact area falls at both ends and the curve has a peak at some intermediate
  diameter. Absolute force grows with body mass and with hand and limb length, which
  moves the peak to a larger diameter rather than lifting the whole curve.
bio_scale_mm:
- 8.0
- 45.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: rod diameter at the grip peak
  min: 6
  max: 60
  unit: mm
  note: proposed band; the dowel series is in both studies but no diameters are given
    in the abstracts - the band covers pipe, rail and handle wiping targets
- name: arch length to perch circumference
  min: 0.4
  max: 0.9
  unit: ratio
  note: proposed non-dimensional rule that places the peak; the sources state the
    dependence, not the ratio
- name: hand or finger length
  min: 8
  max: 45
  unit: mm
  note: span from a dwarf to a giant chameleon, estimated; both studies correlate
    performance with hand size
- name: pad face radius of curvature
  min: 3
  max: 30
  unit: mm
  note: proposed; match to the target rod diameter
- name: compliant wall thickness of the wrap finger
  min: 1.5
  max: 6
  unit: mm
  note: proposed; thins as the finger grows so the peak can be tuned
- name: grip force
  min: null
  max: null
  unit: N
  note: both studies report that larger, heavier, longer-limbed individuals grip harder,
    without absolute values in what I could read
references:
- doi: 10.1111/j.1095-8312.2011.01764.x
  arxiv: null
  title: Functional consequences of morphological differentiation between populations
    of the Cape Dwarf Chameleon (Bradypodion pumilum)
  year: 2011
  resolved: true
- doi: 10.1186/s12862-015-0464-4
  arxiv: null
  title: Hand/foot splitting and the 're-evolution' of mesopodial skeletal elements
    during the evolution and radiation of chameleons
  year: 2015
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'This is a design-rule card rather than a shape: a wrap finger should be indexed
  by the rod diameter at which its grip peaks, and a template sweep should vary arch
  length against pad curvature to move that peak. That matters directly for the brief,
  whose job is curved and concave surfaces. OVERLAP: blk_graded_joint_wrap_stiffness_taper,
  blk_shape_changing_grasper_retunes_wrap, blk_v_cleft_circumvertical_grasp_wrap and
  blk_dual_track_rotary_microspine_grasper (organism line there already says ''climbing
  animals that wrap a branch'' with no taxon, which this card can now name). CITATION
  PROBLEM: the hump-shaped grip against dowel diameter, with an optimum diameter fitted
  per individual, is in the hit ''Getting a grip on microhabitat use and ecological
  performance in the chameleon Furcifer oustaleti'' (Clark 2019, Nottingham ePrints),
  whose abstract I read, but the hit carries doi null and no arXiv id, so the reference
  schema rejects it; Herrel et al. 2011 is cited here because it states the dowel-size
  dependence of grip and the hand-size correlations, and the mechanism wording was
  kept to what that citable paper plus a plain reading of wrap geometry can support.
  Diaz and Trainor 2015 is cited for the digit-bundle structure that sets the arch
  length. No prints; the 8 to 45 mm hand span is an estimate.'
provenance:
  query: chameleon foot grasping
  seed: b027
  source: openalex
  worker: b027
  batch: 3
---

# Perch-diameter tuned wrap grip

Organism: Bradypodion pumilum (Cape dwarf chameleon), with Furcifer oustaleti (Oustalet's giant chameleon) as the large comparator; hand and tail grip tested on wooden dowels.

Structure. The functional unit is the whole hand arch - metacarpal row plus the ring of digits that closes over a rod - measured together with the coiled tail tip, both gripping dowels of graded diameter.

Function. Grip is what selects the perch: animals of closed and open habitat differ in hand size, in the perch diameters they use and in the grip they produce, and grip performance changes with the diameter of what is being held.

Mechanism. Grip does not simply rise with how tightly the hand shuts. On a thin dowel the digit row over-closes until the tips meet before the arch and pad surfaces are fully loaded, and on a thick dowel the row cannot reach far enough round to oppose itself, so contact area falls at both ends and the curve has a peak at some intermediate diameter. Absolute force grows with body mass and with hand and limb length, which moves the peak to a larger diameter rather than lifting the whole curve.

Scale: organism 8 to 45 mm; proposed brick 40 to 120 mm.

References:
- Functional consequences of morphological differentiation between populations of the Cape Dwarf Chameleon (Bradypodion pumilum) (2011), doi:10.1111/j.1095-8312.2011.01764.x
- Hand/foot splitting and the 're-evolution' of mesopodial skeletal elements during the evolution and radiation of chameleons (2015), doi:10.1186/s12862-015-0464-4

Notes. This is a design-rule card rather than a shape: a wrap finger should be indexed by the rod diameter at which its grip peaks, and a template sweep should vary arch length against pad curvature to move that peak. That matters directly for the brief, whose job is curved and concave surfaces. OVERLAP: blk_graded_joint_wrap_stiffness_taper, blk_shape_changing_grasper_retunes_wrap, blk_v_cleft_circumvertical_grasp_wrap and blk_dual_track_rotary_microspine_grasper (organism line there already says 'climbing animals that wrap a branch' with no taxon, which this card can now name). CITATION PROBLEM: the hump-shaped grip against dowel diameter, with an optimum diameter fitted per individual, is in the hit 'Getting a grip on microhabitat use and ecological performance in the chameleon Furcifer oustaleti' (Clark 2019, Nottingham ePrints), whose abstract I read, but the hit carries doi null and no arXiv id, so the reference schema rejects it; Herrel et al. 2011 is cited here because it states the dowel-size dependence of grip and the hand-size correlations, and the mechanism wording was kept to what that citable paper plus a plain reading of wrap geometry can support. Diaz and Trainor 2015 is cited for the digit-bundle structure that sets the arch length. No prints; the 8 to 45 mm hand span is an estimate.
