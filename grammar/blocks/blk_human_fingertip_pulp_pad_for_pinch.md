---
id: blk_human_fingertip_pulp_pad_for_pinch
name: Human fingertip pulp pad for pinch
organism: Homo sapiens (human fingertip), as reproduced on an anthropomorphic tendon-driven
  robotic hand
structure: The fingertip carries a thick, very compliant soft-tissue pulp wrapped
  around a rigid distal phalanx, with a stiff dorsal plate (nail) behind it; the robotic
  version in the source is two rigid finger links sheathed in soft 'skin and tissue'
  enhancement layers, with a negative-pressure suction module built into each fingertip.
  In both cases the contact face is a soft shell over a non-yielding core.
function: It lets the tip conform to and frictionally hold thin, flat or slender objects
  in a two-finger precision pinch at low force, and the suction variant lifts delicate
  single sheets that an edge pinch would only push aside. For a cleaning gripper this
  is the geometry for picking up and holding a wipe, napkin or foil against a counter-face.
mechanism: The soft shell deforms locally so the real contact area and friction against
  the sheet rise, while the rigid core resists bulk deflection and concentrates the
  load at the pinch line. The stiff dorsal/back plate gives the pad a non-yielding
  counter-face, so the thin object is squeezed between two hard-supported surfaces
  instead of being folded or slipped away. Where friction alone is insufficient, local
  negative pressure at the tip adds normal load directly over the sheet, which is
  how the robotic hand performs single-finger delicate manipulation and two-finger
  pinch with the same end-effector.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- vacuum
- host_jaw
- passive
parameters:
- name: skin_layer_thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: 'PROPOSAL, not in sources: wall thickness of the compliant TPU sheath over
    a rigid core (pulp analogue).'
- name: skin_hardness
  min: 20
  max: 60
  unit: Shore 00
  note: 'PROPOSAL, not in sources: pulp-analogue hardness window that gives conformity
    without losing the rigid back-plate.'
- name: contact_patch_width
  min: 6
  max: 14
  unit: mm
  note: PROPOSAL sized from the human fingertip contact face; no dimension is reported
    in either abstract.
- name: tip_suction_recess_diameter
  min: 4
  max: 10
  unit: mm
  note: 'PROPOSAL: the source describes a fingertip suction module actuated by regulating
    negative pressure but gives no chamber size.'
- name: negative_pressure
  min: 10
  max: 40
  unit: kPa below ambient
  note: PROPOSAL, not in sources; keep low so delicate sheets are held without being
    drawn deep into the recess.
- name: pinch_force
  min: 1
  max: 10
  unit: N
  note: PROPOSAL. Bergeron 2024 is cited because it targets pinch forces below the
    resolution of standard dynamometers, but its abstract reports no values.
references:
- doi: 10.3390/robotics8030067
  arxiv: null
  title: Pinch Grasp and Suction for Delicate Object Manipulations Using Modular Anthropomorphic
    Robotic Gripper with Soft Layer Enhancements
  year: 2019
  resolved: true
- doi: 10.3390/s24175768
  arxiv: null
  title: Pressure Sensors for Evaluating Hand Grasp and Pinch
  year: 2024
  resolved: true
tags:
- grasp
- conform
- adhere
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: mostly redundant with the existing pad_plain tip brick and with the
  batch class ''conforming pads and skins''; the incremental content is (a) an explicit
  soft-shell-over-rigid-core pinch geometry and (b) a tip suction recess for thin
  flat media, which is a media-handling feature pad_plain lacks. Sensors-based tip
  overlap with pad_pocket is separate (that brick is Hall-taxel sensing, this one
  is pneumatic holding). EVIDENCE IS THIN: this card is built from abstracts only
  - the seed directory has no text_file entries, so no full text was read. The Ponraj
  2019 abstract describes soft enhancement layers and a suction module but never names
  a manufacturing process, so both fdm_evidence and other_print_evidence are deliberately
  empty (no inference allowed). No dimension, hardness, pressure or force appears
  in either abstract: bio_scale_mm [10, 20] is a typical adult human fingertip pad
  carried as a design assumption, not a source measurement, and every parameter range
  above is flagged PROPOSAL. print_scale_mm [15, 35] was chosen as a fingertip cap
  that mounts over an existing tip or host_jaw brick rather than scaled from the biological
  unit. Bergeron 2024 is a measurement/evaluation reference (ultra-soft latex chamber
  plus differential pressure for very low pinch forces), not a mechanism source; it
  is included only to anchor the low-force requirement. MISSED LEAD worth a fetch:
  10.1109/icra40945.2020.9196963 ''Comparison of Constrained and Unconstrained Human
  Grasp Forces Using Fingernail Imaging and Visual Servoing'' (ICRA 2020, Mascaro)
  is the only hit that speaks to the fingernail half of the seed - the nail as a rigid
  dorsal back-plate - but it returned title only, with no abstract and no text, so
  under the rules I did not cite it or build the nail element into a card. Do not
  cut a nail counter-plate brick from this seed. OTHER HITS NON-INFORMATIVE for bricks:
  three PeerJ figure DOIs (10.7717/peerj.13108/fig-3, fig-4, fig-5 - elephant trunk-tip
  deformation during grasping, captions only, and already covered by blk_log_spiral),
  two IEEE supplemental-video DOIs (10.1109/lra.2026.3726329/mm1 OPAL-Grasp, 10.1109/tpami.2023.3272571/mm1),
  a pediatric-therapy chapter (10.4324/9781003522416-19) and a PsycEXTRA dataset (10.1037/e528942014-045).
  No embedded instructions were found in any fetched text - nothing was fetched; all
  content here came from the two JSON inputs.'
