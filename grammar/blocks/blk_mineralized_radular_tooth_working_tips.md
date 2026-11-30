---
id: blk_mineralized_radular_tooth_working_tips
name: Mineralized radular tooth working tips
organism: Radula-bearing Mollusca (gastropods grazing on rock or shell)
structure: 'Each tooth is a composite rather than a uniform rod: a hard, mineral-rich
  working tip and cutting edge fused into a softer chitinous body, with the mineral
  content varying between species and along the ribbon. The hard phase is confined
  to the few micrometres that actually touch the substrate.'
function: The hard tip carries the contact with rock, shell or tough food so the cutting
  edge wears slowly, while the tougher backing takes bending and impact. The pair
  lets a small soft organ scrape repeatedly against a much harder surface without
  the whole structure failing.
mechanism: 'Hardness and stiffness change over a very short distance from edge to
  root, which transfers load into the compliant backing without a sharp interface
  that could peel apart. Wear is therefore consumed at a replaceable tip instead of
  at the mounting. A printed brick copies the arrangement, not the chemistry: a rigid
  tooth or rigid cutting edge in PETG or PLA press-fitted or overmoulded into a TPU
  pad, standing proud of the soft backing so only the rigid part touches.'
bio_scale_mm:
- 1.0
- 12.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tip_width_across_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed; width of one rigid tooth blank
- name: tip_height_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; rigid part above the soft backing
- name: tip_included_angle_deg
  min: 25.0
  max: 60.0
  unit: deg
  note: proposed; cutting wedge angle, sharp end chews faster
- name: tip_spacing_mm
  min: 3.0
  max: 10.0
  unit: mm
  note: proposed; pitch of discrete hard elements, set by insert handling
- name: backing_thickness_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: proposed; compliant layer behind the hard tip
- name: embedment_depth_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed; how deep the rigid insert sits, the analogue of the graded interface
- name: tip_protrusion_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: proposed; how far the hard part stands above the TPU, below 0.5 mm the soft
    filament touches first
references:
- doi: 10.1116/6.0003672
  arxiv: null
  title: 'Performance of biological food processing interfaces: Perspectives on the
    science of mollusc radula'
  year: 2024
  resolved: true
tags:
- scrape
- clean
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'The abstract states only that teeth are composites with sometimes high iron,
  calcium or silicon contents to reduce wear; it names no taxa and no mineral phases,
  so organism and the tip-vs-body split are my reading of that sentence plus general
  background, flagged for a full-text pass. The biological mineral gradient (iron
  oxide, silica, calcium carbonate) cannot be reproduced in one FDM filament, which
  is why confidence is the lowest of this seed and why the route given is a two-material
  or insert brick rather than a monolithic print. No source here printed anything:
  the review mentions physical models tested on substrates without naming a manufacturing
  process, so under the rule that an unstated process does not go in either evidence
  list, both stay empty. No existing brick covers a hard-tip-on-soft-backing element;
  it would sit with pad_plain and pad_scales as a tip. bio_scale_mm is an estimate
  at the scale of a tooth band, not a single tooth, and is not reported by the source.'
provenance:
  query: mollusc radula scraping mechanics
  seed: s067
  source: crossref
  worker: s067
  batch: 1
---

# Mineralized radular tooth working tips

Organism: Radula-bearing Mollusca (gastropods grazing on rock or shell).

Structure. Each tooth is a composite rather than a uniform rod: a hard, mineral-rich working tip and cutting edge fused into a softer chitinous body, with the mineral content varying between species and along the ribbon. The hard phase is confined to the few micrometres that actually touch the substrate.

Function. The hard tip carries the contact with rock, shell or tough food so the cutting edge wears slowly, while the tougher backing takes bending and impact. The pair lets a small soft organ scrape repeatedly against a much harder surface without the whole structure failing.

Mechanism. Hardness and stiffness change over a very short distance from edge to root, which transfers load into the compliant backing without a sharp interface that could peel apart. Wear is therefore consumed at a replaceable tip instead of at the mounting. A printed brick copies the arrangement, not the chemistry: a rigid tooth or rigid cutting edge in PETG or PLA press-fitted or overmoulded into a TPU pad, standing proud of the soft backing so only the rigid part touches.

Scale: organism 1 to 12 mm; proposed brick 15 to 40 mm.

References:
- Performance of biological food processing interfaces: Perspectives on the science of mollusc radula (2024), doi:10.1116/6.0003672

Notes. The abstract states only that teeth are composites with sometimes high iron, calcium or silicon contents to reduce wear; it names no taxa and no mineral phases, so organism and the tip-vs-body split are my reading of that sentence plus general background, flagged for a full-text pass. The biological mineral gradient (iron oxide, silica, calcium carbonate) cannot be reproduced in one FDM filament, which is why confidence is the lowest of this seed and why the route given is a two-material or insert brick rather than a monolithic print. No source here printed anything: the review mentions physical models tested on substrates without naming a manufacturing process, so under the rule that an unstated process does not go in either evidence list, both stay empty. No existing brick covers a hard-tip-on-soft-backing element; it would sit with pad_plain and pad_scales as a tip. bio_scale_mm is an estimate at the scale of a tooth band, not a single tooth, and is not reported by the source.
