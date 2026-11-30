---
id: blk_chela_and_pereiopod_enveloping_cup
name: Chela and pereiopod enveloping cup
organism: Necora puber (velvet swimming crab) capturing juvenile Carcinus maenas
structure: 'Small active prey are not pinched but enclosed: the chelae reach over
  while the walking legs are drawn in around the item to close a temporary basket,
  and the mouthparts take over at the far end. The chelae also sweep the substrate
  to recover dropped fragments and pass them back to the mouth.'
function: It captures a soft, deformable, moving item too large and too slippery to
  pinch and too soft to crush, holds it against the body while pieces are torn off,
  and gathers scattered pieces back into the grip.
mechanism: Immobilisation comes from form closure over a large area rather than friction
  at two points, so pressure per unit area stays low and the item is neither damaged
  nor squeezed out. Escape happens specifically through the gaps between the enclosing
  legs, and holding capacity saturates fast - the observer never saw more than two
  items held at once, one of them frequently dropped during manipulation. Small items
  were also hardest to pick up at all, which the papers attribute to limited chelal
  dexterity rather than to force.
bio_scale_mm:
- 28.0
- 86.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- host_jaw
- passive
- servo
parameters:
- name: cup diameter
  min: 45
  max: 90
  unit: mm
  note: proposed, sized on a bunched cloth bundle
- name: enclosing element count
  min: 4
  max: 6
  unit: count
  note: proposed compliant lamellae or mini-fingers around the main pad
- name: lamella thickness
  min: 2
  max: 5
  unit: mm
  note: proposed TPU
- name: fringe element length
  min: 6
  max: 15
  unit: mm
  note: proposed; the compliant seal between elements
- name: maximum inter-element gap
  min: 0
  max: 5
  unit: mm
  note: must be below the thinnest media the gripper holds, from the prey-escape-between-legs
    observation
- name: wall radius of curvature
  min: 25
  max: 50
  unit: mm
  note: proposed
- name: items held at once
  min: 1
  max: 2
  unit: count
  note: observed capacity ceiling for this crab
- name: carapace width, source scale
  min: 28
  max: 86
  unit: mm
  note: reported predator sizes in the 1985 and 1986 studies
references:
- doi: 10.3354/meps025063
  arxiv: null
  title: Handling methods used by the velvet swimming crab Liocarcinus puber when
    feeding on molluscs and shore crabs
  year: 1985
  resolved: true
- doi: 10.3354/meps029045
  arxiv: null
  title: 'Size selection by the crab Liocarcinus puber feeding on mussels Mytilus
    edulis and on shore crabs Carcinus maenas: the importance of mechanical factors'
  year: 1986
  resolved: true
tags:
- grasp
- wrap
- capture
- conform
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Proposed brick: a cup-shaped tip of four to six compliant printed lamellae
  with a bristled fringe, closing over a bunched cloth or sponge so the media is held
  by envelope rather than by a point pinch, with the same fringe sweeping a loose
  cloth toward the cup. Overlap: blk_v_cleft_circumvertical_grasp_wrap, blk_gecko_skin_friction_lining_for_enveloping_grasp,
  blk_elephant_trunk_active_envelope_stiffness, blk_drawstring_cinch_envelope_pocket,
  blk_whole_surface_coated_soft_rake_teeth, and pad_bristle for the fringe; the new
  content for the library is the escape-and-capacity observation, which is a gap-sealing
  requirement rather than a friction requirement. No printed version, lowest confidence
  of the set because the mechanism lives in the coordination of several appendages
  that a single printed brick reproduces only partly. The small-item dexterity floor
  is kept here and on the first card rather than made its own card, since blk_beak_gape_gauge_for_media_sizing
  already carries the sizing-rule idea.'
provenance:
  query: crab claw grasping soft prey
  seed: m016
  source: openalex
  worker: m016
  batch: 3
---

# Chela and pereiopod enveloping cup

Organism: Necora puber (velvet swimming crab) capturing juvenile Carcinus maenas.

Structure. Small active prey are not pinched but enclosed: the chelae reach over while the walking legs are drawn in around the item to close a temporary basket, and the mouthparts take over at the far end. The chelae also sweep the substrate to recover dropped fragments and pass them back to the mouth.

Function. It captures a soft, deformable, moving item too large and too slippery to pinch and too soft to crush, holds it against the body while pieces are torn off, and gathers scattered pieces back into the grip.

Mechanism. Immobilisation comes from form closure over a large area rather than friction at two points, so pressure per unit area stays low and the item is neither damaged nor squeezed out. Escape happens specifically through the gaps between the enclosing legs, and holding capacity saturates fast - the observer never saw more than two items held at once, one of them frequently dropped during manipulation. Small items were also hardest to pick up at all, which the papers attribute to limited chelal dexterity rather than to force.

Scale: organism 28 to 86 mm; proposed brick 45 to 90 mm.

References:
- Handling methods used by the velvet swimming crab Liocarcinus puber when feeding on molluscs and shore crabs (1985), doi:10.3354/meps025063
- Size selection by the crab Liocarcinus puber feeding on mussels Mytilus edulis and on shore crabs Carcinus maenas: the importance of mechanical factors (1986), doi:10.3354/meps029045

Notes. Proposed brick: a cup-shaped tip of four to six compliant printed lamellae with a bristled fringe, closing over a bunched cloth or sponge so the media is held by envelope rather than by a point pinch, with the same fringe sweeping a loose cloth toward the cup. Overlap: blk_v_cleft_circumvertical_grasp_wrap, blk_gecko_skin_friction_lining_for_enveloping_grasp, blk_elephant_trunk_active_envelope_stiffness, blk_drawstring_cinch_envelope_pocket, blk_whole_surface_coated_soft_rake_teeth, and pad_bristle for the fringe; the new content for the library is the escape-and-capacity observation, which is a gap-sealing requirement rather than a friction requirement. No printed version, lowest confidence of the set because the mechanism lives in the coordination of several appendages that a single printed brick reproduces only partly. The small-item dexterity floor is kept here and on the first card rather than made its own card, since blk_beak_gape_gauge_for_media_sizing already carries the sizing-rule idea.
