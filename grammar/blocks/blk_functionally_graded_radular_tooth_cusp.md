---
id: blk_functionally_graded_radular_tooth_cusp
name: Functionally graded radular tooth cusp
organism: Taenioglossan paludomid snails (African / Lake Tanganyika freshwater Gastropoda)
structure: 'A single chitin-protein radular tooth with a recurved cusp, a harder distal
  working region and a tougher base. Nanoindentation was run at three distinct localities
  on one individual tooth: cusp, cutting-edge region and tooth body.'
function: In species foraging on solid or mixed feeding substrates it rasps algae,
  biofilm and encrusting growth off rock or shell. The hard distal part does the scratching
  while the compliant proximal part carries the bending load from the rasp stroke.
mechanism: Hardness and Young's modulus fall progressively from the working tip toward
  the tooth base, so contact stress is spread along the tooth instead of peaking at
  one interface. The stiff tip stays sharp and wear-resistant while the softer root
  blunts cracks rather than letting them run into the ribbon. Soft-substrate feeders
  of the same group show almost no gradient and near-homogeneous teeth, so the gradient
  is a substrate-matched feature, not a universal one.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 2.0
- 12.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tooth cusp height (printed)
  min: 1.5
  max: 6
  unit: mm
  note: proposed print value; the sources give no dimensions
- name: graded zones along one tooth
  min: 3
  max: 6
  unit: count
  note: the sources measured 3 localities per tooth (cusp, cutting edge, body)
- name: tip-to-base stiffness drop
  min: 15
  max: 50
  unit: Shore A points
  note: design target standing in for the reported hardness/modulus gradient; no values
    in the abstracts
- name: infill density at the root
  min: 25
  max: 70
  unit: '%'
  note: main single-material lever for softening the proximal end
- name: working edge thickness
  min: 0.4
  max: 1.5
  unit: mm
  note: set by 2-4 extrusion widths at the cusp
- name: cusp back rake angle
  min: 20
  max: 60
  unit: deg
  note: geometry knob not reported by these sources
references:
- doi: 10.2139/ssrn.3813472
  arxiv: null
  title: Gradients of Mechanical Properties in Taenioglossan Radular Teeth is Linked
    with Specific Function and Ecological Niche
  year: 2021
  resolved: true
- doi: 10.1186/s12862-021-01754-4
  arxiv: null
  title: Trophic specialisation reflected by radular tooth material properties in
    an “ancient” Lake Tanganyikan gastropod species flock
  year: 2021
  resolved: true
tags:
- scrape
- brush
- clean
confidence: 0.5
status: parked
restricted: false
notes: 'OVERLAP: blk_graded_goethite_tooth_leading_edge (limpet goethite) and blk_mineralized_radular_tooth_working_tips
  carry the same hard-tip/tough-root idea. What this seed adds is property-measured
  grounding on chitin-dominated freshwater teeth with no heavy iron-mineral cap, plus
  the documented null case (soft-substrate feeders nearly homogeneous), which is the
  evidence that grading is optional and substrate-selected. No source printed anything,
  so both evidence lists are empty. Only abstracts were available (no text_file in
  the hits) and they give no numbers, no sizes and no robotic drive: bio_scale_mm
  is my order-of-magnitude estimate for a small snail radula as the functional unit;
  print_scale_mm is one tooth element plus its seat on a fingertip band, chosen by
  analogy with the pad_bristle / rasp-band bricks, and the parameters are flagged
  print targets rather than source values. Confidence is capped because FDM can only
  imitate the gradient through infill/skin scheduling or a second filament, not through
  mineral grading.'
provenance:
  query: radular tooth mechanical properties
  seed: z010
  source: crossref
  worker: z010
  batch: 2
---

# Functionally graded radular tooth cusp

Organism: Taenioglossan paludomid snails (African / Lake Tanganyika freshwater Gastropoda).

Structure. A single chitin-protein radular tooth with a recurved cusp, a harder distal working region and a tougher base. Nanoindentation was run at three distinct localities on one individual tooth: cusp, cutting-edge region and tooth body.

Function. In species foraging on solid or mixed feeding substrates it rasps algae, biofilm and encrusting growth off rock or shell. The hard distal part does the scratching while the compliant proximal part carries the bending load from the rasp stroke.

Mechanism. Hardness and Young's modulus fall progressively from the working tip toward the tooth base, so contact stress is spread along the tooth instead of peaking at one interface. The stiff tip stays sharp and wear-resistant while the softer root blunts cracks rather than letting them run into the ribbon. Soft-substrate feeders of the same group show almost no gradient and near-homogeneous teeth, so the gradient is a substrate-matched feature, not a universal one.

Scale: organism 0.5 to 5 mm; proposed brick 2 to 12 mm.

References:
- Gradients of Mechanical Properties in Taenioglossan Radular Teeth is Linked with Specific Function and Ecological Niche (2021), doi:10.2139/ssrn.3813472
- Trophic specialisation reflected by radular tooth material properties in an “ancient” Lake Tanganyikan gastropod species flock (2021), doi:10.1186/s12862-021-01754-4

Notes. OVERLAP: blk_graded_goethite_tooth_leading_edge (limpet goethite) and blk_mineralized_radular_tooth_working_tips carry the same hard-tip/tough-root idea. What this seed adds is property-measured grounding on chitin-dominated freshwater teeth with no heavy iron-mineral cap, plus the documented null case (soft-substrate feeders nearly homogeneous), which is the evidence that grading is optional and substrate-selected. No source printed anything, so both evidence lists are empty. Only abstracts were available (no text_file in the hits) and they give no numbers, no sizes and no robotic drive: bio_scale_mm is my order-of-magnitude estimate for a small snail radula as the functional unit; print_scale_mm is one tooth element plus its seat on a fingertip band, chosen by analogy with the pad_bristle / rasp-band bricks, and the parameters are flagged print targets rather than source values. Confidence is capped because FDM can only imitate the gradient through infill/skin scheduling or a second filament, not through mineral grading.
