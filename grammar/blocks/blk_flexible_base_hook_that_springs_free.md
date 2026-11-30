---
id: blk_flexible_base_hook_that_springs_free
name: Flexible-base hook that springs free
organism: Circaea lutetiana (enchanter's nightshade) and Galium aparine (cleavers),
  with Agrimonia eupatoria and Geum urbanum in the comparison set
structure: Small dry diaspores bearing recurved hooks whose shafts arise from the
  fruit surface through flexible, jointed bases instead of a fixed flattened foot.
  In G. aparine and C. lutetiana the hooks are stomatal in origin and can deflect
  about more than one axis at the root; Geum's hooks arise from carpels and burdock's
  from bracts.
function: 'Lets a diaspore capture fibres by probability: a yielding hook is pushed
  aside and rotates into the loop rather than shoving the fibre away, so attachment
  succeeds over many approach angles. The same hook then releases by bending open
  instead of snapping, keeping its capture ability over repeated load cycles.'
mechanism: 'A compliant root drops the bending stiffness of the whole hook, so under
  pull-out load the shaft rotates at its base and the trapped fibre escapes over the
  tip before the material reaches its fracture stress. That is why C. lutetiana showed
  the lowest contact separation force of the four species measured and why its hooks
  came out of the test intact and reusable, the behaviour commercial hook-and-loop
  copies. Saunders adds two structural indicators beyond the morphology variables:
  flexible versus fixed base, and the resilience (inverse of Young''s modulus) of
  the shaft material. The insertion zone itself is a stiffness transition, the trick
  nature uses where a stiff filament meets a soft body; finite-element joints built
  the same way were 118 per cent stronger than uniform joints.'
bio_scale_mm:
- 0.1
- 0.3
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: hook shaft thickness
  min: 0.05
  max: 0.1
  unit: mm
  note: 'Saunders: many natural hook examples are about 100 um thick; a printed version
    keeps compliance by using soft filament rather than this thinness'
- name: hook span
  min: 0.2
  max: 0.3
  unit: mm
  note: burdock span 0.25 mm is the only species number in the text; used as the natural
    scale band for small diaspore hooks
- name: shaft base degrees of freedom
  min: 1
  max: 2
  unit: count
  note: fixed single-axis base (A. minus) versus jointed multi-axis base (C. lutetiana,
    G. aparine); the two reported states
- name: hook material Young's modulus
  min: 7
  max: 15
  unit: GPa
  note: cellulose bounds from Gorb's dataset as reported by Saunders; the reusable
    behaviour is the low-flexural-stiffness end of the range achieved by geometry,
    not by a softer biopolymer
- name: contact separation force rank
  min: 1
  max: 4
  unit: rank
  note: C. lutetiana lowest of the four species tested; absolute forces are not in
    the text I read
- name: failure mode
  min: null
  max: null
  unit: null
  note: flexes to release with hook intact (reusable) versus fracture (single use);
    qualitative in the source
- name: printed hook-root flexure diameter
  min: 0.4
  max: 1.0
  unit: mm
  note: my proposal for a TPU hinge at the base of a 2-3 mm hook; no source value,
    since no source printed one
- name: inter-hook spacing
  min: null
  max: null
  unit: null
  note: Seale 2018 lists diameter, curvature and inter-hair spacing as the small geometric
    changes with considerable effect on array mechanics; no numbers given
references:
- doi: 10.1186/s40638-015-0028-5
  arxiv: null
  title: A biomimetic study of natural attachment mechanisms - Arctium minus part
    1
  year: 2015
  resolved: true
- doi: 10.1098/rsif.2012.0913
  arxiv: null
  title: Mechanics of plant fruit hooks
  year: 2013
  resolved: true
- doi: 10.3390/ma9070566
  arxiv: null
  title: A Review of Natural Joint Systems and Numerical Investigation of Bio-Inspired
    GFRP-to-Steel Joints
  year: 2016
  resolved: true
tags:
- capture
- adhere
- lock
- conform
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_burdock_burr_hook_array and blk_burdock_burr_hook_on_a_fibre_loop
  in organism-family but carries the opposite mechanism: a compliant base that releases
  elastically and survives, versus a stiff burdock bract that breaks. This is the
  reusable variant a gripper needs, since a fingertip that shears its hooks on the
  first wipe is a consumable, and it is the easier one to print in Shore 25A-95A TPU.
  Chen et al. 2013 is cited from its abstract only (Euler-Bernoulli force-displacement
  model of fruit hooks in four species, modulus fitted to experiment, proposed for
  Velcro-like materials); the four species'' numeric morphology is not in my excerpts.
  Avgoulas and Sutcliffe is cited for the taxonomy (natural joints grouped as network
  structures, transitional zones of stiffness, bridging connections, hooks, adhesive
  joints) and the +118 per cent FEA result, both from material I read; their stiffness-profile
  optimum is numerical and I did not read the section carrying it. bio_scale_mm is
  weak here and flagged: the readable text gives hook-scale thicknesses only (about
  0.1 mm thick, 0.2-0.3 mm span), not the diaspore diameter for Circaea or Galium,
  so the range is the hook unit, not the whole fruit. No printed evidence in any source
  in this seed.'
provenance:
  query: burr hook attachment animal fur dispersal mechanics
  seed: o003
  source: openalex
  worker: o003
  batch: 2
---

# Flexible-base hook that springs free

Organism: Circaea lutetiana (enchanter's nightshade) and Galium aparine (cleavers), with Agrimonia eupatoria and Geum urbanum in the comparison set.

Structure. Small dry diaspores bearing recurved hooks whose shafts arise from the fruit surface through flexible, jointed bases instead of a fixed flattened foot. In G. aparine and C. lutetiana the hooks are stomatal in origin and can deflect about more than one axis at the root; Geum's hooks arise from carpels and burdock's from bracts.

Function. Lets a diaspore capture fibres by probability: a yielding hook is pushed aside and rotates into the loop rather than shoving the fibre away, so attachment succeeds over many approach angles. The same hook then releases by bending open instead of snapping, keeping its capture ability over repeated load cycles.

Mechanism. A compliant root drops the bending stiffness of the whole hook, so under pull-out load the shaft rotates at its base and the trapped fibre escapes over the tip before the material reaches its fracture stress. That is why C. lutetiana showed the lowest contact separation force of the four species measured and why its hooks came out of the test intact and reusable, the behaviour commercial hook-and-loop copies. Saunders adds two structural indicators beyond the morphology variables: flexible versus fixed base, and the resilience (inverse of Young's modulus) of the shaft material. The insertion zone itself is a stiffness transition, the trick nature uses where a stiff filament meets a soft body; finite-element joints built the same way were 118 per cent stronger than uniform joints.

Scale: organism 0.1 to 0.3 mm; proposed brick 40 to 70 mm.

References:
- A biomimetic study of natural attachment mechanisms - Arctium minus part 1 (2015), doi:10.1186/s40638-015-0028-5
- Mechanics of plant fruit hooks (2013), doi:10.1098/rsif.2012.0913
- A Review of Natural Joint Systems and Numerical Investigation of Bio-Inspired GFRP-to-Steel Joints (2016), doi:10.3390/ma9070566

Notes. Overlaps blk_burdock_burr_hook_array and blk_burdock_burr_hook_on_a_fibre_loop in organism-family but carries the opposite mechanism: a compliant base that releases elastically and survives, versus a stiff burdock bract that breaks. This is the reusable variant a gripper needs, since a fingertip that shears its hooks on the first wipe is a consumable, and it is the easier one to print in Shore 25A-95A TPU. Chen et al. 2013 is cited from its abstract only (Euler-Bernoulli force-displacement model of fruit hooks in four species, modulus fitted to experiment, proposed for Velcro-like materials); the four species' numeric morphology is not in my excerpts. Avgoulas and Sutcliffe is cited for the taxonomy (natural joints grouped as network structures, transitional zones of stiffness, bridging connections, hooks, adhesive joints) and the +118 per cent FEA result, both from material I read; their stiffness-profile optimum is numerical and I did not read the section carrying it. bio_scale_mm is weak here and flagged: the readable text gives hook-scale thicknesses only (about 0.1 mm thick, 0.2-0.3 mm span), not the diaspore diameter for Circaea or Galium, so the range is the hook unit, not the whole fruit. No printed evidence in any source in this seed.
