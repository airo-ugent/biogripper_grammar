---
id: blk_engage_disengage_bistable_arch_lock
name: Engage-disengage bistable arch lock
organism: none (engineered bistable arch pair combined with a mechanical locking element)
structure: A compliant mechanism built from bistable arches plus a locking element,
  so its elastic segments can either be bridged into one continuous load path or released
  completely. Design dimensions were derived from analytical expressions, then checked
  by finite element analysis and experiments on a 3D-printed prototype, through three
  intermediate designs.
function: 'No organism: it switches the stiffness it presents to whatever it connects
  between nominally infinite and nominally zero, i.e. a joint that is rigidly locked
  in one state and freely articulating in the other, with no motor or brake holding
  either state.'
mechanism: The arches are bistable, so the mechanism sits in either state without
  energy; the locking element decides whether the elastic segments carry load or are
  decoupled. Engaged, the load bypasses the compliance and the effective stiffness
  is that of a rigid link; disengaged, the segments float and the stiffness approaches
  zero. Only the abstract was available, so which element performs the lock and how
  it is switched are unverified.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- 3D-printed prototype of the engaging-disengaging bistable-arch mechanism, process
  and material not stated in the abstract, Srivastava 2025
actuation:
- passive
parameters:
- name: stiffness_range
  min: 0
  max: null
  unit: N/mm
  note: reported only qualitatively as zero when disengaged to infinite when engaged;
    no measured values in the abstract
- name: arch_rise_to_span_ratio
  min: null
  max: null
  unit: ratio
  note: bistability depends on arch rise, but no numbers in the abstract
- name: prototype_size_mm
  min: null
  max: null
  unit: mm
  note: not reported; no full text fetched for this hit
references:
- doi: 10.1007/978-981-97-5423-6_14
  arxiv: '2511.06039'
  title: Design of an engaging-disengaging compliant mechanism by using bistable arches
  year: 2025
  resolved: true
tags:
- lock
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: functionally the cleanest on/off stiffness switch in this batch,
  comparable to jamming_string (which needs tension to jam) and to intervertebral
  (a passive boss-and-recess lock) but reversible and tendon-free; as a brick it would
  live in a finger segment or wrist mount, dxl_joint / dxl_wrist, to alternate a limp,
  conforming link with a rigid load-bearing one for scraping strokes. bio_scale_mm
  [0,0] is a deliberate not-reported sentinel: there is no organism and the abstract
  gives no dimensions, and this hit had no text_file, so nothing could be measured.
  print_scale_mm [40,90] is my proposal for a one-joint lock on a cobot finger or
  wrist. LOW DATA: abstract only - fetch arXiv 2511.06039 for the geometry, the analytic
  design expressions and the print process before this becomes a template.'
provenance:
  query: bistable compliant mechanism gripper 3D printed
  seed: s030
  source: s2
  worker: s030
  batch: 1
---

# Engage-disengage bistable arch lock

Organism: none (engineered bistable arch pair combined with a mechanical locking element).

Structure. A compliant mechanism built from bistable arches plus a locking element, so its elastic segments can either be bridged into one continuous load path or released completely. Design dimensions were derived from analytical expressions, then checked by finite element analysis and experiments on a 3D-printed prototype, through three intermediate designs.

Function. No organism: it switches the stiffness it presents to whatever it connects between nominally infinite and nominally zero, i.e. a joint that is rigidly locked in one state and freely articulating in the other, with no motor or brake holding either state.

Mechanism. The arches are bistable, so the mechanism sits in either state without energy; the locking element decides whether the elastic segments carry load or are decoupled. Engaged, the load bypasses the compliance and the effective stiffness is that of a rigid link; disengaged, the segments float and the stiffness approaches zero. Only the abstract was available, so which element performs the lock and how it is switched are unverified.

Scale: organism 0 to 0 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- 3D-printed prototype of the engaging-disengaging bistable-arch mechanism, process and material not stated in the abstract, Srivastava 2025

References:
- Design of an engaging-disengaging compliant mechanism by using bistable arches (2025), doi:10.1007/978-981-97-5423-6_14

Notes. OVERLAP: functionally the cleanest on/off stiffness switch in this batch, comparable to jamming_string (which needs tension to jam) and to intervertebral (a passive boss-and-recess lock) but reversible and tendon-free; as a brick it would live in a finger segment or wrist mount, dxl_joint / dxl_wrist, to alternate a limp, conforming link with a rigid load-bearing one for scraping strokes. bio_scale_mm [0,0] is a deliberate not-reported sentinel: there is no organism and the abstract gives no dimensions, and this hit had no text_file, so nothing could be measured. print_scale_mm [40,90] is my proposal for a one-joint lock on a cobot finger or wrist. LOW DATA: abstract only - fetch arXiv 2511.06039 for the geometry, the analytic design expressions and the print process before this becomes a template.
