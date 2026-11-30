---
id: blk_self_aligning_soft_wiper_pad_tip
name: Self-aligning soft wiper pad tip
organism: none; long-reach cleaning robot end-effector - compliant self-aligning wrist
  behind a soft wiper pad
structure: A short passive wrist section sits between an inline 6-axis force sensor
  and a soft compliant wipe pad, so the pad floats on its own flexure until its face
  lies square to whatever surface it touches. The whole head is carried on a 2-DoF
  (revolute-prismatic) deployable boom working against a flat vertical panel.
function: Wipes dust off a large smooth panel (solar array, viewport, radiator) over
  metre-scale workspaces with a light, steady, perpendicular contact, without needing
  to know the panel's angle and without point overloads that would scratch or skid.
mechanism: 'The passive wrist absorbs the pose error between boom and panel, rotating
  until only the normal component loads the pad, which makes the sensor''s axial reading
  a good estimate of true normal force. A velocity-based admittance loop then converts
  the force error into a small approach/separate velocity (gains retuned from the
  measured task-space compliance, which falls off sharply as the boom extends), while
  a separately commanded tangential velocity supplies the wiping stroke. Force control
  and stroke are therefore decoupled: the pad keeps its load as the boom length changes.'
bio_scale_mm:
- 300.0
- 1000.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_face_w_mm
  min: 25
  max: 60
  unit: mm
  note: wipe face width from a printed fingertip pad up to a jaw-wide wipe face; source
    gives no pad dimensions
- name: pad_skin_t_mm
  min: 1.5
  max: 4
  unit: mm
  note: compliant skin over the aligning element; proposed, not reported
- name: align_flexure_t_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: TPU web thickness that sets how easily the pad squares itself; proposed
- name: align_tilt_deg
  min: 5
  max: 20
  unit: deg
  note: passive tilt range needed to follow panel squareness error; proposed
- name: normal_force_N
  min: 1
  max: 10
  unit: N
  note: demonstrated normal contact range, set point about 2 N; the only force figure
    in the source
- name: sensor_standoff_mm
  min: 15
  max: 30
  unit: mm
  note: space behind the pad for an inline 6-axis sensor so the reading is dominated
    by the normal load; proposed
references:
- doi: null
  arxiv: '2603.29240'
  title: Long-Reach Robotic Cleaning for Lunar Solar Arrays
  year: 2026
  resolved: true
tags:
- wipe
- scrape
- conform
- clean
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'MEASURED: about 2 N normal force held with RMS force error about 0.2 N after
  initial contact, over boom extensions 0.3 m to 1.0 m; normal forces sustained in
  the 1-10 N band; admittance update loop 500 Hz+, tangential trajectory loop about
  10 Hz; whiteboard used as a rigid smooth panel proxy; the main force deviation happens
  exactly when the tangential stroke starts and the authors attribute it to stiction
  of the compliant pad on the surface. bio_scale_mm is not biological - the source
  reports no organism and no pad geometry, so I recorded the demonstrated working
  extension 0.3-1.0 m; print_scale_mm is my proposal for a gripper-mounted wipe pad
  (fingertip 25 mm to jaw-wide 60 mm, inside the 5-150 mm envelope and consistent
  with library pad lengths 8-30 mm). FDM EVIDENCE: none. The paper never says the
  pad or wrist was printed, names no material and no process, so fdm_evidence and
  other_print_evidence are both empty and the class gate ''FDM evidence decides''
  is not met - confidence 0.55 reflects only that the geometry (soft skin on a short
  compliant hinge) is plainly printable in TPU 95A over a PLA/PETG body. OVERLAP:
  nearest existing bricks are pad_core and pad_plain (conforming soft pad faces),
  wrist_cross_flexure (two-axis passive flexure wrist) and wrist_buckle_ring (bimodal
  stiffness wrist); the new content here is the force-regulated wipe face with a self-aligning
  element, which the library has no scraper/squeegee tip for. Also relevant to the
  library''s purpose: the source''s stiction-on-stroke-onset failure is an argument
  for a low-stiction wipe skin rather than a high-friction pad. Reference [8] (Wang
  et al. 2025, iSpaRO) is cited inside this paper for the boom itself but I only saw
  the citation string, so it is not listed.'
provenance:
  query: robotic cleaning tool
  seed: k002
  source: arxiv
  worker: k002
  batch: 4
---

# Self-aligning soft wiper pad tip

Organism: none; long-reach cleaning robot end-effector - compliant self-aligning wrist behind a soft wiper pad.

Structure. A short passive wrist section sits between an inline 6-axis force sensor and a soft compliant wipe pad, so the pad floats on its own flexure until its face lies square to whatever surface it touches. The whole head is carried on a 2-DoF (revolute-prismatic) deployable boom working against a flat vertical panel.

Function. Wipes dust off a large smooth panel (solar array, viewport, radiator) over metre-scale workspaces with a light, steady, perpendicular contact, without needing to know the panel's angle and without point overloads that would scratch or skid.

Mechanism. The passive wrist absorbs the pose error between boom and panel, rotating until only the normal component loads the pad, which makes the sensor's axial reading a good estimate of true normal force. A velocity-based admittance loop then converts the force error into a small approach/separate velocity (gains retuned from the measured task-space compliance, which falls off sharply as the boom extends), while a separately commanded tangential velocity supplies the wiping stroke. Force control and stroke are therefore decoupled: the pad keeps its load as the boom length changes.

Scale: organism 300 to 1000 mm; proposed brick 25 to 60 mm.

References:
- Long-Reach Robotic Cleaning for Lunar Solar Arrays (2026), arXiv:2603.29240

Notes. MEASURED: about 2 N normal force held with RMS force error about 0.2 N after initial contact, over boom extensions 0.3 m to 1.0 m; normal forces sustained in the 1-10 N band; admittance update loop 500 Hz+, tangential trajectory loop about 10 Hz; whiteboard used as a rigid smooth panel proxy; the main force deviation happens exactly when the tangential stroke starts and the authors attribute it to stiction of the compliant pad on the surface. bio_scale_mm is not biological - the source reports no organism and no pad geometry, so I recorded the demonstrated working extension 0.3-1.0 m; print_scale_mm is my proposal for a gripper-mounted wipe pad (fingertip 25 mm to jaw-wide 60 mm, inside the 5-150 mm envelope and consistent with library pad lengths 8-30 mm). FDM EVIDENCE: none. The paper never says the pad or wrist was printed, names no material and no process, so fdm_evidence and other_print_evidence are both empty and the class gate 'FDM evidence decides' is not met - confidence 0.55 reflects only that the geometry (soft skin on a short compliant hinge) is plainly printable in TPU 95A over a PLA/PETG body. OVERLAP: nearest existing bricks are pad_core and pad_plain (conforming soft pad faces), wrist_cross_flexure (two-axis passive flexure wrist) and wrist_buckle_ring (bimodal stiffness wrist); the new content here is the force-regulated wipe face with a self-aligning element, which the library has no scraper/squeegee tip for. Also relevant to the library's purpose: the source's stiction-on-stroke-onset failure is an argument for a low-stiction wipe skin rather than a high-friction pad. Reference [8] (Wang et al. 2025, iSpaRO) is cited inside this paper for the boom itself but I only saw the citation string, so it is not listed.
