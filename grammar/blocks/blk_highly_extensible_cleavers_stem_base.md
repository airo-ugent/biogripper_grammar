---
id: blk_highly_extensible_cleavers_stem_base
name: Highly extensible cleavers stem base
organism: Galium aparine (cleavers)
structure: The lower stem (base plus about 100 mm) is circular in cross-section with
  a solid central core of vascular tissue, while higher up the section becomes four-angled,
  with a ring-like arrangement of vascular tissue and sclerenchyma bundles sitting
  in the corners; the net orientation of wall microfibrils in the secondary xylem
  is 8-9 deg off the long axis. First-order lateral roots take the same role near
  the ground.
function: Because the hooked leaves anchor the shoot to supports that sway, the base
  of the plant is repeatedly stretched; the basal stem and roots stretch a long way
  before breaking instead of snapping or pulling the grip out.
mechanism: Tensile tests give breaking strains of 24 +/- 7 % for the stem base and
  28 +/- 6 % for the first-order lateral roots, far above a normal self-supporting
  herb stem, and the paper is explicit that this is not explained by cellulose microfibrils
  reorienting along the loading axis. What the plant does put in the load path is
  a stretchy solid-cored section at the bottom grading into a lighter corner-stiffened
  four-angled hollow section above, so the compliant part absorbs cyclic pull and
  the stiff part carries the hooks. For a brick, that maps to a printed TPU neck of
  solid or foam core between the hooked pad and the finger, the neck's outer profile
  switching from round to square-with-reinforced-corners as it leaves the pad.
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: breaking strain in tension
  min: 17
  max: 34
  unit: '%'
  note: 24 +/- 7 % stem base, 28 +/- 6 % first-order lateral roots; the extremes are
    the reported mean-SD pair
- name: length of the highly extensible basal zone
  min: 50
  max: 100
  unit: mm
  note: the paper tested the base and the lower 100 mm of stem
- name: wall microfibril angle off the long axis
  min: 8
  max: 9
  unit: deg
  note: measured by polarized light microscopy in secondary xylem; in a print the
    analogous lever is filament lay-up direction
- name: cross-section switch
  min: 0
  max: 1
  unit: boolean
  note: 0 = circular section with a solid core near the base, 1 = four-angled section
    with reinforcing bundles in the corners further up; not a continuum, a two-state
    template variant
- name: corner bundle area fraction
  min: null
  max: null
  unit: null
  note: not quantified in the abstract; a printed template should sweep solid corner
    ribs vs a uniform wall and measure the difference
- name: printed neck length (proposed)
  min: 10
  max: 40
  unit: mm
  note: 'proposed: a tether ahead of a hooked pad on a cobot finger'
- name: printed neck wall thickness (proposed)
  min: 0.8
  max: 3
  unit: mm
  note: proposed span between a solid core and a corner-stiffened thin wall
references:
- doi: 10.1093/aob/mci038
  arxiv: null
  title: Mechanical Adaptations of Cleavers (Galium aparine)
  year: 2004
  resolved: true
- doi: 10.1098/rspb.2010.2038
  arxiv: null
  title: 'Always on the bright side: the climbing mechanism of Galium aparine'
  year: 2010
  resolved: true
- doi: 10.4141/p01-152
  arxiv: null
  title: The biology of Canadian weeds. 121. Galium mollugo L.
  year: 2003
  resolved: true
tags:
- conform
- grasp
- adhere
confidence: 0.5
status: verified
restricted: false
notes: 'NOT A HOOK: taken from the stem and root half of the same seed, this is the
  load-path compliance a hooked pad needs (the gripping surface is anchored, the support
  sways, and the base must eat the cyclic pull), so it belongs to the wrists-and-compliant-mounts
  side of this batch rather than the hooks side. OVERLAP: blk_graded_restoring_stiffness_along_the
  (return_strip) and the two wrist templates (blk_cross_axis_flexural_pivot_wrist_joint,
  blk_constant_force_tapered_waterbomb_panel) are stiffer-and-steered mounts; the
  distinct content here is a large strain-to-failure target (about a quarter elongation)
  plus the round-solid-to-square-corner-stiffened section change, which no existing
  brick has. DOUBT: the source says plainly that the mechanism for the high breaking
  strain is unclear, so this is a geometry-and-target template, not an explained mechanism,
  hence the low confidence. The Canadian weeds abstract (Galium mollugo) was read
  only for the genus'' scrambling, clonally expanding growth habit; it contains no
  hook or mechanical data and is cited as growth-habit context. Stem diameter is not
  reported in the abstract, so no diameter parameter is given.'
provenance:
  query: Galium aparine hooks attachment
  seed: o005
  source: openalex
  worker: o005
  batch: 2
---

# Highly extensible cleavers stem base

Organism: Galium aparine (cleavers).

Structure. The lower stem (base plus about 100 mm) is circular in cross-section with a solid central core of vascular tissue, while higher up the section becomes four-angled, with a ring-like arrangement of vascular tissue and sclerenchyma bundles sitting in the corners; the net orientation of wall microfibrils in the secondary xylem is 8-9 deg off the long axis. First-order lateral roots take the same role near the ground.

Function. Because the hooked leaves anchor the shoot to supports that sway, the base of the plant is repeatedly stretched; the basal stem and roots stretch a long way before breaking instead of snapping or pulling the grip out.

Mechanism. Tensile tests give breaking strains of 24 +/- 7 % for the stem base and 28 +/- 6 % for the first-order lateral roots, far above a normal self-supporting herb stem, and the paper is explicit that this is not explained by cellulose microfibrils reorienting along the loading axis. What the plant does put in the load path is a stretchy solid-cored section at the bottom grading into a lighter corner-stiffened four-angled hollow section above, so the compliant part absorbs cyclic pull and the stiff part carries the hooks. For a brick, that maps to a printed TPU neck of solid or foam core between the hooked pad and the finger, the neck's outer profile switching from round to square-with-reinforced-corners as it leaves the pad.

Scale: organism 50 to 100 mm; proposed brick 15 to 60 mm.

References:
- Mechanical Adaptations of Cleavers (Galium aparine) (2004), doi:10.1093/aob/mci038
- Always on the bright side: the climbing mechanism of Galium aparine (2010), doi:10.1098/rspb.2010.2038
- The biology of Canadian weeds. 121. Galium mollugo L. (2003), doi:10.4141/p01-152

Notes. NOT A HOOK: taken from the stem and root half of the same seed, this is the load-path compliance a hooked pad needs (the gripping surface is anchored, the support sways, and the base must eat the cyclic pull), so it belongs to the wrists-and-compliant-mounts side of this batch rather than the hooks side. OVERLAP: blk_graded_restoring_stiffness_along_the (return_strip) and the two wrist templates (blk_cross_axis_flexural_pivot_wrist_joint, blk_constant_force_tapered_waterbomb_panel) are stiffer-and-steered mounts; the distinct content here is a large strain-to-failure target (about a quarter elongation) plus the round-solid-to-square-corner-stiffened section change, which no existing brick has. DOUBT: the source says plainly that the mechanism for the high breaking strain is unclear, so this is a geometry-and-target template, not an explained mechanism, hence the low confidence. The Canadian weeds abstract (Galium mollugo) was read only for the genus' scrambling, clonally expanding growth habit; it contains no hook or mechanical data and is cited as growth-habit context. Stem diameter is not reported in the abstract, so no diameter parameter is given.
