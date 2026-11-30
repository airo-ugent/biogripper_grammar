---
id: blk_dense_bristle_field_transmitting
name: Dense bristle field transmitting sustained shear
organism: None reported (artificial brush bristles on a soft robotic scrubbing arm)
structure: 'A brush pad: many long slender bristles standing out of a compliant backing,
  so that the target is touched only at bristle tips and every tip can bend sideways
  on its own, carried on the tip of a soft continuum arm.'
function: It lets a compliant arm press and twist continuously into a surface to remove
  adhered residue, burnt food from a plate and sticky preserve from a seat, with an
  average 99.7 percent removal; a flat soft tip cannot deliver that load because it
  slips or lifts off.
mechanism: Each bristle is a lateral spring that bends before it slips, so the array
  stores shear while each tip keeps its own normal load as the surface curves away
  underneath it. Adding bristles adds transmitted torque, which is the load path the
  soft arm itself cannot close. The friction of such a population is well written
  as rate-and-state behaviour whose internal state is the deflection of the bristles,
  so the pad's resistance depends on sliding speed and contact history, and bounded,
  passive behaviour follows from viscoelastic bristle elements.
bio_scale_mm:
- 8.0
- 53.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: contamination removed
  min: 99.7
  max: 99.7
  unit: '%'
  note: average over the scrubbing trials reported in the abstract (Kowalewski et
    al. 2025)
- name: bristle length
  min: 8
  max: 53
  unit: mm
  note: bounds taken from the bristle lengths actually built in this seed's papers
    (8 mm free length, Cicconofri et al. 2017; 53 mm artificial bristle, Hu et al.
    2026); the scrubbing paper gives none
- name: bristle spacing
  min: null
  max: null
  unit: mm
  note: not reported by any source here; the parameter a pad_bristle template must
    sweep, since spacing trades contact count against drainage
- name: normal preload on the pad
  min: null
  max: null
  unit: N
  note: the scrubbing paper controls force through a learned elasticity model but
    the abstract reports no value
- name: sustained scrub torque
  min: null
  max: null
  unit: N m
  note: the paper's headline claim is that bristles let a soft arm hold continuous
    torque; the magnitude is in the body text, not the abstract
- name: bristle lateral stiffness
  min: null
  max: null
  unit: N/m
  note: the sum over the field is what the arm feels; from the viscoelastic bristle-element
    models of Romano et al. 2026
- name: pre-slip deflection fraction
  min: null
  max: null
  unit: dimensionless
  note: 'rate-and-state internal variable: how far the bristles bend before the pad
    slips, which sets whether the stroke shears residue or skates over it'
references:
- doi: null
  arxiv: '2507.06053'
  title: 'SCCRUB: Surface Cleaning Compliant Robot Utilizing Bristles'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2601.13799'
  title: Linear viscoelastic rheological FrBD models
  year: 2026
  resolved: true
tags:
- brush
- scrape
- wipe
- clean
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: the most direct task-match in this seed - a bristle pad that cleans
  by sustained press-and-twist is exactly what pad_bristle was registered for, and
  this card is the design-target evidence for it (S1-S4 wiping and I1-I4 brush station).
  It overlaps the anisotropic-friction card only in that both use tall bristles; here
  the point is the population carrying shear, not tilt asymmetry. It also supplies
  the load case for the compliant wrist bricks: the bristle field is what keeps a
  pad flush on a curved target while torque is applied. SCALE CHOICE: 20-60 mm pad
  carrying an 8-25 mm bristle field, chosen from the two built bristle lengths in
  this seed rather than from any brush dimension in the scrubbing paper, whose geometry
  the abstract does not give. CAVEATS: confidence is high for printability (a bristled
  pad is the easiest member of this class to print, and FDM stringing is a known route)
  but this seed contains NO printed-bristle evidence at all for it; the curator should
  pair it with seeds s090 and s095 (3D printed hair, FDM stringing bristles) before
  promotion. Only abstracts were available for both sources, so most parameters are
  null. Friction-model paper Romano et al. 2026 supports the design rule (a bristle
  population as the internal state of friction) and contributes no organism.'
provenance:
  query: bristle robot
  seed: s085
  source: arxiv
  worker: s085
  batch: 1
---

# Dense bristle field transmitting sustained shear

Organism: None reported (artificial brush bristles on a soft robotic scrubbing arm).

Structure. A brush pad: many long slender bristles standing out of a compliant backing, so that the target is touched only at bristle tips and every tip can bend sideways on its own, carried on the tip of a soft continuum arm.

Function. It lets a compliant arm press and twist continuously into a surface to remove adhered residue, burnt food from a plate and sticky preserve from a seat, with an average 99.7 percent removal; a flat soft tip cannot deliver that load because it slips or lifts off.

Mechanism. Each bristle is a lateral spring that bends before it slips, so the array stores shear while each tip keeps its own normal load as the surface curves away underneath it. Adding bristles adds transmitted torque, which is the load path the soft arm itself cannot close. The friction of such a population is well written as rate-and-state behaviour whose internal state is the deflection of the bristles, so the pad's resistance depends on sliding speed and contact history, and bounded, passive behaviour follows from viscoelastic bristle elements.

Scale: organism 8 to 53 mm; proposed brick 20 to 60 mm.

References:
- SCCRUB: Surface Cleaning Compliant Robot Utilizing Bristles (2025), arXiv:2507.06053
- Linear viscoelastic rheological FrBD models (2026), arXiv:2601.13799

Notes. OVERLAP: the most direct task-match in this seed - a bristle pad that cleans by sustained press-and-twist is exactly what pad_bristle was registered for, and this card is the design-target evidence for it (S1-S4 wiping and I1-I4 brush station). It overlaps the anisotropic-friction card only in that both use tall bristles; here the point is the population carrying shear, not tilt asymmetry. It also supplies the load case for the compliant wrist bricks: the bristle field is what keeps a pad flush on a curved target while torque is applied. SCALE CHOICE: 20-60 mm pad carrying an 8-25 mm bristle field, chosen from the two built bristle lengths in this seed rather than from any brush dimension in the scrubbing paper, whose geometry the abstract does not give. CAVEATS: confidence is high for printability (a bristled pad is the easiest member of this class to print, and FDM stringing is a known route) but this seed contains NO printed-bristle evidence at all for it; the curator should pair it with seeds s090 and s095 (3D printed hair, FDM stringing bristles) before promotion. Only abstracts were available for both sources, so most parameters are null. Friction-model paper Romano et al. 2026 supports the design rule (a bristle population as the internal state of friction) and contributes no organism.
