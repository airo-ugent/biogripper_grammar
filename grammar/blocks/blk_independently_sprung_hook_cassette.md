---
id: blk_independently_sprung_hook_cassette
name: Independently sprung hook cassette
organism: Blattodea (cockroach) foot-hair field, the source's own model for microspine
  adhesion; built on a cockroach-inspired RHex hexapod
structure: A leg cassette of nine thin stacked blades that all pivot about one attachment
  point concentric with the driving servo horn, each blade carrying a single hook
  at its tip, with rigid outer plates and thin spacers that permit in-plane deflection
  of each blade but block out-of-plane bending. Only the hook-carrying toe is printed
  (PLA); the blade body is laser-cut high-impact acrylic joined to that toe with acrylic
  adhesive on a mechanically interlocking shape.
function: Lets the hexapod hang on vertical and overhanging rough surfaces by catching
  surface asperities with many small hooks that share the body load, without losing
  ground speed. For a gripper this is a hook pad in which each hook follows the local
  surface on its own spring instead of the whole set lifting together.
mechanism: Each tip hook can translate a few millimetres both parallel and perpendicular
  to the surface with almost no rotation of the hook, which keeps its angle of attack
  inside the narrow band where a hook actually catches. Load is shared because every
  blade is sprung individually, and stacking nine of them raises the leg spring constant
  to 4-5 kN/m against 0.9 kN/m for a comparably sized plain leg.
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 20.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Microspine toes printed in PLA in large batches, the print paused mid-build to lay
  the hook in place and then printed over it (T-RHex, Martone et al. 2019); the source
  says only '3D printed' and 'additive manufacturing', never FDM or filament, so it
  is recorded here rather than as FDM evidence
actuation:
- passive
- servo
parameters:
- name: blades stacked per carrier
  min: 3
  max: 9
  unit: count
  note: source builds nine stacked leg slices per leg
- name: blade thickness
  min: 1.5
  max: 3.0
  unit: mm
  note: 1.5 mm in the source, set by the requirement that the blade fully enclose
    its hook leaving only the tip exposed
- name: hook wire diameter
  min: 0.6
  max: 0.6
  unit: mm
  note: size 12 plain shank fish hook cut to length, about 0.6 mm thick; chosen for
    thickness, and the source found no discernible adhesion effect of hook size within
    the group tried
- name: carrier blade length D
  min: 100
  max: 100
  unit: mm
  note: Fig. 3 dimension on the built robot
- name: carrier blade width W
  min: 10
  max: 10
  unit: mm
  note: Fig. 3 dimension on the built robot
- name: stack spring constant
  min: 4
  max: 5
  unit: kN/m
  note: full leg of stacked flexures; 0.9 kN/m for a comparably sized leg without
    the spine stack
- name: independent tip deflection
  min: 1
  max: 3
  unit: mm
  note: source states 'on the order of millimetres' parallel and perpendicular to
    the surface with minimal hook rotation; no explicit figure given
- name: servo coupling
  min: null
  max: null
  unit: null
  note: 'direct drive: legs bolted straight to a continuous-rotation Dynamixel MX-64
    horn, with the shared blade pivot concentric with that horn'
references:
- doi: null
  arxiv: '1906.04811'
  title: Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines
  year: 2019
  resolved: true
