---
id: blk_hyoid_stiff_core_compliant_shell_rod
name: Hyoid stiff-core compliant-shell rod
organism: Melanerpes formicivorus (acorn woodpecker) hyoid bones
structure: 'Each hyoid bone is a coaxial composite member: a dense, well-mineralised
  inner core inside an outer shell that is measurably more compliant, with section
  shape and area changing along the length while the outer profile of the apparatus
  stays nearly constant. The posterior section keeps the core-and-shell layout but
  has the lowest bending resistance of the chain.'
function: The core lets the rod push and pull the tongue tip against wood without
  buckling, while the compliant shell and the soft posterior zone dissipate the repeated
  20 Hz pecking impact so the rod itself does not fail.
mechanism: 'Nanoindentation mapping gives core moduli up to 27.4 GPa against shell
  moduli up to 8.5 GPa, roughly a 3:1 stiffness step in one continuous member. Stiffness
  is therefore graded by position and by wall composition rather than by an added
  hinge: the anterior element resists bending while the posterior element stays flexible
  to absorb impact. Jung et al. also argue from earlier tensile work that soft-tissue
  sheath thickness varies along the epibranchial (thinner rostrally, thicker mid-shaft),
  which trades internal stiffness for an almost constant outer diameter - the same
  trick a printed shaft can use by holding OD fixed and varying the core.'
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 6.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: core modulus
  min: 8.5
  max: 27.4
  unit: GPa
  note: nanoindentation maxima on cross-sectional regions of the hyoid bone
- name: shell modulus
  min: 1.3
  max: 8.5
  unit: GPa
  note: compliant outer layer, up to 8.5 GPa; 1.3 GPa is the bulk tensile value at
    the paraglossal-basihyal joint
- name: core-to-shell modulus ratio
  min: 3
  max: 3.3
  unit: '-'
  note: 27.4 / 8.5 measured maxima; the design target, not the absolute values
- name: tensile strength of apparatus
  min: 76
  max: 131
  unit: MPa
  note: rostral joint vs epibranchial midsection, earlier tensile study cited by Jung
    et al.
- name: rod outer diameter
  min: 2
  max: 12
  unit: mm
  note: 2-5 mm is the reported bone scale; up to 12 mm for a gripper-scale shaft held
    constant along its length as in the bird
- name: compliant shell wall thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: FDM practical value; biological shell thickness not reported in the text available
- name: compliant posterior zone share of length
  min: 15
  max: 40
  unit: '%'
  note: design proposal to place the low-bending-resistance region proximally, as
    the source locates it
references:
- doi: 10.1016/j.actbio.2016.03.030
  arxiv: null
  title: Structural analysis of the tongue and hyoid apparatus in a woodpecker
  year: 2016
  resolved: true
- doi: 10.1096/fasebj.28.1_supplement.918.9
  arxiv: null
  title: 'Anatomical diversity of the avian feeding system: preliminary analysis of
    the hyolingual apparatus (918.9)'
  year: 2014
  resolved: true
tags:
- reach
- stiffen
- conform
confidence: 0.72
status: verified
restricted: false
notes: 'Distinct from card 1: card 1 is the chain of hinges that gives reach, this
  one is the coaxial section that could be reused for any probe shaft, finger spar
  or wrist strut. No overlap with existing bricks (vertebra, ossicle and fin_ray are
  internal trabecular/cortical bone analogues, not a two-material coaxial rod with
  a graded soft zone). Heiner and Witmer''s note that in ostriches only the ceratobranchial
  ossifies while other elements stay cartilaginous supports a second, all-compliant
  variant of the same brick. print_scale_mm chosen as a 6-12 mm diameter shaft up
  to 120 mm long, i.e. a spar for a 150 mm-class reaching finger; the absolute biological
  moduli are bone values and cannot be printed, so the transferable content is the
  ~3:1 core:shell ratio, the constant outer diameter and the proximal soft zone. Achievable
  on FDM as a PLA or PETG insert rod inside a printed TPU sleeve, or dual-extrusion;
  hence the higher confidence. No source printed this structure, so both evidence
  lists are empty.'
provenance:
  query: woodpecker tongue hyoid apparatus
  seed: s134
  source: openalex
  worker: s134
  batch: 1
---

# Hyoid stiff-core compliant-shell rod

Organism: Melanerpes formicivorus (acorn woodpecker) hyoid bones.

Structure. Each hyoid bone is a coaxial composite member: a dense, well-mineralised inner core inside an outer shell that is measurably more compliant, with section shape and area changing along the length while the outer profile of the apparatus stays nearly constant. The posterior section keeps the core-and-shell layout but has the lowest bending resistance of the chain.

Function. The core lets the rod push and pull the tongue tip against wood without buckling, while the compliant shell and the soft posterior zone dissipate the repeated 20 Hz pecking impact so the rod itself does not fail.

Mechanism. Nanoindentation mapping gives core moduli up to 27.4 GPa against shell moduli up to 8.5 GPa, roughly a 3:1 stiffness step in one continuous member. Stiffness is therefore graded by position and by wall composition rather than by an added hinge: the anterior element resists bending while the posterior element stays flexible to absorb impact. Jung et al. also argue from earlier tensile work that soft-tissue sheath thickness varies along the epibranchial (thinner rostrally, thicker mid-shaft), which trades internal stiffness for an almost constant outer diameter - the same trick a printed shaft can use by holding OD fixed and varying the core.

Scale: organism 2 to 5 mm; proposed brick 6 to 120 mm.

References:
- Structural analysis of the tongue and hyoid apparatus in a woodpecker (2016), doi:10.1016/j.actbio.2016.03.030
- Anatomical diversity of the avian feeding system: preliminary analysis of the hyolingual apparatus (918.9) (2014), doi:10.1096/fasebj.28.1_supplement.918.9

Notes. Distinct from card 1: card 1 is the chain of hinges that gives reach, this one is the coaxial section that could be reused for any probe shaft, finger spar or wrist strut. No overlap with existing bricks (vertebra, ossicle and fin_ray are internal trabecular/cortical bone analogues, not a two-material coaxial rod with a graded soft zone). Heiner and Witmer's note that in ostriches only the ceratobranchial ossifies while other elements stay cartilaginous supports a second, all-compliant variant of the same brick. print_scale_mm chosen as a 6-12 mm diameter shaft up to 120 mm long, i.e. a spar for a 150 mm-class reaching finger; the absolute biological moduli are bone values and cannot be printed, so the transferable content is the ~3:1 core:shell ratio, the constant outer diameter and the proximal soft zone. Achievable on FDM as a PLA or PETG insert rod inside a printed TPU sleeve, or dual-extrusion; hence the higher confidence. No source printed this structure, so both evidence lists are empty.
