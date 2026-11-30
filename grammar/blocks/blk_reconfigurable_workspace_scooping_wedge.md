---
id: blk_reconfigurable_workspace_scooping_wedge
name: Reconfigurable workspace scooping wedge tip
organism: 'none (device part: reconfigurable-workspace soft gripper with a compliant
  scooping wedge edge and a rigidised reach mode)'
structure: One soft gripper whose compliant structures and pneumatic chambers change
  its own workspace between grasping modes, with actuator geometry and material dictated
  by finite-element analysis so the finger can present either a wide enveloping cage
  or a shallow, stiff scooping edge that stays close to a flat surface.
function: Switches a single end-effector between scooping loose granular material,
  lifting very thin items off a flat surface and grasping large convex, non-convex
  and deformable payloads up to 1.4 kg, growing its grasping workspace volume by 397%.
  The thin-film pick and the granular scoop are precisely the two jobs a wedge edge
  must do on a cleaning gripper.
mechanism: Reconfiguring which chambers inflate changes the reachable envelope, so
  the same finger trades compliance for a shallower, defined insertion path when a
  leading edge has to slip under something. That edge acts as a wedge, entering under
  granular material and thin sheets, after which the compliant body carries and retains
  the load. Finite-element sizing keeps the chosen mode holding its geometry against
  the payload instead of bulging, which is what makes a 1.4 kg grasp possible from
  a soft body.
bio_scale_mm:
- 150.0
- 400.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: min_granular_radius_mm
  min: 1.5
  max: 1.5
  unit: mm
  note: smallest granular item radius the gripper reliably scoops
- name: min_item_thickness_mm
  min: 0.3
  max: 0.3
  unit: mm
  note: thinnest item picked from a flat surface, 300 um - a proxy for the leading-edge
    sharpness a wedge tip must hold
- name: max_payload_kg
  min: 1.4
  max: 1.4
  unit: kg
  note: largest mass grasped across convex, non-convex and deformable items
- name: workspace_gain_pct
  min: 397.0
  max: 397.0
  unit: '%'
  note: increase in grasping workspace volume from reconfiguring the modes
- name: lip_edge_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: 'proposal: thinnest reliable single-perimeter FDM leading edge on a printed
    scoop lip; the source gives no geometry (abstract only read)'
- name: lip_angle_deg
  min: 10.0
  max: 30.0
  unit: deg
  note: proposal, inside the existing tip_nail_scoop wedge_deg band of 10-45
references:
- doi: 10.1089/soro.2021.0225
  arxiv: null
  title: A Multimodal, Reconfigurable Workspace Soft Gripper for Advanced Grasping
    Tasks
  year: 2022
  resolved: true
tags:
- grasp
- capture
- conform
- clean
confidence: 0.4
status: verified
restricted: false
notes: Abstract only - no text_file for this hit and no fabrication statement in the
  abstract, so both evidence lists are empty and the class gate (FDM evidence required)
  is unmet. The two source numbers that matter for a printed brick are the 300 um
  thin-item pick and the 1.5 mm granular scoop radius, which set the edge sharpness
  a printed lip must approach. Confidence 0.4 because an about 0.4 mm FDM lip is an
  order of magnitude blunter than the demonstrated edge and because the gripper itself
  is elastomeric and pneumatic. bio_scale_mm [150, 400] is my estimate of the grasping
  envelope implied by the 1.4 kg payload and the 397% workspace gain, since no scale
  is reported; print_scale_mm [15, 40] is only the scooping wedge tip segment, which
  is the piece we would template. OVERLAPS tip_nail_scoop (nail-backed slanted peeling
  lip, replaceable nail lip for thin-card scoop, one-way compliant fingertip edge)
  and would be a second data point for its 0.5-6 mm protrusion and 10-45 deg wedge
  bands; the new content is the workspace-reconfiguration argument - same edge, two
  insertion depths - which no existing tip brick carries.
provenance:
  query: wedge fingertip gripper
  seed: rp028a
  source: openalex
  worker: rp028a
  batch: 4
---

# Reconfigurable workspace scooping wedge tip

Organism: none (device part: reconfigurable-workspace soft gripper with a compliant scooping wedge edge and a rigidised reach mode).

Structure. One soft gripper whose compliant structures and pneumatic chambers change its own workspace between grasping modes, with actuator geometry and material dictated by finite-element analysis so the finger can present either a wide enveloping cage or a shallow, stiff scooping edge that stays close to a flat surface.

Function. Switches a single end-effector between scooping loose granular material, lifting very thin items off a flat surface and grasping large convex, non-convex and deformable payloads up to 1.4 kg, growing its grasping workspace volume by 397%. The thin-film pick and the granular scoop are precisely the two jobs a wedge edge must do on a cleaning gripper.

Mechanism. Reconfiguring which chambers inflate changes the reachable envelope, so the same finger trades compliance for a shallower, defined insertion path when a leading edge has to slip under something. That edge acts as a wedge, entering under granular material and thin sheets, after which the compliant body carries and retains the load. Finite-element sizing keeps the chosen mode holding its geometry against the payload instead of bulging, which is what makes a 1.4 kg grasp possible from a soft body.

Scale: organism 150 to 400 mm; proposed brick 15 to 40 mm.

References:
- A Multimodal, Reconfigurable Workspace Soft Gripper for Advanced Grasping Tasks (2022), doi:10.1089/soro.2021.0225

Notes. Abstract only - no text_file for this hit and no fabrication statement in the abstract, so both evidence lists are empty and the class gate (FDM evidence required) is unmet. The two source numbers that matter for a printed brick are the 300 um thin-item pick and the 1.5 mm granular scoop radius, which set the edge sharpness a printed lip must approach. Confidence 0.4 because an about 0.4 mm FDM lip is an order of magnitude blunter than the demonstrated edge and because the gripper itself is elastomeric and pneumatic. bio_scale_mm [150, 400] is my estimate of the grasping envelope implied by the 1.4 kg payload and the 397% workspace gain, since no scale is reported; print_scale_mm [15, 40] is only the scooping wedge tip segment, which is the piece we would template. OVERLAPS tip_nail_scoop (nail-backed slanted peeling lip, replaceable nail lip for thin-card scoop, one-way compliant fingertip edge) and would be a second data point for its 0.5-6 mm protrusion and 10-45 deg wedge bands; the new content is the workspace-reconfiguration argument - same edge, two insertion depths - which no existing tip brick carries.
