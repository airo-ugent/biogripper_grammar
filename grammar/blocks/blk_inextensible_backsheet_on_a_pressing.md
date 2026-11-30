---
id: blk_inextensible_backsheet_on_a_pressing
name: Inextensible backsheet on a pressing finger
organism: Homo sapiens (human middle finger; the source sizes its finger to it explicitly)
structure: Four stiff-ish phalange segments alternate with three bending joints; each
  joint carries its own air chambers on the palm side and shares one flat low-stretch
  constraint layer on the back side. The constraint layer is silicone loaded with
  PTFE powder, and the whole finger is 10.5 mm in section with segment lengths from
  10 mm to 34 mm.
function: The backsheet stops the dorsal side from stretching, so inflation becomes
  bending instead of bulking, and it raises both finger stiffness and what the fingertip
  can push with. In wiping terms it is a soft face that holds a cloth into a curved
  or concave surface at a set pressure without the finger ballooming away from the
  load.
mechanism: Bonding an inextensible sheet to an inflatable elastomer shell fixes the
  dorsal arc length, so internal pressure can only be spent shortening the palm side
  - a hinge with a built-in strain limit. Because the sheet is much stiffer than the
  shell, the finger also resists being driven backwards when cloth drag loads the
  tip, which is the failure mode of an unconstrained soft finger during a wipe stroke.
  Three independently pressurised joints let the distal joints set a curvature that
  follows a concave surface while the proximal joint carries the normal load; reported
  maximum fingertip force 2.21 N with a 53 g finger, and a four-fold grasping-force
  gain over a single-chamber finger.
bio_scale_mm:
- 100.0
- 140.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence:
- PLA moulds for the strain layer (split into two halves for demoulding) and for the
  constraint layer, plus PLA gripper base, fixture, connector and moving parts, printed
  on a MakerBot printer at 0.1 mm precision, Zhu 2025
other_print_evidence:
- Dragon Skin 20 silicone strain layer and PDMS/PTFE composite constraint layer cast
  in the printed PLA moulds and bonded with silicone, Zhu 2025
actuation:
- pneumatic
- passive
parameters:
- name: finger section diameter
  min: 10.5
  max: 10.5
  unit: mm
  note: reported, Zhu 2025
- name: chamber wall thickness
  min: 2
  max: 2
  unit: mm
  note: reported as chamber thickness r, Zhu 2025
- name: chamber height
  min: 3.5
  max: 3.5
  unit: mm
  note: reported, Zhu 2025
- name: constraint (limiting) layer thickness
  min: 1
  max: 3
  unit: mm
  note: reported as t = 2 mm; 1-3 mm proposed as the printable span for a printed
    PETG backsheet or filled TPU layer
- name: phalanx segment length
  min: 10
  max: 34
  unit: mm
  note: reported segment lengths l1-l7, Zhu 2025
- name: joint bending-segment length
  min: 26
  max: 34
  unit: mm
  note: MCP 26 mm, PIP 34 mm, DIP 26 mm, Zhu 2025
- name: backsheet filler loading
  min: 0.75
  max: 0.75
  unit: mass parts PTFE per 5 parts PDMS base
  note: reported composite ratio 5:1:0.75 base:curing agent:PTFE; a printed equivalent
    is a rigid backsheet or a low-infill stiff layer
- name: fingertip normal force
  min: 2.21
  max: 2.21
  unit: N
  note: reported maximum, Zhu 2025; useful as the target press load for a cloth-holding
    pad
