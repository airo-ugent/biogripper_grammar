---
id: blk_chiton_eight_valve_curl_lock_chain
name: Chiton eight-valve curl-lock chain
organism: Tonicella marmorea (chiton, Polyplacophora)
structure: Eight overlapping aragonite valves lie in a dorsal row set into a tough
  leathery girdle that often carries mineralised scales or spicules. Each mid-section
  valve is a six-layer stack of granular, prismatic and crossed-lamellar aragonite,
  and adjacent valves meet in a sandwich of two valve edges separated by compliant
  tissue.
function: The loose plate row armour-protects the back while still letting the animal
  crawl, bend upward over rock and seal flat against a substrate. When threatened
  it bends downward and rolls into a closed armoured ball.
mechanism: 'Valve edges ride over one another, so bending is cheap where the plates
  can separate and stops where they run out of overlap. Curling downward drives successive
  edges into contact and into the girdle, so rotation is blocked valve by valve and
  the row becomes one curved rigid shell. The handedness is the point: the same chain
  is compliant opening upward and self-locking opening downward.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: valve count in chain
  min: 4
  max: 8
  unit: count
  note: source reports eight dorsal valves for the chiton
- name: valve length
  min: 8
  max: 18
  unit: mm
  note: not in source; printed value for a finger-length chain
- name: overlap fraction
  min: 0.15
  max: 0.5
  unit: ratio of valve length
  note: not quantified in source; 'overlapping plates' only
- name: girdle hinge width
  min: 1.5
  max: 6.0
  unit: mm
  note: printed compliant ligament between two valve edges; not in source
- name: curl radius (locked state)
  min: 12
  max: 40
  unit: mm
  note: the ball the chain closes into; set by the object to be caged
- name: valve stack layers
  min: 2
  max: 6
  unit: count
  note: source identifies six layers in mid-section valves
- name: upward/downward bend stiffness ratio
  min: 2
  max: 20
  unit: ratio
  note: my target for the print, not a measured biological value
references:
- doi: 10.1016/j.msec.2015.10.033
  arxiv: null
  title: Structure and mechanical properties of selected protective systems in marine
    organisms
  year: 2016
  resolved: true
tags:
- wrap
- lock
- grasp
- stiffen
- conform
confidence: 0.72
status: parked
restricted: false
notes: 'Overlap: ''Armadillo banded plate chain'' and ''Armadillo lizard osteoderm
  island skin'' are the closest (both are overlapping plate chains, the lizard one
  also curls into a ball); also the intervertebral and ratchet lock bricks, ''Rotational
  layer jamming printed finger'', ''Cross-layer jamming finger body''. The distinct
  content is the direction-asymmetric bend (soft one way, locked the other) plus the
  valve-edge sandwich with a compliant layer between hard plates, which no armadillo
  card states. Useful for a wrapping finger that cages a pipe or handle without holding
  tendon tension, and the girdle row can carry bristles. Evidence limits: the review
  gives no valve dimension, no overlap ratio and no bending stiffness, so bio_scale_mm
  [20, 80] (whole eight-valve row) is an estimate from the named species and the two
  printed stiffness numbers are my targets. Primary source is the review''s ref [113]
  (Connors, Ehrlich et al., J. Struct. Biol. 177 (2012) 314, on the three-dimensional
  structure of the chiton shell-plate assembly), not read here. No print evidence
  in the text.'
provenance:
  query: Structure and mechanical properties of selected protective systems in marine
    organisms
  seed: h03
  source: human
  worker: h03
  batch: 2
---

# Chiton eight-valve curl-lock chain

Organism: Tonicella marmorea (chiton, Polyplacophora).

Structure. Eight overlapping aragonite valves lie in a dorsal row set into a tough leathery girdle that often carries mineralised scales or spicules. Each mid-section valve is a six-layer stack of granular, prismatic and crossed-lamellar aragonite, and adjacent valves meet in a sandwich of two valve edges separated by compliant tissue.

Function. The loose plate row armour-protects the back while still letting the animal crawl, bend upward over rock and seal flat against a substrate. When threatened it bends downward and rolls into a closed armoured ball.

Mechanism. Valve edges ride over one another, so bending is cheap where the plates can separate and stops where they run out of overlap. Curling downward drives successive edges into contact and into the girdle, so rotation is blocked valve by valve and the row becomes one curved rigid shell. The handedness is the point: the same chain is compliant opening upward and self-locking opening downward.

Scale: organism 20 to 80 mm; proposed brick 60 to 130 mm.

References:
- Structure and mechanical properties of selected protective systems in marine organisms (2016), doi:10.1016/j.msec.2015.10.033

Notes. Overlap: 'Armadillo banded plate chain' and 'Armadillo lizard osteoderm island skin' are the closest (both are overlapping plate chains, the lizard one also curls into a ball); also the intervertebral and ratchet lock bricks, 'Rotational layer jamming printed finger', 'Cross-layer jamming finger body'. The distinct content is the direction-asymmetric bend (soft one way, locked the other) plus the valve-edge sandwich with a compliant layer between hard plates, which no armadillo card states. Useful for a wrapping finger that cages a pipe or handle without holding tendon tension, and the girdle row can carry bristles. Evidence limits: the review gives no valve dimension, no overlap ratio and no bending stiffness, so bio_scale_mm [20, 80] (whole eight-valve row) is an estimate from the named species and the two printed stiffness numbers are my targets. Primary source is the review's ref [113] (Connors, Ehrlich et al., J. Struct. Biol. 177 (2012) 314, on the three-dimensional structure of the chiton shell-plate assembly), not read here. No print evidence in the text.
