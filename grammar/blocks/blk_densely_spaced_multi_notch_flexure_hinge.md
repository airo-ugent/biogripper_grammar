---
id: blk_densely_spaced_multi_notch_flexure_hinge
name: Densely spaced multi-notch flexure hinge
organism: none - engineered multi-notch flexure hinge (compliant-mechanism brick,
  no organism in the read source)
structure: 'A compliant segment carrying several notch hinges in line, with the gap
  between neighbouring notches treated as a design parameter. The source''s own rule
  of thumb: close notches act as one hinge, far-apart notches act as separate hinges.'
function: Decides whether one printed segment bends broadly along its length or at
  sharp joint lines, without adding parts or assembly. A template can therefore place
  compliance by setting notch pitch alone - distributed flexure for a pad that conforms
  to a concave bowl, discrete joints for a finger.
mechanism: 'Neighbouring notches interact through the material between them, so rotational
  stiffness against notch spacing is piecewise rather than linear: below a spacing
  the notches lump into one element, above it each notch has to be modelled independently.
  Since the source found rotational stiffness to dominate the stiffness matrix, this
  spacing threshold is the main control on where a monolithic finger bends. The abstract
  gives the rule and no crossover value, so a template must find the pitch by test.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: notch_pitch_mm
  min: 1.5
  max: 15.0
  unit: mm
  note: PROPOSED sweep across the source's lumped/independent boundary; the abstract
    names hinge distance as a parameter but no values
- name: notch_count
  min: 2
  max: 8
  unit: null
  note: 'PROPOSED: a 60 mm segment takes about 8 notches at 1.5 mm pitch, 2 at 15
    mm'
- name: notch_thickness_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: 'PROPOSED: same sweep as the paired-notch card; sets per-notch rotational
    compliance'
- name: segment_length_mm
  min: 10.0
  max: 60.0
  unit: mm
  note: 'PROPOSED: one finger phalange of a cobot gripper brick'
- name: backbone_thickness_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: 'PROPOSED: the un-notched spine carrying the row; thick backbone pushes behaviour
    toward the lumped regime'
- name: rotational_stiffness_regime
  min: null
  max: null
  unit: null
  note: lumped (one soft hinge) vs independent (serial chain); qualitative in the
    available text
references:
- doi: 10.1115/msec2017-2850
  arxiv: null
  title: Asymmetric Flexure Hinge for Compliant Vibrational Tissue Cutting
  year: 2017
  resolved: true
tags:
- conform
- grasp
- wrap
confidence: 0.75
status: verified
restricted: false
notes: 'Same single source and same DOI as the paired-notch card; it is split out
  because the abstract states a distinct, load-bearing design rule (piecewise rotational
  stiffness versus notch spacing, rotational term dominant). Overlap: mechanism family
  of the registry brick `flexure` (no source card) - this card adds the spacing rule,
  which the brick does not currently record; conceptually adjacent to `vertebra`,
  `fin_ray` and `taper` (biological segmented bending chains) but with no organism
  and no interlocking parts. bio_scale_mm repeats print_scale_mm: 10-60 mm is a printable
  one-piece finger segment, not a biological measurement. Both numbers are mine, and
  the crossover pitch between lumped and independent behaviour is unquantified until
  the full paper (or a coupon sweep) is read. No embedded instructions encountered;
  the seed had no full text to fetch.'
provenance:
  query: monolithic compliant gripper flexure hinge
  seed: s196
  source: crossref
  worker: s196
  batch: 1
---

# Densely spaced multi-notch flexure hinge

Organism: none - engineered multi-notch flexure hinge (compliant-mechanism brick, no organism in the read source).

Structure. A compliant segment carrying several notch hinges in line, with the gap between neighbouring notches treated as a design parameter. The source's own rule of thumb: close notches act as one hinge, far-apart notches act as separate hinges.

Function. Decides whether one printed segment bends broadly along its length or at sharp joint lines, without adding parts or assembly. A template can therefore place compliance by setting notch pitch alone - distributed flexure for a pad that conforms to a concave bowl, discrete joints for a finger.

Mechanism. Neighbouring notches interact through the material between them, so rotational stiffness against notch spacing is piecewise rather than linear: below a spacing the notches lump into one element, above it each notch has to be modelled independently. Since the source found rotational stiffness to dominate the stiffness matrix, this spacing threshold is the main control on where a monolithic finger bends. The abstract gives the rule and no crossover value, so a template must find the pitch by test.

Scale: organism 10 to 60 mm; proposed brick 10 to 60 mm.

References:
- Asymmetric Flexure Hinge for Compliant Vibrational Tissue Cutting (2017), doi:10.1115/msec2017-2850

Notes. Same single source and same DOI as the paired-notch card; it is split out because the abstract states a distinct, load-bearing design rule (piecewise rotational stiffness versus notch spacing, rotational term dominant). Overlap: mechanism family of the registry brick `flexure` (no source card) - this card adds the spacing rule, which the brick does not currently record; conceptually adjacent to `vertebra`, `fin_ray` and `taper` (biological segmented bending chains) but with no organism and no interlocking parts. bio_scale_mm repeats print_scale_mm: 10-60 mm is a printable one-piece finger segment, not a biological measurement. Both numbers are mine, and the crossover pitch between lumped and independent behaviour is unquantified until the full paper (or a coupon sweep) is read. No embedded instructions encountered; the seed had no full text to fetch.
