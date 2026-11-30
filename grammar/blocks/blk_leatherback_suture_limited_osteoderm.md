---
id: blk_leatherback_suture_limited_osteoderm
name: Leatherback suture-limited osteoderm hinge
organism: Dermochelys coriacea (leatherback sea turtle)
structure: 'The carapace is not a fused dome but separate osteoderms, each a sandwich
  with a dense outer cortex and a porous interior, laid edge to edge. The seams are
  sutured rather than overlapped: a gap runs between neighbouring plates and an array
  of three-dimensional interlocking suture teeth crosses that gap.'
function: The shell has to survive hydrostatic pressures up to about 10 MPa on dives
  deeper than 1200 m, and still flex with the body and with breathing instead of failing
  like a rigid dome.
mechanism: The gap lets two plates rotate against each other up to about 15 degrees
  at low resistance, while the suture teeth keep transmitting shear and stop the seam
  from opening or sliding apart. Past that angle the teeth bear on each other and
  joint stiffness rises sharply, so one seam is a soft hinge at small deflection and
  a rigid strut at large deflection. Grading the interior porosity sets how much the
  plate itself bends before the seam engages.
bio_scale_mm:
- 30.0
- 150.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: inter-plate rotation limit
  min: 10
  max: 15
  unit: deg
  note: 'source: up to about 15 degrees of rotation between osteoderms'
- name: suture gap width
  min: 0.6
  max: 3.0
  unit: mm
  note: gap exists in source, no dimension given; printed knob that sets the free-play
    angle
- name: suture tooth amplitude
  min: 1.0
  max: 5.0
  unit: mm
  note: not in source; teeth interlock in three dimensions
- name: teeth per seam
  min: 3
  max: 12
  unit: count
  note: not in source; printed knob
- name: osteoderm size
  min: 20
  max: 80
  unit: mm
  note: not reported; estimate scaled to the named animal and printed mount
- name: core porosity
  min: 30
  max: 70
  unit: '%'
  note: source says porous interior with dense exterior, no number
- name: dense skin thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: printed knob, one or two wall lines
- name: operating pressure
  min: 1
  max: 10
  unit: MPa
  note: 'source: about 10 MPa at 1200 m; context for why the shell must flex rather
    than resist'
references:
- doi: 10.1016/j.msec.2015.10.033
  arxiv: null
  title: Structure and mechanical properties of selected protective systems in marine
    organisms
  year: 2016
  resolved: true
tags:
- lock
- stiffen
- conform
- wrap
confidence: 0.7
status: parked
restricted: false
notes: 'Overlap: strong - ''Osteoderm suture interlocking hinge'' and ''Leatherback
  turtle wedge-groove scale seam'' are the same organism and seam idea already in
  the batch; also ''Ammonite hierarchical fractal suture'' and ''Red-eared slider
  carapace suture''. What I add is a quantified end-stop (about 15 degrees), the explicit
  gap-plus-3D-teeth description of the seam, and the porous-core/dense-skin sandwich
  with its weight-stiffness trade, which is directly usable as a compliant wrist mount
  that is soft for small deflections and hardens at a repeatable angle so the finger
  pose is reproducible. Only the 15 degrees, the 1200 m and the 10 MPa come from the
  source; every millimetre value is my printed estimate. Primary source is the review''s
  ref [200] (Chen, Yang & Meyers, Acta Biomater. 2015, leatherback shell), not read
  here. No print evidence in the text.'
provenance:
  query: Structure and mechanical properties of selected protective systems in marine
    organisms
  seed: h03
  source: human
  worker: h03
  batch: 2
---

# Leatherback suture-limited osteoderm hinge

Organism: Dermochelys coriacea (leatherback sea turtle).

Structure. The carapace is not a fused dome but separate osteoderms, each a sandwich with a dense outer cortex and a porous interior, laid edge to edge. The seams are sutured rather than overlapped: a gap runs between neighbouring plates and an array of three-dimensional interlocking suture teeth crosses that gap.

Function. The shell has to survive hydrostatic pressures up to about 10 MPa on dives deeper than 1200 m, and still flex with the body and with breathing instead of failing like a rigid dome.

Mechanism. The gap lets two plates rotate against each other up to about 15 degrees at low resistance, while the suture teeth keep transmitting shear and stop the seam from opening or sliding apart. Past that angle the teeth bear on each other and joint stiffness rises sharply, so one seam is a soft hinge at small deflection and a rigid strut at large deflection. Grading the interior porosity sets how much the plate itself bends before the seam engages.

Scale: organism 30 to 150 mm; proposed brick 20 to 70 mm.

References:
- Structure and mechanical properties of selected protective systems in marine organisms (2016), doi:10.1016/j.msec.2015.10.033

Notes. Overlap: strong - 'Osteoderm suture interlocking hinge' and 'Leatherback turtle wedge-groove scale seam' are the same organism and seam idea already in the batch; also 'Ammonite hierarchical fractal suture' and 'Red-eared slider carapace suture'. What I add is a quantified end-stop (about 15 degrees), the explicit gap-plus-3D-teeth description of the seam, and the porous-core/dense-skin sandwich with its weight-stiffness trade, which is directly usable as a compliant wrist mount that is soft for small deflections and hardens at a repeatable angle so the finger pose is reproducible. Only the 15 degrees, the 1200 m and the 10 MPa come from the source; every millimetre value is my printed estimate. Primary source is the review's ref [200] (Chen, Yang & Meyers, Acta Biomater. 2015, leatherback shell), not read here. No print evidence in the text.