tags:
- grasp
- capture
- lock
- adhere
confidence: 0.75
status: merged
restricted: false
notes: 'Overlaps pad_microspine (template, biology ''Hinged microspine array in soft
  pad'', sources blk_hinged_microspine_array_in_soft_pad and blk_squirrel_claw_asperity_hook_lock)
  and blk_hinged_microspine_carrier_array; what this card adds is printed evidence
  and numbers (1.5 mm blade, 0.6 mm hook gauge, 4-5 kN/m stack, nine per carrier,
  PLA toe printed over an inserted hook, bolt-to-horn direct drive). Also adjacent
  to blk_sliding_spine_carrier_on_printed_spring (compliant carrier for a spine) and
  to blk_four_phalanx_tendon_finger_with_spine_modules (microspine modules on a finger);
  merge candidate with the pad_microspine family rather than a new brick family. bio_scale_mm
  [1,5] is nominal, not reported: the source gives no cockroach measurement, only
  ''microscopic hairs'' that catch asperities and share load, and says microspines
  mimic that on a larger scale. print_scale_mm [20,100] is taken from the source''s
  own build (100 mm blade length, 10 mm width, nine 1.5 mm blades plus spacers gives
  a roughly 15 mm cassette); a fingertip brick keeps the 10-15 mm width and shortens
  the blade to 20-60 mm. Confidence is below the pure-geometry cards because the catching
  element in the source is a steel hook: an all-printed equivalent needs rigid PETG/PLA
  points at about 0.6 mm gauge, and a full-print TPU version would have to rely on
  a moulded-in or inserted point. The rigid laser-cut acrylic blade with the printed
  tip bonded on a mechanically interlocking shape is a useful separate joining detail,
  kept here rather than as its own card.'
provenance:
  query: microspine fabric
  seed: o001
  source: arxiv
  worker: o001
  batch: 2
---

# Independently sprung hook cassette

Organism: Blattodea (cockroach) foot-hair field, the source's own model for microspine adhesion; built on a cockroach-inspired RHex hexapod.

Structure. A leg cassette of nine thin stacked blades that all pivot about one attachment point concentric with the driving servo horn, each blade carrying a single hook at its tip, with rigid outer plates and thin spacers that permit in-plane deflection of each blade but block out-of-plane bending. Only the hook-carrying toe is printed (PLA); the blade body is laser-cut high-impact acrylic joined to that toe with acrylic adhesive on a mechanically interlocking shape.

Function. Lets the hexapod hang on vertical and overhanging rough surfaces by catching surface asperities with many small hooks that share the body load, without losing ground speed. For a gripper this is a hook pad in which each hook follows the local surface on its own spring instead of the whole set lifting together.

Mechanism. Each tip hook can translate a few millimetres both parallel and perpendicular to the surface with almost no rotation of the hook, which keeps its angle of attack inside the narrow band where a hook actually catches. Load is shared because every blade is sprung individually, and stacking nine of them raises the leg spring constant to 4-5 kN/m against 0.9 kN/m for a comparably sized plain leg.

Scale: organism 1 to 5 mm; proposed brick 20 to 100 mm.

Other print evidence (not FDM):
- Microspine toes printed in PLA in large batches, the print paused mid-build to lay the hook in place and then printed over it (T-RHex, Martone et al. 2019); the source says only '3D printed' and 'additive manufacturing', never FDM or filament, so it is recorded here rather than as FDM evidence

References:
- Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines (2019), arXiv:1906.04811

Notes. Overlaps pad_microspine (template, biology 'Hinged microspine array in soft pad', sources blk_hinged_microspine_array_in_soft_pad and blk_squirrel_claw_asperity_hook_lock) and blk_hinged_microspine_carrier_array; what this card adds is printed evidence and numbers (1.5 mm blade, 0.6 mm hook gauge, 4-5 kN/m stack, nine per carrier, PLA toe printed over an inserted hook, bolt-to-horn direct drive). Also adjacent to blk_sliding_spine_carrier_on_printed_spring (compliant carrier for a spine) and to blk_four_phalanx_tendon_finger_with_spine_modules (microspine modules on a finger); merge candidate with the pad_microspine family rather than a new brick family. bio_scale_mm [1,5] is nominal, not reported: the source gives no cockroach measurement, only 'microscopic hairs' that catch asperities and share load, and says microspines mimic that on a larger scale. print_scale_mm [20,100] is taken from the source's own build (100 mm blade length, 10 mm width, nine 1.5 mm blades plus spacers gives a roughly 15 mm cassette); a fingertip brick keeps the 10-15 mm width and shortens the blade to 20-60 mm. Confidence is below the pure-geometry cards because the catching element in the source is a steel hook: an all-printed equivalent needs rigid PETG/PLA points at about 0.6 mm gauge, and a full-print TPU version would have to rely on a moulded-in or inserted point. The rigid laser-cut acrylic blade with the printed tip bonded on a mechanically interlocking shape is a useful separate joining detail, kept here rather than as its own card.
