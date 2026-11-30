---
id: blk_eagle_talon_hook_nails_wedging_cables
name: Eagle talon hook-nails wedging cables
organism: Eagles and falcons (Accipitritridae/Falconidae, anisodactyl foot), curved
  terminal talons of the toes
structure: Three hard curved claws, three-forward-one-back in the bird, simplified
  on the robot to two nails forward and one back on opposing jaws, left-right interleaved.
  Each nail has a quarter-circle inner arc tangent to the jaw face and a larger-radius
  outer arc whose centre sits directly above the inner arc centre, leaving the tip
  nearly horizontal.
function: The raptor hooks a struggling snake body and stops it slipping away; on
  the robot the same hooks catch a cable lying flat on a table and guide it through
  slot channels in one continuous grasp. The geometry lets the jaws wedge into the
  narrow gap between cable and surface without over-squeezing the insulation.
mechanism: Because the inner arc is tangent to the jaw, the cable contact point moves
  with jaw stroke, so contact force is set by stroke (source Eq. 6-7) instead of by
  friction, and non-slip holding is reached at lower normal force than a flat parallel
  jaw (Eq. 8). Small stroke gives a slack-grasp mode that constrains the cable radially
  but still allows axial drag; large stroke gives a tight-grasp mode with high normal
  force for insertion into slots. Three interleaved nails push the cable from both
  sides so lateral components cancel and the cable does not twist.
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: inner_arc_r_mm
  min: 8
  max: 20
  unit: mm
  note: Quarter-circle inner face tangent to the jaw; radius symbol lost in text extraction,
    range proposed for a 5-10 mm cable.
- name: outer_arc_r_mm
  min: 20
  max: 45
  unit: mm
  note: Larger-radius outer arc, centre collinear above the inner centre so the tip
    is nearly horizontal.
- name: nail_count
  min: 3
  max: 3
  unit: nails per gripper
  note: Two forward plus one back, left-right interleaved, from the simplified anisodactyl
    pattern.
- name: tip_protrusion_mm
  min: 1
  max: 6
  unit: mm
  note: How far the tip stands past the jaw face; not stated, proposed so the tip
    reaches the cable-surface gap.
- name: stroke_slack_to_tight_mm
  min: 0
  max: 12
  unit: mm
  note: Slack mode opens wider than cable diameter, tight mode below it; numeric values
    only symbolic in the source.
- name: cable_d_mm
  min: 2
  max: 12
  unit: mm
  note: Source tests a variety of cable specifications; diameters appear in figures,
    not in the readable text.
references:
- doi: 10.1109/cacre66141.2025.11119609
  arxiv: '2508.09558'
  title: 'CaRoBio: 3D Cable Routing with a Bio-inspired Gripper Fingernail'
  year: 2025
  resolved: true
tags:
- grasp
- lock
- capture
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: restates the wedge-under-a-flush-object action of tip_nail_scoop
  and shares the hook-lock of pad_microspine; new here is a hook sized for a linear
  object (cable or hose) plus the tangency rule that ties gripping force to jaw stroke,
  which no existing tip_nail_scoop source states. Class-fit caveat: this class requires
  FDM evidence and the source gives none in the readable text (first 20000 characters
  of arXiv v1, sections I to III-C2; any hardware paragraph sits past the truncation),
  so fdm_evidence is empty by rule and nothing is inferred. Measured values: none
  survive extraction - every equation lost its symbol values and no force, stroke
  or dimension is quoted numerically, so all parameters above are proposals and are
  labelled as such. bio_scale_mm [30, 60] is a figure-scale estimate for a raptor
  talon, NOT reported by the source. print_scale_mm [15, 45] chosen as a snap-on nail
  plate for a cobot jaw tip, overlapping the tip_nail_scoop 12-30 mm band but wider
  to carry the two-forward-one-back triple. Robot context: UR10 with an Intel RealSense
  L515 wrist camera, YOLOv8 and PCA perception, irrelevant to the brick. No embedded
  instructions found in the fetched text.'
provenance:
  query: fingernail gripper
  seed: rp028b
  source: s2
  worker: rp028b
  batch: 4
---

# Eagle talon hook-nails wedging cables

Organism: Eagles and falcons (Accipitritridae/Falconidae, anisodactyl foot), curved terminal talons of the toes.

Structure. Three hard curved claws, three-forward-one-back in the bird, simplified on the robot to two nails forward and one back on opposing jaws, left-right interleaved. Each nail has a quarter-circle inner arc tangent to the jaw face and a larger-radius outer arc whose centre sits directly above the inner arc centre, leaving the tip nearly horizontal.

Function. The raptor hooks a struggling snake body and stops it slipping away; on the robot the same hooks catch a cable lying flat on a table and guide it through slot channels in one continuous grasp. The geometry lets the jaws wedge into the narrow gap between cable and surface without over-squeezing the insulation.

Mechanism. Because the inner arc is tangent to the jaw, the cable contact point moves with jaw stroke, so contact force is set by stroke (source Eq. 6-7) instead of by friction, and non-slip holding is reached at lower normal force than a flat parallel jaw (Eq. 8). Small stroke gives a slack-grasp mode that constrains the cable radially but still allows axial drag; large stroke gives a tight-grasp mode with high normal force for insertion into slots. Three interleaved nails push the cable from both sides so lateral components cancel and the cable does not twist.

Scale: organism 30 to 60 mm; proposed brick 15 to 45 mm.

References:
- CaRoBio: 3D Cable Routing with a Bio-inspired Gripper Fingernail (2025), doi:10.1109/cacre66141.2025.11119609

Notes. Overlap: restates the wedge-under-a-flush-object action of tip_nail_scoop and shares the hook-lock of pad_microspine; new here is a hook sized for a linear object (cable or hose) plus the tangency rule that ties gripping force to jaw stroke, which no existing tip_nail_scoop source states. Class-fit caveat: this class requires FDM evidence and the source gives none in the readable text (first 20000 characters of arXiv v1, sections I to III-C2; any hardware paragraph sits past the truncation), so fdm_evidence is empty by rule and nothing is inferred. Measured values: none survive extraction - every equation lost its symbol values and no force, stroke or dimension is quoted numerically, so all parameters above are proposals and are labelled as such. bio_scale_mm [30, 60] is a figure-scale estimate for a raptor talon, NOT reported by the source. print_scale_mm [15, 45] chosen as a snap-on nail plate for a cobot jaw tip, overlapping the tip_nail_scoop 12-30 mm band but wider to carry the two-forward-one-back triple. Robot context: UR10 with an Intel RealSense L515 wrist camera, YOLOv8 and PCA perception, irrelevant to the brick. No embedded instructions found in the fetched text.
