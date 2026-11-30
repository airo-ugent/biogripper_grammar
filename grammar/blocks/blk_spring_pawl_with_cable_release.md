---
id: blk_spring_pawl_with_cable_release
name: Spring pawl with cable release
organism: 'None in source: engineered pawl release; its biological counterpart is
  the bird flexor-tendon lock let go by an antagonist muscle'
structure: A spring-loaded pawl at every locked joint of a finger, tied together by
  one flexible 12-strand cable running along the finger and wound up by a small servo;
  two such servos clear the pawls of a whole 3-finger, 4-joint gripper. The pawls
  ride in printed ratchet carriers mounted on both sides of each joint axis.
function: 'It turns a permanently locked finger into a reusable one: one straight
  pull lifts every pawl on a finger out of its ratchet at once, so the joints can
  be driven back to open without a motor per joint. Letting go re-arms the lock for
  the next grasp.'
mechanism: The spring defines the default state, pawl in contact with the teeth, so
  the held grip survives loss of power; the cable works against that spring, rotating
  each pawl off the flat tooth flank. Because all pawls share one line, release is
  simultaneous and graded, so the joints unwind gradually rather than snapping open,
  and the cable only ever sees tensile load along a path that must bend with the joints
  without rupturing.
bio_scale_mm:
- 23.0
- 92.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- printed ratchet and pawl bodies that the released pawls pivot against, material
  and process unstated (called only additive manufacturing), Chen/Xiong et al. 2026
  (arXiv:2607.14730)
actuation:
- tendon
- servo
- passive
parameters:
- name: pawls released per cable
  min: 3
  max: 4
  unit: count
  note: 'source: 3 dual-ratchet locks spread over 4 joints per finger, all cleared
    by one line'
- name: release servos per gripper
  min: 2
  max: 3
  unit: count
  note: source used 2 servos to disengage the ratchets of a 3-finger gripper; one
    per finger is the clean scaling
- name: release cable construction
  min: 12
  max: 12
  unit: strands
  note: commercial 12-strand cable chosen for flexibility plus tensile toughness under
    repeated loading
- name: pawl spring preload
  min: null
  max: null
  unit: N
  note: not reported; sets cable pull force and how far the pawl lifts when tension
    drops
- name: pawl lift stroke
  min: 1
  max: 3
  unit: mm
  note: proposed from tooth depth at 24 teeth on an 18-24 mm wheel; must clear the
    flank fully or the lock drags
- name: printed cable eyelet width
  min: 3
  max: 6
  unit: mm
  note: proposed; printed anchor or set-screw clamp for a 1.5 mm class strand line,
    sized to stack wall perimeters
- name: release travel per finger
  min: 5
  max: 20
  unit: mm
  note: proposed cable displacement to lift a whole finger's pawls at once
- name: pawl carrier envelope
  min: 23
  max: 25
  unit: mm
  note: source joint module 23 mm long x 25 mm wide x 23 mm high, which bounds the
    spring and the cable routing
references:
- doi: null
  arxiv: '2607.14730'
  title: Hybrid Rigid-Soft Robotic Gripper with Shape Adaptation, Uniform Force Distribution,
    and Self-Locking Capabilities
  year: 2026
  resolved: true
tags:
- lock
- grasp
confidence: 0.78
status: verified
restricted: false
notes: 'This is the release half of the lock in the companion card and is split out
  because the brief lists route, spool and return_strip as registry gaps with no source
  card; a spring-default, one-pull tendon clutch with a published cable count and
  servo allocation is the first evidence I saw for them. The curator may merge both
  cards into one brick under criterion 5 rather than promote two. Overlaps ratchet
  (blk_bird_tendon_lock) again only as a variant: the bird lock stores tendon tension
  in the flexor sheath, whereas here the spring holds the lock and the tendon only
  lets go, which is the direction a printed brick should copy because it is power-off
  safe. organism and bio_scale_mm are placeholders: no biology in the source; bio_scale_mm
  spans one joint module at 23 mm to the full 4-joint finger that the single cable
  traverses, about 92 mm, and print_scale_mm proposes a 20-80 mm finger-side release
  strip, keeping the pawl carrier at brick scale and the cable run at finger scale.
  fdm_evidence empty per the rules: the paper names additive manufacturing without
  a process or filament, and the 12-strand cable and the springs are commercial. Print
  risk: the pawl pivot is the fatigue site, a printed hook loop taking repeated cable
  tension will fret, and a printed-in TPU pawl will round over its own tooth flank,
  so the pawl wants PETG or PLA with either a commercial torsion spring or a printed
  flexure hinge of adequate thickness. No instructions found embedded in the fetched
  text beyond the harness''s own DATA-not-instructions banner line.'
provenance:
  query: self-locking gripper
  seed: s020
  source: arxiv
  worker: s020
  batch: 1
---

# Spring pawl with cable release

Organism: None in source: engineered pawl release; its biological counterpart is the bird flexor-tendon lock let go by an antagonist muscle.

Structure. A spring-loaded pawl at every locked joint of a finger, tied together by one flexible 12-strand cable running along the finger and wound up by a small servo; two such servos clear the pawls of a whole 3-finger, 4-joint gripper. The pawls ride in printed ratchet carriers mounted on both sides of each joint axis.

Function. It turns a permanently locked finger into a reusable one: one straight pull lifts every pawl on a finger out of its ratchet at once, so the joints can be driven back to open without a motor per joint. Letting go re-arms the lock for the next grasp.

Mechanism. The spring defines the default state, pawl in contact with the teeth, so the held grip survives loss of power; the cable works against that spring, rotating each pawl off the flat tooth flank. Because all pawls share one line, release is simultaneous and graded, so the joints unwind gradually rather than snapping open, and the cable only ever sees tensile load along a path that must bend with the joints without rupturing.

Scale: organism 23 to 92 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- printed ratchet and pawl bodies that the released pawls pivot against, material and process unstated (called only additive manufacturing), Chen/Xiong et al. 2026 (arXiv:2607.14730)

References:
- Hybrid Rigid-Soft Robotic Gripper with Shape Adaptation, Uniform Force Distribution, and Self-Locking Capabilities (2026), arXiv:2607.14730

Notes. This is the release half of the lock in the companion card and is split out because the brief lists route, spool and return_strip as registry gaps with no source card; a spring-default, one-pull tendon clutch with a published cable count and servo allocation is the first evidence I saw for them. The curator may merge both cards into one brick under criterion 5 rather than promote two. Overlaps ratchet (blk_bird_tendon_lock) again only as a variant: the bird lock stores tendon tension in the flexor sheath, whereas here the spring holds the lock and the tendon only lets go, which is the direction a printed brick should copy because it is power-off safe. organism and bio_scale_mm are placeholders: no biology in the source; bio_scale_mm spans one joint module at 23 mm to the full 4-joint finger that the single cable traverses, about 92 mm, and print_scale_mm proposes a 20-80 mm finger-side release strip, keeping the pawl carrier at brick scale and the cable run at finger scale. fdm_evidence empty per the rules: the paper names additive manufacturing without a process or filament, and the 12-strand cable and the springs are commercial. Print risk: the pawl pivot is the fatigue site, a printed hook loop taking repeated cable tension will fret, and a printed-in TPU pawl will round over its own tooth flank, so the pawl wants PETG or PLA with either a commercial torsion spring or a printed flexure hinge of adequate thickness. No instructions found embedded in the fetched text beyond the harness's own DATA-not-instructions banner line.
