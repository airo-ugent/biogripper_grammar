---
id: blk_beetle_hind_wing_radial_fan_pleats
name: Beetle hind-wing radial fan pleats
organism: Coccinellidae (ladybirds); Coleoptera folding hind wings
structure: 'The wing carries several longitudinal fold lines that converge toward
  the base, so the membrane packs as a stack of narrow pleats: near-inextensible vein
  panels separated by membrane creases, in a fixed stacking order.'
function: It stows a large flight surface into a thin wedge under short elytra and
  lets it open flat again in one stroke.
mechanism: 'Because the panels barely stretch, the fold is close to rigid-foldable:
  driving the base propagates through every crease, so one input sets the whole deployed
  or stowed state. The same pattern that packs the surface also makes it flat and
  in-plane stiff once open, and pleat depth trades stowed volume against deployed
  area. This is the biological counterpart of the periodic rigid-origami tessellations
  Tachi analyses.'
bio_scale_mm:
- 4.0
- 12.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: pleat_count
  min: 4
  max: 12
  unit: count
  note: number of panels around a sleeve or along a finger
- name: pleat_depth_mm
  min: 2.0
  max: 10.0
  unit: mm
  note: how far the pleat stands out; sets stowed volume
- name: panel_base_width_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: vein-panel width at the converging end
- name: crease_angle_deg
  min: 0
  max: 160
  unit: deg
  note: dihedral stroke per crease
- name: crease_wall_thickness_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: hinge thickness at each pleat line
- name: pleat_length_mm
  min: 20.0
  max: 60.0
  unit: mm
  note: axial length of the pleated band
- name: convergence_offset_mm
  min: 0.0
  max: 6.0
  unit: mm
  note: how far the fold lines miss a single point; controls jamming of the stack
- name: panel_rib_height_mm
  min: 0.6
  max: 2.5
  unit: mm
  note: edge rib stiffening each panel
references:
- doi: 10.1090/mbk/095.1/10
  arxiv: null
  title: Rigid folding of periodic origami tessellations
  year: 2015
  resolved: true
- doi: 10.1111/j.1095-8312.1985.tb00157.x
  arxiv: null
  title: 'Dimorphism of wings, wing-folding and wing-toiletry devices in the ladybird,
    Rhyzobius litura (F.) (Coleoptera: Coccinellidae), with a discussion of inter-population
    variation in this and other wing-dimorphic beetle species'
  year: 1985
  resolved: true
- doi: 10.1201/9780429059179-5
  arxiv: null
  title: 'Folding Cones (in: Curved-Folding Origami Design)'
  year: 2019
  resolved: true
- doi: 10.1007/s10853-019-04326-6
  arxiv: null
  title: 'Asian ladybird folding and unfolding of hind wing: biomechanical properties
    of resilin in affecting the tensile strength of the folding area'
  year: 2020
  resolved: true
tags:
- conform
- stiffen
- wipe
- wrap
confidence: 0.52
status: verified
restricted: false
notes: 'Use: a pleated sleeve or skin that keeps a wiping pad flush on a convex pipe
  or inside a concave bowl, and folds flat for stowage; deployed panels give in-plane
  stiffness without vacuum. OVERLAP: partly duplicates the origami/kirigami gripper
  material that seeds s193, s194 and s195 should return (same class, different query),
  and overlaps `flexure` (hinge) and `pad_plain` (plain tip pad) - curator should
  dedupe before promoting. Bio half of the card is title-only evidence: neither the
  Hammond 1985 nor the Song 2020 record carried an abstract or a full text in this
  batch, and the Mitani/Tachi chapters are engineering references (fold kinematics,
  no organism, no prints seen), so no pleat angle, panel count or fold-line spacing
  here is a source number. bio_scale_mm estimated for a coccinellid hind wing; print_scale_mm
  is a pleated fingertip band (30-80 mm) sized to wrap a 2F-85-class finger. Both
  print-evidence lists empty because nothing seen reports a print. No instruction
  text found in the hits file.'
provenance:
  query: ladybird wing folding origami
  seed: s199
  source: crossref
  worker: s199
  batch: 1
---

# Beetle hind-wing radial fan pleats

Organism: Coccinellidae (ladybirds); Coleoptera folding hind wings.

Structure. The wing carries several longitudinal fold lines that converge toward the base, so the membrane packs as a stack of narrow pleats: near-inextensible vein panels separated by membrane creases, in a fixed stacking order.

Function. It stows a large flight surface into a thin wedge under short elytra and lets it open flat again in one stroke.

Mechanism. Because the panels barely stretch, the fold is close to rigid-foldable: driving the base propagates through every crease, so one input sets the whole deployed or stowed state. The same pattern that packs the surface also makes it flat and in-plane stiff once open, and pleat depth trades stowed volume against deployed area. This is the biological counterpart of the periodic rigid-origami tessellations Tachi analyses.

Scale: organism 4 to 12 mm; proposed brick 30 to 80 mm.

References:
- Rigid folding of periodic origami tessellations (2015), doi:10.1090/mbk/095.1/10
- Dimorphism of wings, wing-folding and wing-toiletry devices in the ladybird, Rhyzobius litura (F.) (Coleoptera: Coccinellidae), with a discussion of inter-population variation in this and other wing-dimorphic beetle species (1985), doi:10.1111/j.1095-8312.1985.tb00157.x
- Folding Cones (in: Curved-Folding Origami Design) (2019), doi:10.1201/9780429059179-5
- Asian ladybird folding and unfolding of hind wing: biomechanical properties of resilin in affecting the tensile strength of the folding area (2020), doi:10.1007/s10853-019-04326-6

Notes. Use: a pleated sleeve or skin that keeps a wiping pad flush on a convex pipe or inside a concave bowl, and folds flat for stowage; deployed panels give in-plane stiffness without vacuum. OVERLAP: partly duplicates the origami/kirigami gripper material that seeds s193, s194 and s195 should return (same class, different query), and overlaps `flexure` (hinge) and `pad_plain` (plain tip pad) - curator should dedupe before promoting. Bio half of the card is title-only evidence: neither the Hammond 1985 nor the Song 2020 record carried an abstract or a full text in this batch, and the Mitani/Tachi chapters are engineering references (fold kinematics, no organism, no prints seen), so no pleat angle, panel count or fold-line spacing here is a source number. bio_scale_mm estimated for a coccinellid hind wing; print_scale_mm is a pleated fingertip band (30-80 mm) sized to wrap a 2F-85-class finger. Both print-evidence lists empty because nothing seen reports a print. No instruction text found in the hits file.
