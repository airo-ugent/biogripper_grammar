---
id: blk_series_segments_bend_stretch_twist
name: Series segments bend, stretch, twist
organism: Octopus vulgaris (common octopus) arm, replicated as an engineered soft
  arm
structure: Three elongated segments in series, each carrying several embedded chambers
  moulded in low-hardness silicone against printed two-part moulds, arranged to copy
  the antagonistic muscle groups of the octopus arm.
function: One segment can bend in any direction, lengthen or shorten, and twist about
  its own axis, and combining the three gives the reach and the re-orientation the
  animal's arm shows.
mechanism: Pressurising opposed chamber groups reproduces the antagonistic action
  a hydrostat gets from longitudinal against transverse fibres, so the shape follows
  which pair is loaded, and the twist adds the degree of freedom a plain bending stack
  lacks. Because the body has no joint encoders and its stiffness changes with load,
  the shape and tip pose are reconstructed in real time from two external cameras
  and closed around that visual feedback.
bio_scale_mm:
- 10.0
- 250.0
print_scale_mm:
- 90.0
- 150.0
fdm_evidence: []
other_print_evidence:
- two-part moulds for the low-hardness silicone segments; the mould printing process
  is not stated (Papadakis 2024)
actuation:
- pneumatic
- passive
parameters:
- name: segments in series
  min: 3
  max: 3
  unit: count
  note: Papadakis 2024
- name: chambers per segment
  min: null
  max: null
  unit: count
  note: the abstract says several, without a number
- name: body hardness
  min: null
  max: null
  unit: Shore
  note: stated only as low-hardness silicone
- name: shape feedback
  min: 2
  max: 2
  unit: cameras
  note: external stereo vision reconstructs arm shape and tip pose for model-free
    closed-loop control (Papadakis 2024)
references:
- doi: 10.3390/biomimetics9120773
  arxiv: null
  title: An Octopus-Inspired Soft Pneumatic Robotic Arm
  year: 2024
  resolved: true
- doi: 10.1088/1748-3182/7/2/025005
  arxiv: null
  title: 'Soft-robotic arm inspired by the octopus: II. From artificial requirements
    to innovative technological solutions'
  year: 2012
  resolved: true
tags:
- reach
- stiffen
- conform
- wrap
confidence: 0.3
status: verified
restricted: false
notes: 'Overlap: blk_repeatable_stacked_continuum_module, blk_conical_kresling_omnidirectional_bending,
  blk_twist_stored_into_a_helical_wrap and the log_spiral family. Carded despite being
  pneumatic because it is the one source in this seed with an explicit 3D-print artefact
  and because it is the only octopus-derived build here that reproduces twist as well
  as elongation and bending, which is what a brush-into-a-gap finger needs. The print
  artefact is a mould, not the mechanism, so fdm_evidence stays empty by the no-inference
  rule and my confidence is low for an FDM-only version: the compliant body is cast
  silicone, and a printed TPU chamber stack would need a different wall thickness,
  pressure and sealing story. Its stiffness-switching relevance is indirect: the arm''s
  stiffness varies with load and the control has to sense shape externally rather
  than trust the actuator, so a printed version needs either strain feedback or a
  locking element (see the co-contraction and lock cards). Print scale 90-150 mm keeps
  three segments of 30-50 mm in a finger-sized part. Based on the abstract only -
  this hit had no local full text.'
provenance:
  query: octopus arm stiffening reaching
  seed: j028
  source: openalex
  worker: j028
  batch: 3
---

# Series segments bend, stretch, twist

Organism: Octopus vulgaris (common octopus) arm, replicated as an engineered soft arm.

Structure. Three elongated segments in series, each carrying several embedded chambers moulded in low-hardness silicone against printed two-part moulds, arranged to copy the antagonistic muscle groups of the octopus arm.

Function. One segment can bend in any direction, lengthen or shorten, and twist about its own axis, and combining the three gives the reach and the re-orientation the animal's arm shows.

Mechanism. Pressurising opposed chamber groups reproduces the antagonistic action a hydrostat gets from longitudinal against transverse fibres, so the shape follows which pair is loaded, and the twist adds the degree of freedom a plain bending stack lacks. Because the body has no joint encoders and its stiffness changes with load, the shape and tip pose are reconstructed in real time from two external cameras and closed around that visual feedback.

Scale: organism 10 to 250 mm; proposed brick 90 to 150 mm.

Other print evidence (not FDM):
- two-part moulds for the low-hardness silicone segments; the mould printing process is not stated (Papadakis 2024)

References:
- An Octopus-Inspired Soft Pneumatic Robotic Arm (2024), doi:10.3390/biomimetics9120773
- Soft-robotic arm inspired by the octopus: II. From artificial requirements to innovative technological solutions (2012), doi:10.1088/1748-3182/7/2/025005

Notes. Overlap: blk_repeatable_stacked_continuum_module, blk_conical_kresling_omnidirectional_bending, blk_twist_stored_into_a_helical_wrap and the log_spiral family. Carded despite being pneumatic because it is the one source in this seed with an explicit 3D-print artefact and because it is the only octopus-derived build here that reproduces twist as well as elongation and bending, which is what a brush-into-a-gap finger needs. The print artefact is a mould, not the mechanism, so fdm_evidence stays empty by the no-inference rule and my confidence is low for an FDM-only version: the compliant body is cast silicone, and a printed TPU chamber stack would need a different wall thickness, pressure and sealing story. Its stiffness-switching relevance is indirect: the arm's stiffness varies with load and the control has to sense shape externally rather than trust the actuator, so a printed version needs either strain feedback or a locking element (see the co-contraction and lock cards). Print scale 90-150 mm keeps three segments of 30-50 mm in a finger-sized part. Based on the abstract only - this hit had no local full text.
