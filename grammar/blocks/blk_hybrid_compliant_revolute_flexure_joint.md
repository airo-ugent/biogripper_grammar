---
id: blk_hybrid_compliant_revolute_flexure_joint
name: Hybrid compliant revolute flexure joint
organism: none - engineered flexure joint (no organism appears in any hit of this
  seed)
structure: A one-piece printed revolute joint whose rotation comes from flexure hinges,
  combined with a second, non-flexure element, so it is soft about one axis and comparatively
  stiff in the others. The record I could see is title-only, so the geometry of the
  hybrid combination is not described here.
function: Gives a wrist or finger link a single compliant rotational degree of freedom
  with no bearing, pin or assembly, while keeping lateral and torsional rigidity under
  contact load.
mechanism: 'Rotation is produced by elastic bending of the hinges rather than by clearance
  between separate parts, so the joint has no play and needs no assembly. Hinges placed
  so that they bend only for rotation about one axis leave the other deflections to
  the stretching and bulk bending stiffness of the surrounding body, which is much
  higher - the enhanced directional stiffness named in the title. For a wiping wrist
  that asymmetry is the point: the pad pitches to stay flush on a curved or cornered
  surface while the same joint still transmits the sideways force of the cloth without
  wind-up.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 3D-printed hybrid compliant revolute joint (process and material not stated in the
  Crossref record, which returned no abstract), Wang, Kavanagh, Zhang and Hao 2026
actuation:
- passive
parameters:
- name: hinge_mm
  min: null
  max: null
  unit: mm
  note: flexure throat thickness; not in the fetched record. Repo brick flexure spans
    0.4-1.2 mm in grammar/bricks/flexure.yaml.
- name: hinge_len_mm
  min: null
  max: null
  unit: mm
  note: axial length of the flexure throat; unstated
- name: hinge_count
  min: null
  max: null
  unit: null
  note: number of hinges per joint; unstated
- name: pitch_mm
  min: null
  max: null
  unit: mm
  note: segment pitch of the joint block; unstated
- name: width_mm
  min: null
  max: null
  unit: mm
  note: joint width across the hinge axis; unstated
- name: body_wall_mm
  min: null
  max: null
  unit: mm
  note: thickness of the nominally rigid body that carries the off-axis load; unstated
- name: directional_stiffness_ratio
  min: null
  max: null
  unit: ratio
  note: off-axis stiffness divided by on-axis bending stiffness; this is the paper's
    headline claim but no value is in the fetched record
- name: stroke_deg
  min: null
  max: null
  unit: deg
  note: usable rotation before the hinges yield; unstated
references:
- doi: 10.55092/ae20260004
  arxiv: null
  title: Development of a 3D-printed hybrid compliant revolute joint with enhanced
    directional stiffness
  year: 2026
  resolved: true
tags:
- conform
- stiffen
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'Overlap: this is the mechanism of the existing brick flexure (family segment,
  biology ''none'', no source card yet - the brief lists flexure as a registry gap),
  so treat it as a candidate reference for flexure or for a wrist variant of it, not
  as a new biological brick. Honest limits: the Crossref hit carried no abstract and
  the launcher pre-fetched no full text for this seed, so structure and mechanism
  above are written at the level the title supports plus a plain mechanical argument;
  no parameter value, material, print process, print size or stiffness number is taken
  from the paper, because I could not see any. bio_scale_mm is [0,0] deliberately
  - there is no organism, and any non-zero pair would be fabricated. print_scale_mm
  is my own proposal for a wrist-size hinge block (15-60 mm), matching the scale of
  the wrist and dxl_wrist bricks, not a size from the source. confidence 0.3 because
  a geometry I cannot describe cannot be scored for reproducibility; raise it after
  the full text is read. actuation lists only passive: the record says nothing about
  driving, and a joint of this kind is deflected by whatever drives the link it sits
  in (host servo or tendon), which the curator should record on the brick rather than
  here. For promotion: fetch the DOI and pull the hinge layout, the reported stiffness
  ratio and the printing material; criterion 1 needs a built version and this paper
  may well supply one, but not as fetched. No instruction-bearing text was fetched,
  so no embedded instructions were encountered.'
provenance:
  query: compliant universal joint flexure 3D printed
  seed: s148
  source: crossref
  worker: s148
  batch: 1
---

# Hybrid compliant revolute flexure joint

Organism: none - engineered flexure joint (no organism appears in any hit of this seed).

Structure. A one-piece printed revolute joint whose rotation comes from flexure hinges, combined with a second, non-flexure element, so it is soft about one axis and comparatively stiff in the others. The record I could see is title-only, so the geometry of the hybrid combination is not described here.

Function. Gives a wrist or finger link a single compliant rotational degree of freedom with no bearing, pin or assembly, while keeping lateral and torsional rigidity under contact load.

Mechanism. Rotation is produced by elastic bending of the hinges rather than by clearance between separate parts, so the joint has no play and needs no assembly. Hinges placed so that they bend only for rotation about one axis leave the other deflections to the stretching and bulk bending stiffness of the surrounding body, which is much higher - the enhanced directional stiffness named in the title. For a wiping wrist that asymmetry is the point: the pad pitches to stay flush on a curved or cornered surface while the same joint still transmits the sideways force of the cloth without wind-up.

Scale: organism 0 to 0 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- 3D-printed hybrid compliant revolute joint (process and material not stated in the Crossref record, which returned no abstract), Wang, Kavanagh, Zhang and Hao 2026

References:
- Development of a 3D-printed hybrid compliant revolute joint with enhanced directional stiffness (2026), doi:10.55092/ae20260004

Notes. Overlap: this is the mechanism of the existing brick flexure (family segment, biology 'none', no source card yet - the brief lists flexure as a registry gap), so treat it as a candidate reference for flexure or for a wrist variant of it, not as a new biological brick. Honest limits: the Crossref hit carried no abstract and the launcher pre-fetched no full text for this seed, so structure and mechanism above are written at the level the title supports plus a plain mechanical argument; no parameter value, material, print process, print size or stiffness number is taken from the paper, because I could not see any. bio_scale_mm is [0,0] deliberately - there is no organism, and any non-zero pair would be fabricated. print_scale_mm is my own proposal for a wrist-size hinge block (15-60 mm), matching the scale of the wrist and dxl_wrist bricks, not a size from the source. confidence 0.3 because a geometry I cannot describe cannot be scored for reproducibility; raise it after the full text is read. actuation lists only passive: the record says nothing about driving, and a joint of this kind is deflected by whatever drives the link it sits in (host servo or tendon), which the curator should record on the brick rather than here. For promotion: fetch the DOI and pull the hinge layout, the reported stiffness ratio and the printing material; criterion 1 needs a built version and this paper may well supply one, but not as fetched. No instruction-bearing text was fetched, so no embedded instructions were encountered.
