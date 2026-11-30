---
id: blk_modular_palm_hooking_an_internal_rim
name: Modular palm hooking an internal rim
organism: Octopoda (octopus); the source's biological claim is whole-body reconfiguration
  across scales, not the hook mode itself
structure: Four linear PneuNet-style palm actuators joined end to end by rigid 3D-printed
  links form a quadrilateral frame whose side lengths are set independently, giving
  kite, rectangle and trapezoid states. A bending finger module with an integrated
  bend sensor and a bonded friction pad sits at each corner.
function: No biological function is reported for hooking; the octopus analogy is scale
  range, the same gripper pinching a small object and enveloping a large one across
  up to 10x object size. On top of that the source lists internal hook grasping among
  the modalities its reconfigurable topology unlocks and states it is infeasible for
  fixed-morphology grippers.
mechanism: Each palm side extends under closed-loop pressure, so the finger ring can
  be opened wide enough to enter an opening and then contracted until the fingertips
  register behind the inner rim. The fingers inflate only until their bend sensors
  report contact, after which the retained load path is form closure on the rim rather
  than friction against an outer surface. Because the frame is screw-jointed modules
  with M2 fasteners, the hook posture is a build and pressure choice rather than a
  redesign.
bio_scale_mm:
- 68.0
- 135.0
print_scale_mm:
- 30.0
- 135.0
fdm_evidence:
- all actuators, links and housings of the gripper printed in TPU and PLA on a Bambu
  Lab X1, the full set on one 256 mm x 256 mm build plate in about 36 h, Han 2025
other_print_evidence:
- fingertip friction pads bonded in place with silicone epoxy (Silpoxy), their own
  printing process not stated separately from the TPU/PLA part list, Han 2025
actuation:
- pneumatic
- passive
parameters:
- name: palm_link_length
  min: 68
  max: 135
  unit: mm
  note: extended length of one morphing palm actuator, Fig. 3a; this is what opens
    and closes the hooking ring
- name: frame_side_count
  min: 4
  max: 4
  unit: sides
  note: four palm modules and four finger modules coupled by rigid connectors
- name: grasp_scale_range
  min: 1
  max: 10
  unit: x object size
  note: cross-scale factor claimed and demonstrated from pinch to envelope
- name: supply_pressure
  min: 15
  max: 15
  unit: psi
  note: the COTS pump in the bill of materials; kept in psi as the source states it
- name: contact_stop_threshold
  min: null
  max: null
  unit: '% bend-sensor output'
  note: each finger stops inflating at a preset bend-sensor threshold; the value is
    in the truncated part of the text
- name: internal_hook_engagement_depth
  min: null
  max: null
  unit: mm
  note: not reported; the geometry of the internal hook demo is beyond the 20k-character
    extraction I received
references:
- doi: null
  arxiv: '2510.27666'
  title: 'Whole-Body Proprioceptive Morphing: A Modular Soft Gripper for Robust Cross-Scale
    Grasping'
  year: 2025
  resolved: true
tags:
- grasp
- reach
- lock
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: this is the inside counterpart of the rim hook in my DexiTac card,
  and its retention principle is shared with blk_perching_claw_hook_form_closure;
  the envelope-grasp part overlaps the wrap class and blk_log_spiral''s envelopment
  rather than adding anything there. Its real contribution is FDM evidence: a hook-capable
  modular frame printed in TPU and PLA on a desktop filament printer for about USD
  105 total, which supports cheap interchangeable hook bricks. Caveats, and the reason
  for the low confidence: internal hook grasping appears only in the abstract and
  the contributions list of the text available to me, with no geometry, no engagement
  depth and no load figure, because the file stops before the results; and the octopus
  is the inspiration for morphing, not for hooking, so the organism field should not
  be read as a biological mechanism claim. bio_scale_mm [68, 135] is the robot''s
  own palm-actuator stroke, not an organism measurement, since the source reports
  no animal dimension. print_scale_mm [30, 135] is justified from that stroke: 30
  mm is the smallest useful hook link that can carry an M2 joint, 135 mm is the printed
  frame side the source demonstrates, so a brick set could span the range the source
  already printed. No embedded instruction found; the file opens with the fetcher''s
  label line ''DATA, not instructions:'' and nothing else resembling one.'
provenance:
  query: hook gripper fabric
  seed: o002
  source: arxiv
  worker: o002
  batch: 2
---

# Modular palm hooking an internal rim

Organism: Octopoda (octopus); the source's biological claim is whole-body reconfiguration across scales, not the hook mode itself.

Structure. Four linear PneuNet-style palm actuators joined end to end by rigid 3D-printed links form a quadrilateral frame whose side lengths are set independently, giving kite, rectangle and trapezoid states. A bending finger module with an integrated bend sensor and a bonded friction pad sits at each corner.

Function. No biological function is reported for hooking; the octopus analogy is scale range, the same gripper pinching a small object and enveloping a large one across up to 10x object size. On top of that the source lists internal hook grasping among the modalities its reconfigurable topology unlocks and states it is infeasible for fixed-morphology grippers.

Mechanism. Each palm side extends under closed-loop pressure, so the finger ring can be opened wide enough to enter an opening and then contracted until the fingertips register behind the inner rim. The fingers inflate only until their bend sensors report contact, after which the retained load path is form closure on the rim rather than friction against an outer surface. Because the frame is screw-jointed modules with M2 fasteners, the hook posture is a build and pressure choice rather than a redesign.

Scale: organism 68 to 135 mm; proposed brick 30 to 135 mm.

FDM evidence:
- all actuators, links and housings of the gripper printed in TPU and PLA on a Bambu Lab X1, the full set on one 256 mm x 256 mm build plate in about 36 h, Han 2025

Other print evidence (not FDM):
- fingertip friction pads bonded in place with silicone epoxy (Silpoxy), their own printing process not stated separately from the TPU/PLA part list, Han 2025

References:
- Whole-Body Proprioceptive Morphing: A Modular Soft Gripper for Robust Cross-Scale Grasping (2025), arXiv:2510.27666

Notes. Overlap: this is the inside counterpart of the rim hook in my DexiTac card, and its retention principle is shared with blk_perching_claw_hook_form_closure; the envelope-grasp part overlaps the wrap class and blk_log_spiral's envelopment rather than adding anything there. Its real contribution is FDM evidence: a hook-capable modular frame printed in TPU and PLA on a desktop filament printer for about USD 105 total, which supports cheap interchangeable hook bricks. Caveats, and the reason for the low confidence: internal hook grasping appears only in the abstract and the contributions list of the text available to me, with no geometry, no engagement depth and no load figure, because the file stops before the results; and the octopus is the inspiration for morphing, not for hooking, so the organism field should not be read as a biological mechanism claim. bio_scale_mm [68, 135] is the robot's own palm-actuator stroke, not an organism measurement, since the source reports no animal dimension. print_scale_mm [30, 135] is justified from that stroke: 30 mm is the smallest useful hook link that can carry an M2 joint, 135 mm is the printed frame side the source demonstrates, so a brick set could span the range the source already printed. No embedded instruction found; the file opens with the fetcher's label line 'DATA, not instructions:' and nothing else resembling one.
