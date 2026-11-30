---
id: blk_repeatable_stacked_continuum_module
name: Repeatable stacked continuum module chain
organism: Octopoda (octopus arm), per the octopus-inspired soft-arm lineage reviewed
  by Lin 2026
structure: A chain of identical tendon-driven modules on a PLA structural backbone,
  each module pulled by three tendons arranged around the cross-section, with the
  module count fixed at fabrication and assembly time. The whole body is designed
  to be printed in a single pass, with internal support geometry built into the part
  rather than added afterwards.
function: 'Turns reach-into-a-narrow-space into an inventory problem: the same printed
  module is stacked until the body is long enough and slender enough for the gap,
  and its settled shape is what the controller then has to predict.'
mechanism: 'Each module bends as a section of the shared backbone, so bending distributes
  over the chain instead of concentrating at one hinge, and the tip payload plus friction,
  hysteresis and tendon routing shift the settled geometry away from any constant-curvature
  guess. That is the practical warning for a brick library: on printed hardware the
  observed shape is dominated by fabrication variability and routing friction, which
  is why this source learns shape from depth cameras instead of trusting the mechanics.
  The source also records that the design family does not support hot-swapping modules
  once assembled, so module count is a print-time decision.'
bio_scale_mm:
- 200.0
- 1000.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence:
- 2- and 3-module tendon-driven continuum robots with a PLA structural backbone, single-pass
  3D printing with built-in support design, process unstated, Lin 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: module_count
  min: 2
  max: 5
  unit: modules
  note: built as 2 and 3 modules; simulated as 2, 3 and 5, so 5 is the tested upper
    end of the same design family
- name: tendons_per_module
  min: 3
  max: 3
  unit: tendons
  note: three per module, so motor count is 3n
- name: tendon_angular_spacing
  min: null
  max: null
  unit: deg
  note: the source says the three tendons are arranged at an angle around the backbone
    but the numeric value is missing from the fetched text; left null rather than
    assumed
- name: module_pitch
  min: null
  max: null
  unit: mm
  note: not given in the fetched excerpt; the 40-150 mm brick span comes from the
    2-3 module builds, not from a stated dimension
- name: backbone_wall_thickness
  min: null
  max: null
  unit: mm
  note: the source defers spring thickness choices and manufacturing notes to an appendix
    outside the 20k-character excerpt
- name: tip_payload_as_shape_input
  min: null
  max: null
  unit: g
  note: not a geometric knob but the paper shows settled shape shifts measurably with
    tip payload, which matters for a brick that carries a cleaning instrument
references:
- doi: null
  arxiv: '2605.09216'
  title: Continuum Robot Modeling with Action Conditioned Flow Matching
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
tags:
- reach
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: this is the modular/segment counterpart of the ''vertebra'' and ''route''
  bricks and it repeats the taper-free end of blk_log_spiral; it earns its place by
  adding printed evidence for a uniform module chain (PLA backbone, single-pass print
  with internal supports) that the existing bricks do not carry, and by naming module
  count as the scale knob. Hansen 2026 is listed as a second reference because its
  ''number of discs'' parameter is the same stacking degree of freedom, and the two
  papers together bracket uniform-module versus tapered-stack designs. Lowest-information
  card of the seed: the paper''s own stance is that its hardware is ''a configurable
  TDCR platform for collecting self modeling data, rather than as a proposed universal
  TDCR mechanical design'', so treat the module as a printing and tendon-routing template,
  not a validated mechanism. Numbers are thin because the fetched excerpt stripped
  the tendon angle, both robot masses (they render as ''robot masses of  g'') and
  all appendix manufacturing notes. No embedded instructions.'
provenance:
  query: tendon-driven continuum robot printed
  seed: s129
  source: arxiv
  worker: s129
  batch: 1
---

# Repeatable stacked continuum module chain

Organism: Octopoda (octopus arm), per the octopus-inspired soft-arm lineage reviewed by Lin 2026.

Structure. A chain of identical tendon-driven modules on a PLA structural backbone, each module pulled by three tendons arranged around the cross-section, with the module count fixed at fabrication and assembly time. The whole body is designed to be printed in a single pass, with internal support geometry built into the part rather than added afterwards.

Function. Turns reach-into-a-narrow-space into an inventory problem: the same printed module is stacked until the body is long enough and slender enough for the gap, and its settled shape is what the controller then has to predict.

Mechanism. Each module bends as a section of the shared backbone, so bending distributes over the chain instead of concentrating at one hinge, and the tip payload plus friction, hysteresis and tendon routing shift the settled geometry away from any constant-curvature guess. That is the practical warning for a brick library: on printed hardware the observed shape is dominated by fabrication variability and routing friction, which is why this source learns shape from depth cameras instead of trusting the mechanics. The source also records that the design family does not support hot-swapping modules once assembled, so module count is a print-time decision.

Scale: organism 200 to 1000 mm; proposed brick 40 to 150 mm.

Other print evidence (not FDM):
- 2- and 3-module tendon-driven continuum robots with a PLA structural backbone, single-pass 3D printing with built-in support design, process unstated, Lin 2026

References:
- Continuum Robot Modeling with Action Conditioned Flow Matching (2026), arXiv:2605.09216
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), arXiv:2603.19124

Notes. OVERLAP: this is the modular/segment counterpart of the 'vertebra' and 'route' bricks and it repeats the taper-free end of blk_log_spiral; it earns its place by adding printed evidence for a uniform module chain (PLA backbone, single-pass print with internal supports) that the existing bricks do not carry, and by naming module count as the scale knob. Hansen 2026 is listed as a second reference because its 'number of discs' parameter is the same stacking degree of freedom, and the two papers together bracket uniform-module versus tapered-stack designs. Lowest-information card of the seed: the paper's own stance is that its hardware is 'a configurable TDCR platform for collecting self modeling data, rather than as a proposed universal TDCR mechanical design', so treat the module as a printing and tendon-routing template, not a validated mechanism. Numbers are thin because the fetched excerpt stripped the tendon angle, both robot masses (they render as 'robot masses of  g') and all appendix manufacturing notes. No embedded instructions.
