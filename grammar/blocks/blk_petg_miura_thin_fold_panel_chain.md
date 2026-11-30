---
id: blk_petg_miura_thin_fold_panel_chain
name: PETG Miura thin-fold panel chain
organism: None reported (Miura-ori crease pattern, thin-shell post-buckling); nearest
  library biology is insect hind-wing radial pleats and the earwig anal fan
structure: Repeated parallelogram panels printed thick enough to keep their shape,
  joined by deliberately thinner chamfered fold regions that concentrate bending along
  intended crease lines. In the source study the roof and eleven flat strips were
  printed separately and glued into a chain because the assembled model needed to
  stay flexible.
function: Not applicable to an organism; the pattern collapses a surface to a small
  packed volume and deploys it in one motion, tested there as a model for a collapsible
  shelter.
mechanism: One folding degree of freedom collapses the whole pattern, so only the
  crease lines strain; making them thinner than the panels lowers both the folding
  force and the bend radius, which is why fold thickness and print orientation were
  the two variables iterated on printed specimens. The deployed and collapsed states
  are held by a pin dropped through indexed through-holes at 5, 10, 15 and 20 mm.
  Comparable printed Miura sheets survived more than 100 folds under an 11000x load
  (PLA panels wrapped in TPU) and 1000 deployment cycles, so the crease, not the panel,
  is the fatigue item.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 40.0
- 160.0
fdm_evidence:
- Miura-ori panel strips with thinner chamfered living-hinge fold regions, Generic
  PETG on a Bambu A1 Mini (Bambu Studio slicer), Yang 2026
- Multi-material Miura sheet of rigid PLA panels wrapped with flexible TPU, folded
  more than 100 times under an 11000x load, Ye et al. 2023 as reported by Yang 2026
  (secondhand, not read directly)
other_print_evidence:
- Miura sheet produced by additive manufacturing that still withstood mechanical load
  after 1000 repeated deployment cycles, Sun et al. as reported by Yang 2026 (process
  stated only as additive manufacturing)
actuation:
- passive
- other
parameters:
- name: fold region thickness
  min: null
  max: null
  unit: mm
  note: thinner than the panels; the iterated variable, value not in the readable
    text
- name: panel thickness
  min: null
  max: null
  unit: mm
  note: set as thick enough to retain shape
- name: crease chamfer
  min: null
  max: null
  unit: null
  note: chamfered connections concentrate bending on the intended line
- name: print orientation of fold line
  min: null
  max: null
  unit: deg
  note: named by the source as one of the two fold-region variables; no angle published
- name: deployment lock index spacing
  min: 5
  max: 20
  unit: mm
  note: through-holes at 5, 10, 15 and 20 mm for a state-holding pin
- name: mating printed clearance
  min: 0.1
  max: 0.7
  unit: mm
  note: clearance sweep on the companion PLA telescoping model of the same study;
    0.4 mm selected as the smallest gap that moved freely - directly reusable as a
    printed-brick fit tolerance
- name: panel count per chain
  min: 11
  max: 11
  unit: strips
  note: eleven flat strips hand-assembled and glued
- name: deployment cycles without failure
  min: 100
  max: 1000
  unit: cycles
  note: '>100 folds without visible strain (Ye 2023 via Yang) and 1000 cycles (Sun
    via Yang); both secondhand'
references:
- doi: 10.31224/8205
  arxiv: null
  title: 'Small-Scale FDM Prototyping for Early Design of Deployable Structures: Telescoping
    and Origami-Inspired Mechanism Case Studies'
  year: 2026
  resolved: true