references:
- doi: 10.3390/s25082363
  arxiv: null
  title: 'Three-Chamber Actuated Humanoid Joint-Inspired Soft Gripper: Design, Modeling,
    and Experimental Validation'
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- wipe
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: ''Printed backplate under soft fingertip pad'', ''TPU load-spreading
  pad over force cells'', ''Triangulated torsion-resistant strain-limiting skeleton'',
  ''Twist-to-wrap inextensible fabric sleeve'' and pad_plain''s ''tpu_fingertip_cap_over_rigid_link''
  all carry the soft-face-plus-stiff-back idea; this card adds measured values for
  the strain-limiting layer (2 mm thick, PTFE-loaded 0.75/5 by mass, bonded, not merely
  adjacent) and one of the few FDM statements in this seed (PLA moulds and PLA structure
  parts on a MakerBot). The bio scale is the source''s own human-middle-finger-sized
  finger (segments sum to 136 mm); a bare adult middle finger is nearer 90 mm, which
  the source does not state. Risk for a print: an all-printed TPU bladder with a printed
  backsheet must hold pressure at 2 mm walls, which is the main reason confidence
  is 0.6 and not higher; the alternative is printing only the backsheet and using
  a commercial silicone skin.'
provenance:
  query: gripper design textile single layer pinch
  seed: m007
  source: s2
  worker: m007
  batch: 3
---

# Inextensible backsheet on a pressing finger

Organism: Homo sapiens (human middle finger; the source sizes its finger to it explicitly).

Structure. Four stiff-ish phalange segments alternate with three bending joints; each joint carries its own air chambers on the palm side and shares one flat low-stretch constraint layer on the back side. The constraint layer is silicone loaded with PTFE powder, and the whole finger is 10.5 mm in section with segment lengths from 10 mm to 34 mm.

Function. The backsheet stops the dorsal side from stretching, so inflation becomes bending instead of bulking, and it raises both finger stiffness and what the fingertip can push with. In wiping terms it is a soft face that holds a cloth into a curved or concave surface at a set pressure without the finger ballooming away from the load.

Mechanism. Bonding an inextensible sheet to an inflatable elastomer shell fixes the dorsal arc length, so internal pressure can only be spent shortening the palm side - a hinge with a built-in strain limit. Because the sheet is much stiffer than the shell, the finger also resists being driven backwards when cloth drag loads the tip, which is the failure mode of an unconstrained soft finger during a wipe stroke. Three independently pressurised joints let the distal joints set a curvature that follows a concave surface while the proximal joint carries the normal load; reported maximum fingertip force 2.21 N with a 53 g finger, and a four-fold grasping-force gain over a single-chamber finger.

Scale: organism 100 to 140 mm; proposed brick 60 to 140 mm.

FDM evidence:
- PLA moulds for the strain layer (split into two halves for demoulding) and for the constraint layer, plus PLA gripper base, fixture, connector and moving parts, printed on a MakerBot printer at 0.1 mm precision, Zhu 2025

Other print evidence (not FDM):
- Dragon Skin 20 silicone strain layer and PDMS/PTFE composite constraint layer cast in the printed PLA moulds and bonded with silicone, Zhu 2025

References:
- Three-Chamber Actuated Humanoid Joint-Inspired Soft Gripper: Design, Modeling, and Experimental Validation (2025), doi:10.3390/s25082363

Notes. Overlap: 'Printed backplate under soft fingertip pad', 'TPU load-spreading pad over force cells', 'Triangulated torsion-resistant strain-limiting skeleton', 'Twist-to-wrap inextensible fabric sleeve' and pad_plain's 'tpu_fingertip_cap_over_rigid_link' all carry the soft-face-plus-stiff-back idea; this card adds measured values for the strain-limiting layer (2 mm thick, PTFE-loaded 0.75/5 by mass, bonded, not merely adjacent) and one of the few FDM statements in this seed (PLA moulds and PLA structure parts on a MakerBot). The bio scale is the source's own human-middle-finger-sized finger (segments sum to 136 mm); a bare adult middle finger is nearer 90 mm, which the source does not state. Risk for a print: an all-printed TPU bladder with a printed backsheet must hold pressure at 2 mm walls, which is the main reason confidence is 0.6 and not higher; the alternative is printing only the backsheet and using a commercial silicone skin.
