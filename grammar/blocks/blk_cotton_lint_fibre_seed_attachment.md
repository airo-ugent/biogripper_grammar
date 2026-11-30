---
id: blk_cotton_lint_fibre_seed_attachment
name: Cotton lint fibre-seed attachment
organism: Cotton (Gossypium spp., ten genotypes, species not stated in the abstract);
  lint fibre layer covering the seed coat
structure: Thousands of slender single-cell lint fibres anchored across a curved seed
  coat, forming a soft fibrous sleeve around the seed, with a shorter fuzz layer beneath.
  The functional unit is the linted seed, a fibre array bonded to a rounded substrate.
function: In the plant the fibres surround and aid dispersal of the seed; in processing
  they must be stripped off it, and the resistance to that stripping is measured as
  fibre-seed attachment force. Ten genotypes spanned a wide, significantly different
  range of that force.
mechanism: 'Hold is cumulative: each filament contributes a small anchoring and entanglement
  force, and the total rises with how long, strong and fine the filaments are, so
  longer stronger cottons with lower micronaire (finer) detached harder. Harder-to-strip
  arrays also raised ginning energy and tore seed-coat fragments off, evidence that
  per-filament anchoring, not a single stiff hook, carries the load. Read as a brick
  design rule: a napped/loop-side filament array grips a rough or hooked counter-surface
  in proportion to filament length, fineness and areal count, and its cost is peeling
  energy.'
bio_scale_mm:
- 8.0
- 16.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: filament length
  min: 3
  max: 10
  unit: mm
  note: Scout proposal; the source only reports that attachment force grows with fibre
    length, no absolute values.
- name: filament diameter
  min: 0.3
  max: 0.8
  unit: mm
  note: Scout proposal, near what a 0.4 mm nozzle can lay as a free-standing or bridged
    nap.
- name: filament areal density
  min: 30
  max: 200
  unit: per cm^2
  note: Scout proposal; the mechanism is many-small-engagements, so density is the
    main force knob.
- name: nap backing thickness
  min: 1.5
  max: 4
  unit: mm
  note: Scout proposal for the TPU/PETG layer the filaments root into.
- name: anchor substrate curvature radius
  min: 4
  max: 20
  unit: mm
  note: Scout proposal; fibres are anchored on a curved seed coat, mirrored here by
    a rounded fingertip shell.
- name: patch footprint
  min: 15
  max: 40
  unit: mm
  note: Fingertip pad size chosen to match the library's existing tip-family bricks.
- name: media/loop retention energy proxy
  min: null
  max: null
  unit: J
  note: The source's net gin-stand energy is the analog of stripping work; no values
    in the abstract, so the range is left open for the bench to fill.
references:
- doi: 10.13031/aea.14325
  arxiv: null
  title: Cotton Genotype Differences in Seed Coat Fragments Related to Seed Fragility
    and Fiber-Seed Attachment Force
  year: 2022
  resolved: true
tags:
- adhere
- grasp
- clean
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Agronomy/ginning paper, not a bio-gripper one, but it is the only source in
  this seed that treats a fibre array''s attachment FORCE as a measured quantity and
  relates it to filament geometry. OVERLAP: complementary side of blk_burdock_burr_hook_on_a_fibre_loop
  (that brick is the hook, this is the loop/fuzz counter-face), and adjacent to pad_bristle,
  blk_angled_bristle_array_anisotropic and blk_vacuum_jammed_interlocked_printed_fabric.
  Use is twofold: a loop-side/napped fingertip that grips fabric or foam and holds
  cleaning media without shedding, and a stripping-force test borrowed from ginning
  (pull the fibre array off its curved anchor and measure work). Abstract gives correlations
  and ''significantly different'' ranges only, never absolute mm or N, so bio_scale_mm
  [8,16] is my estimate for a linted seed and the parameter values are scout proposals;
  the one parameter with no numbers is deliberately left null rather than invented.
  No printed version in any source. Related cotton attachment-force papers hit this
  seed (Boykin 2011 doi 10.13031/2013.38498, Youssef & Ragab 1993 doi 10.21608/ejar.1993.466146)
  but returned empty abstracts and so are not cited.'
provenance:
  query: seed hooks epizoochory attachment force
  seed: o019
  source: crossref
  worker: o019
  batch: 2
---

# Cotton lint fibre-seed attachment

Organism: Cotton (Gossypium spp., ten genotypes, species not stated in the abstract); lint fibre layer covering the seed coat.

Structure. Thousands of slender single-cell lint fibres anchored across a curved seed coat, forming a soft fibrous sleeve around the seed, with a shorter fuzz layer beneath. The functional unit is the linted seed, a fibre array bonded to a rounded substrate.

Function. In the plant the fibres surround and aid dispersal of the seed; in processing they must be stripped off it, and the resistance to that stripping is measured as fibre-seed attachment force. Ten genotypes spanned a wide, significantly different range of that force.

Mechanism. Hold is cumulative: each filament contributes a small anchoring and entanglement force, and the total rises with how long, strong and fine the filaments are, so longer stronger cottons with lower micronaire (finer) detached harder. Harder-to-strip arrays also raised ginning energy and tore seed-coat fragments off, evidence that per-filament anchoring, not a single stiff hook, carries the load. Read as a brick design rule: a napped/loop-side filament array grips a rough or hooked counter-surface in proportion to filament length, fineness and areal count, and its cost is peeling energy.

Scale: organism 8 to 16 mm; proposed brick 15 to 40 mm.

References:
- Cotton Genotype Differences in Seed Coat Fragments Related to Seed Fragility and Fiber-Seed Attachment Force (2022), doi:10.13031/aea.14325

Notes. Agronomy/ginning paper, not a bio-gripper one, but it is the only source in this seed that treats a fibre array's attachment FORCE as a measured quantity and relates it to filament geometry. OVERLAP: complementary side of blk_burdock_burr_hook_on_a_fibre_loop (that brick is the hook, this is the loop/fuzz counter-face), and adjacent to pad_bristle, blk_angled_bristle_array_anisotropic and blk_vacuum_jammed_interlocked_printed_fabric. Use is twofold: a loop-side/napped fingertip that grips fabric or foam and holds cleaning media without shedding, and a stripping-force test borrowed from ginning (pull the fibre array off its curved anchor and measure work). Abstract gives correlations and 'significantly different' ranges only, never absolute mm or N, so bio_scale_mm [8,16] is my estimate for a linted seed and the parameter values are scout proposals; the one parameter with no numbers is deliberately left null rather than invented. No printed version in any source. Related cotton attachment-force papers hit this seed (Boykin 2011 doi 10.13031/2013.38498, Youssef & Ragab 1993 doi 10.21608/ejar.1993.466146) but returned empty abstracts and so are not cited.