tags:
- conform
- reach
- lock
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: stiff panel plus soft crease is already blk_monolithic_thickness_tiered_origami_fold
  and blk_knitted_origami_stiff_panel_soft_crease, and the folding-sheet family is
  brick wrist_waterbomb via blk_constant_force_tapered_waterbomb_panel; the biological
  relatives are blk_beetle_hind_wing_radial_fan_pleats, blk_earwig_anal_fan_ring_fold,
  blk_ladybird_resilin_wing_fold_hinge. Added value: FDM PETG printed evidence for
  a Miura variant specifically, cycle counts, the indexed pin lock, and a printed-fit
  clearance sweep (0.1-0.7 mm, 0.4 mm chosen) that any brick interface can reuse.
  Doubts: the source''s own model was glued from printed strips, not printed monolithically,
  so the one-piece version rests on the secondhand PLA/TPU sheet; the paper''s stated
  limitation is that printed plastic prototypes do not carry structural load at full
  scale. actuation ''other'' is the manual pin indexing of the two end states. bio_scale_mm
  10-40 mm is my estimate for a folded beetle hind wing (no organism size in this
  source); print_scale_mm 40-160 mm is sized as a wrist sleeve panel chain, since
  the source prints build-plate-sized strips and gives no panel dimensions.'
provenance:
  query: TPU living hinge fatigue fused filament fabrication
  seed: t015
  source: openalex
  worker: t015
  batch: 2
---

# PETG Miura thin-fold panel chain

Organism: None reported (Miura-ori crease pattern, thin-shell post-buckling); nearest library biology is insect hind-wing radial pleats and the earwig anal fan.

Structure. Repeated parallelogram panels printed thick enough to keep their shape, joined by deliberately thinner chamfered fold regions that concentrate bending along intended crease lines. In the source study the roof and eleven flat strips were printed separately and glued into a chain because the assembled model needed to stay flexible.

Function. Not applicable to an organism; the pattern collapses a surface to a small packed volume and deploys it in one motion, tested there as a model for a collapsible shelter.

Mechanism. One folding degree of freedom collapses the whole pattern, so only the crease lines strain; making them thinner than the panels lowers both the folding force and the bend radius, which is why fold thickness and print orientation were the two variables iterated on printed specimens. The deployed and collapsed states are held by a pin dropped through indexed through-holes at 5, 10, 15 and 20 mm. Comparable printed Miura sheets survived more than 100 folds under an 11000x load (PLA panels wrapped in TPU) and 1000 deployment cycles, so the crease, not the panel, is the fatigue item.

Scale: organism 10 to 40 mm; proposed brick 40 to 160 mm.

FDM evidence:
- Miura-ori panel strips with thinner chamfered living-hinge fold regions, Generic PETG on a Bambu A1 Mini (Bambu Studio slicer), Yang 2026
- Multi-material Miura sheet of rigid PLA panels wrapped with flexible TPU, folded more than 100 times under an 11000x load, Ye et al. 2023 as reported by Yang 2026 (secondhand, not read directly)

Other print evidence (not FDM):
- Miura sheet produced by additive manufacturing that still withstood mechanical load after 1000 repeated deployment cycles, Sun et al. as reported by Yang 2026 (process stated only as additive manufacturing)

References:
- Small-Scale FDM Prototyping for Early Design of Deployable Structures: Telescoping and Origami-Inspired Mechanism Case Studies (2026), doi:10.31224/8205

Notes. Overlap: stiff panel plus soft crease is already blk_monolithic_thickness_tiered_origami_fold and blk_knitted_origami_stiff_panel_soft_crease, and the folding-sheet family is brick wrist_waterbomb via blk_constant_force_tapered_waterbomb_panel; the biological relatives are blk_beetle_hind_wing_radial_fan_pleats, blk_earwig_anal_fan_ring_fold, blk_ladybird_resilin_wing_fold_hinge. Added value: FDM PETG printed evidence for a Miura variant specifically, cycle counts, the indexed pin lock, and a printed-fit clearance sweep (0.1-0.7 mm, 0.4 mm chosen) that any brick interface can reuse. Doubts: the source's own model was glued from printed strips, not printed monolithically, so the one-piece version rests on the secondhand PLA/TPU sheet; the paper's stated limitation is that printed plastic prototypes do not carry structural load at full scale. actuation 'other' is the manual pin indexing of the two end states. bio_scale_mm 10-40 mm is my estimate for a folded beetle hind wing (no organism size in this source); print_scale_mm 40-160 mm is sized as a wrist sleeve panel chain, since the source prints build-plate-sized strips and gives no panel dimensions.