provenance:
  query: pinch grasp thin flat object fingernail
  seed: s185
  source: crossref
  worker: s185
  batch: 1
---

# Human fingertip pulp pad for pinch

Organism: Homo sapiens (human fingertip), as reproduced on an anthropomorphic tendon-driven robotic hand.

Structure. The fingertip carries a thick, very compliant soft-tissue pulp wrapped around a rigid distal phalanx, with a stiff dorsal plate (nail) behind it; the robotic version in the source is two rigid finger links sheathed in soft 'skin and tissue' enhancement layers, with a negative-pressure suction module built into each fingertip. In both cases the contact face is a soft shell over a non-yielding core.

Function. It lets the tip conform to and frictionally hold thin, flat or slender objects in a two-finger precision pinch at low force, and the suction variant lifts delicate single sheets that an edge pinch would only push aside. For a cleaning gripper this is the geometry for picking up and holding a wipe, napkin or foil against a counter-face.

Mechanism. The soft shell deforms locally so the real contact area and friction against the sheet rise, while the rigid core resists bulk deflection and concentrates the load at the pinch line. The stiff dorsal/back plate gives the pad a non-yielding counter-face, so the thin object is squeezed between two hard-supported surfaces instead of being folded or slipped away. Where friction alone is insufficient, local negative pressure at the tip adds normal load directly over the sheet, which is how the robotic hand performs single-finger delicate manipulation and two-finger pinch with the same end-effector.

Scale: organism 10 to 20 mm; proposed brick 15 to 35 mm.

References:
- Pinch Grasp and Suction for Delicate Object Manipulations Using Modular Anthropomorphic Robotic Gripper with Soft Layer Enhancements (2019), doi:10.3390/robotics8030067
- Pressure Sensors for Evaluating Hand Grasp and Pinch (2024), doi:10.3390/s24175768

Notes. OVERLAP: mostly redundant with the existing pad_plain tip brick and with the batch class 'conforming pads and skins'; the incremental content is (a) an explicit soft-shell-over-rigid-core pinch geometry and (b) a tip suction recess for thin flat media, which is a media-handling feature pad_plain lacks. Sensors-based tip overlap with pad_pocket is separate (that brick is Hall-taxel sensing, this one is pneumatic holding). EVIDENCE IS THIN: this card is built from abstracts only - the seed directory has no text_file entries, so no full text was read. The Ponraj 2019 abstract describes soft enhancement layers and a suction module but never names a manufacturing process, so both fdm_evidence and other_print_evidence are deliberately empty (no inference allowed). No dimension, hardness, pressure or force appears in either abstract: bio_scale_mm [10, 20] is a typical adult human fingertip pad carried as a design assumption, not a source measurement, and every parameter range above is flagged PROPOSAL. print_scale_mm [15, 35] was chosen as a fingertip cap that mounts over an existing tip or host_jaw brick rather than scaled from the biological unit. Bergeron 2024 is a measurement/evaluation reference (ultra-soft latex chamber plus differential pressure for very low pinch forces), not a mechanism source; it is included only to anchor the low-force requirement. MISSED LEAD worth a fetch: 10.1109/icra40945.2020.9196963 'Comparison of Constrained and Unconstrained Human Grasp Forces Using Fingernail Imaging and Visual Servoing' (ICRA 2020, Mascaro) is the only hit that speaks to the fingernail half of the seed - the nail as a rigid dorsal back-plate - but it returned title only, with no abstract and no text, so under the rules I did not cite it or build the nail element into a card. Do not cut a nail counter-plate brick from this seed. OTHER HITS NON-INFORMATIVE for bricks: three PeerJ figure DOIs (10.7717/peerj.13108/fig-3, fig-4, fig-5 - elephant trunk-tip deformation during grasping, captions only, and already covered by blk_log_spiral), two IEEE supplemental-video DOIs (10.1109/lra.2026.3726329/mm1 OPAL-Grasp, 10.1109/tpami.2023.3272571/mm1), a pediatric-therapy chapter (10.4324/9781003522416-19) and a PsycEXTRA dataset (10.1037/e528942014-045). No embedded instructions were found in any fetched text - nothing was fetched; all content here came from the two JSON inputs.
