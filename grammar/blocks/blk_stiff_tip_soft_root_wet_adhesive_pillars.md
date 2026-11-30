---
id: blk_stiff_tip_soft_root_wet_adhesive_pillars
name: Stiff-tip soft-root wet adhesive pillars
organism: Rhacophoridae tree frog toe pad, mimicked by composite micropillars
structure: 'A field of micropillars whose modulus falls from tip to root: the pillar
  stalk is loaded with nanoparticles dispersed in a gradient along its height, so
  the contact end is stiff and the base is soft. The pillars stand on a soft backing
  at their roots.'
function: For the animal, a graded surface layer makes contact easily on rough and
  wet substrates yet resists being peeled off, so one pad both wets the surface and
  holds. The artificial version is meant to stick on dry and wet surfaces and keep
  doing so over repeated use.
mechanism: 'The stiff tip conforms locally and forms contact while the soft root lets
  the whole pillar deflect, and the modulus gradient along the pillar height raises
  the peak stress during detachment, so contact formation and pull-off resistance,
  which usually trade off against each other, are obtained in the same element. Against
  plain PDMS micropillars the gradient pillars reached 2.3x the dry and 5.6x the wet
  adhesion, held up over 200 attachment/detachment cycles, and were self-cleaning.
  The print translation is a per-pillar stiffness schedule: full-density or hard-filament
  tops and a low-density root, or a second harder material switched near the tip.'
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- PDMS micropillar arrays with gradient-dispersed CaCO3 nanoparticles (GP), cast from
  a mould, with pure PDMS pillars (PP) as the control - Quan Liu et al., 2022 (moulding,
  not a print)
actuation:
- passive
- host_jaw
parameters:
- name: pad_diameter
  min: 20
  max: 45
  unit: mm
  note: fingertip adhesion pad; our choice
- name: pillar_height
  min: 2
  max: 8
  unit: mm
  note: proposed; the abstract gives no pillar dimensions, and a graded tip-to-root
    needs several mm of height to print at all
- name: pillar_diameter
  min: 1
  max: 4
  unit: mm
  note: proposed; must stay above the nozzle so the gradient survives the toolpath
- name: pillar_pitch
  min: 1.5
  max: 6
  unit: mm
  note: proposed; keeps the roots soft and the tips independent
- name: tip_to_root_modulus_ratio
  min: 2
  max: 10
  unit: '-'
  note: source demonstrates a gradient but reports no ratio; proposed range for variable-infill
    TPU
- name: filler_or_infill_gradient
  min: 0
  max: 60
  unit: '%'
  note: the CaCO3 loading gradient is not quantified in the abstract; read as printed
    infill percentage rising toward the tip
references:
- doi: 10.3390/biomimetics7040209
  arxiv: null
  title: Gradient Micropillar Array Inspired by Tree Frog for Robust Adhesion on Dry
    and Wet Surfaces
  year: 2022
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'Duplicate by mechanism: this is the same paper the existing blk_gradient_stiffness_frog_pad_micropillars
  brick was built from (PDMS/CaCO3 gradient, 2.3x dry / 5.6x wet, 200 cycles). Kept
  only as a parameter card and as a warning label: the source route is moulded elastomer
  with a nanoparticle gradient, there is no FDM evidence anywhere in it, and a tip-to-root
  modulus gradient per pillar is not achievable with single-nozzle TPU except by a
  crude infill ramp, hence confidence 0.3. A curator may reasonably fold this into
  the existing brick rather than promote it. Self-cleaning and 200-cycle durability
  are the parts worth carrying over to a wiping pad; bio_scale_mm is my estimate,
  the abstract gives no sizes.'
provenance:
  query: tree frog inspired wet friction
  seed: g029
  source: crossref
  worker: g029
  batch: 3
---

# Stiff-tip soft-root wet adhesive pillars

Organism: Rhacophoridae tree frog toe pad, mimicked by composite micropillars.

Structure. A field of micropillars whose modulus falls from tip to root: the pillar stalk is loaded with nanoparticles dispersed in a gradient along its height, so the contact end is stiff and the base is soft. The pillars stand on a soft backing at their roots.

Function. For the animal, a graded surface layer makes contact easily on rough and wet substrates yet resists being peeled off, so one pad both wets the surface and holds. The artificial version is meant to stick on dry and wet surfaces and keep doing so over repeated use.

Mechanism. The stiff tip conforms locally and forms contact while the soft root lets the whole pillar deflect, and the modulus gradient along the pillar height raises the peak stress during detachment, so contact formation and pull-off resistance, which usually trade off against each other, are obtained in the same element. Against plain PDMS micropillars the gradient pillars reached 2.3x the dry and 5.6x the wet adhesion, held up over 200 attachment/detachment cycles, and were self-cleaning. The print translation is a per-pillar stiffness schedule: full-density or hard-filament tops and a low-density root, or a second harder material switched near the tip.

Scale: organism 2 to 8 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- PDMS micropillar arrays with gradient-dispersed CaCO3 nanoparticles (GP), cast from a mould, with pure PDMS pillars (PP) as the control - Quan Liu et al., 2022 (moulding, not a print)

References:
- Gradient Micropillar Array Inspired by Tree Frog for Robust Adhesion on Dry and Wet Surfaces (2022), doi:10.3390/biomimetics7040209

Notes. Duplicate by mechanism: this is the same paper the existing blk_gradient_stiffness_frog_pad_micropillars brick was built from (PDMS/CaCO3 gradient, 2.3x dry / 5.6x wet, 200 cycles). Kept only as a parameter card and as a warning label: the source route is moulded elastomer with a nanoparticle gradient, there is no FDM evidence anywhere in it, and a tip-to-root modulus gradient per pillar is not achievable with single-nozzle TPU except by a crude infill ramp, hence confidence 0.3. A curator may reasonably fold this into the existing brick rather than promote it. Self-cleaning and 200-cycle durability are the parts worth carrying over to a wiping pad; bio_scale_mm is my estimate, the abstract gives no sizes.
