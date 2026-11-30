---
id: blk_earthworm_peristaltic_anchoring_setae
name: Earthworm peristaltic anchoring setae
organism: Oligochaeta (earthworms, e.g. Lumbricus terrestris)
structure: Each abdominal segment bears a ring of short, stiff setae (chaetae) that
  the worm can erect outward against the burrow wall, set in a corrugated, axially
  compliant body-wall shell.
function: The erected setae bite into the burrow wall and stop the segment from sliding
  backwards while the body muscles contract, so axial force pulls the animal forward
  instead of losing it to slip; they also give the worm grip on the wall for feeding
  and anchoring.
mechanism: 'The outward-backward projection angle makes the interface friction strongly
  anisotropic: the array shears easily forward but each seta loads the wall in its
  stiff direction under backward load, acting as a small cantilever. Repeating these
  directional anchors along a bellows body turns each contraction-expansion stroke
  into a step of exactly one ridge pitch, so the gait self-quantises and self-localises.
  The work is done by designed stiffness anisotropy in compliant printed fins, not
  by adhesion or suction.'
bio_scale_mm:
- 4.0
- 10.0
print_scale_mm:
- 20.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Worm-like robot with FEA-designed bellows body segments and reconfigurable anisotropic
  fins, TPU (printing process not stated in the abstract), Luedtke 2025
actuation:
- passive
- tendon
parameters:
- name: bore_diameter
  min: 101.6
  max: 101.6
  unit: mm
  note: 'Luedtke 2025: prototype run inside a four-inch (approx. 101.6 mm) subsurface
    drainage pipe; also curved and vertical bores.'
- name: ridge_pitch_step
  min: null
  max: null
  unit: ridge pitches per cycle
  note: The robot travels an integral multiple of the ridge-to-ridge distance per
    actuation cycle; the abstract gives no pitch value.
- name: fin_projection_angle
  min: null
  max: null
  unit: deg
  note: Sets the easy/hard friction directions; not reported in the abstract — a template
    sweep is needed.
- name: fin_height
  min: 2
  max: 12
  unit: mm
  note: Proposed sweep; must exceed the surface asperity depth of the target wall
    to engage it. Not a source value.
- name: fins_per_ring
  min: 3
  max: 12
  unit: count
  note: Proposed sweep for one anchoring ring; source does not state its fin count.
- name: bellows_stroke
  min: null
  max: null
  unit: '% contraction'
  note: 'Luedtke 2025: the contraction/expansion stroke fixes how many ridge pitches
    are covered per cycle; no numeric value in the abstract.'
- name: segment_length
  min: 40
  max: 100
  unit: mm
  note: Proposed range; the tested robot works a four-inch bore, so printed ring lengths
    in this band match that scale.
references:
- doi: 10.1109/tmech.2025.3569475
  arxiv: null
  title: A 3D-Printed Worm-Like Robot for Corrugated Pipes Using Anisotropic Fins
  year: 2025
  resolved: true
tags:
- reach
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: same directional-friction principle as blk_snake_scale / `pad_scales`
  (snake ventral scales); what this card adds is a discrete cantilever-anchor version
  inside a ridged bore, an FEA-tuned stiffness-anisotropy design route, and a printed-elastomer
  evidence trail. Relevance to the task set is reaching and gripping inside corrugated,
  ridged and curved gaps (convex-pipe and gap cleaning), where the array also acts
  as a passive lock against pull-out. Caveats: the setal anatomy is my own general
  knowledge, no hit describes the worm; bio_scale_mm is an assumed single-segment
  anchor ring, not a source measurement. The abstract says ''3D-printed'' plus TPU
  but never names FDM or filament, so per the no-process-inference rule the build
  sits in other_print_evidence — TPU is normally a filament, so a curator with the
  full text may be able to move it to fdm_evidence. The abstract also does not say
  how the bellows were driven; the fins themselves act passively, so actuation lists
  passive/tendon only as a gripper-side proposal.'
provenance:
  query: 3D printed compliant mechanism TPU flexure fatigue
  seed: s197
  source: s2
  worker: s197
  batch: 1
---

# Earthworm peristaltic anchoring setae

Organism: Oligochaeta (earthworms, e.g. Lumbricus terrestris).

Structure. Each abdominal segment bears a ring of short, stiff setae (chaetae) that the worm can erect outward against the burrow wall, set in a corrugated, axially compliant body-wall shell.

Function. The erected setae bite into the burrow wall and stop the segment from sliding backwards while the body muscles contract, so axial force pulls the animal forward instead of losing it to slip; they also give the worm grip on the wall for feeding and anchoring.

Mechanism. The outward-backward projection angle makes the interface friction strongly anisotropic: the array shears easily forward but each seta loads the wall in its stiff direction under backward load, acting as a small cantilever. Repeating these directional anchors along a bellows body turns each contraction-expansion stroke into a step of exactly one ridge pitch, so the gait self-quantises and self-localises. The work is done by designed stiffness anisotropy in compliant printed fins, not by adhesion or suction.

Scale: organism 4 to 10 mm; proposed brick 20 to 100 mm.

Other print evidence (not FDM):
- Worm-like robot with FEA-designed bellows body segments and reconfigurable anisotropic fins, TPU (printing process not stated in the abstract), Luedtke 2025

References:
- A 3D-Printed Worm-Like Robot for Corrugated Pipes Using Anisotropic Fins (2025), doi:10.1109/tmech.2025.3569475

Notes. Overlap: same directional-friction principle as blk_snake_scale / `pad_scales` (snake ventral scales); what this card adds is a discrete cantilever-anchor version inside a ridged bore, an FEA-tuned stiffness-anisotropy design route, and a printed-elastomer evidence trail. Relevance to the task set is reaching and gripping inside corrugated, ridged and curved gaps (convex-pipe and gap cleaning), where the array also acts as a passive lock against pull-out. Caveats: the setal anatomy is my own general knowledge, no hit describes the worm; bio_scale_mm is an assumed single-segment anchor ring, not a source measurement. The abstract says '3D-printed' plus TPU but never names FDM or filament, so per the no-process-inference rule the build sits in other_print_evidence — TPU is normally a filament, so a curator with the full text may be able to move it to fdm_evidence. The abstract also does not say how the bellows were driven; the fins themselves act passively, so actuation lists passive/tendon only as a gripper-side proposal.
