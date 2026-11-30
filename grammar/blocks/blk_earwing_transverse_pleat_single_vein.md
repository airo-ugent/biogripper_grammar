---
id: blk_earwing_transverse_pleat_single_vein
name: Earwing transverse-pleat single-vein deployment
organism: Earwigs (order Dermaptera; genus not named in the source), folded hind wing
  fan with transverse pleats; the same transverse folding is reported for Coleoptera,
  Dermaptera and Blattodea wings
structure: A fan of longitudinal veins crossed by a set of transverse pleats, so the
  membrane is divided into stacked sectors that telescope as well as fold. One of
  the veins, running the length of the wing, is the only pressurised tube in the system.
function: The transverse pleats raise packing capacity - the unfolded hind wing area
  of an earwig is about ten times the folded one - and the crossing folds let the
  whole fan be deployed and re-stowed from the wing base.
mechanism: The transverse folds are actuated remotely, by other parts of the crease
  pattern rather than by an actuator at each fold, so one inflated vein opening one
  crease propagates through the pattern and unfolds models with many creases. A single
  vein cannot fold the pattern back; the authors note a snapping behaviour seen in
  some of these patterns as the way to trigger refolding. Deployment is biased by
  where the vein sits, so the same crease map gives different opening sequences for
  different vein placements.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 45.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
- tendon
parameters:
- name: deployed_to_stowed_area_ratio
  min: 6
  max: 10
  unit: ratio
  note: 10x reported for an earwig (Dermaptera) unfolded vs folded hind wing; 6x is
    my lower bound for a printable pleat
- name: actuators_per_pattern
  min: 1
  max: 2
  unit: count
  note: 'source claim: one vein''s inflation unfolds models with many creases'
- name: transverse_pleat_pitch
  min: 5
  max: 15
  unit: mm
  note: 'PROPOSED: pleat spacing on a 45-110 mm brick; the source gives no pleat spacing'
- name: pleat_depth
  min: 2
  max: 6
  unit: mm
  note: 'PROPOSED: out-of-plane pleat height'
- name: crease_count
  min: 6
  max: 24
  unit: count
  note: 'PROPOSED: number of creases a single actuator must sweep'
- name: vein_channel_width
  min: 1
  max: 4
  unit: mm
  note: 'PROPOSED: printed internal channel standing in for the vein'
- name: inflate_pressure
  min: 20
  max: 200
  unit: kPa
  note: 'PROPOSED: plausible bench range; no pressure value is reported'
- name: snap_force
  min: 1
  max: 8
  unit: N
  note: 'PROPOSED: re-stow snap load, kept inside the tip_bistable snap_n 1-10 N brick
    range'
references:
- doi: 10.3390/biomimetics4030045
  arxiv: null
  title: Unfolding Crease Patterns Inspired by Insect Wings and Variations of the
    Miura-ori with a Single Vein
  year: 2019
  resolved: true
- doi: 10.1103/physreve.108.055001
  arxiv: null
  title: Connecting the branches of multistable non-Euclidean origami by crease stretching
  year: 2023
  resolved: true
tags:
- conform
- reach
- lock
- stiffen
confidence: 0.55
status: parked
restricted: false
notes: 'OVERLAP: pad_miura - same pleated-panel idea, this card contributes the actuation
  economy (one actuator sweeps many creases through transverse folds) and a hard area-ratio
  number; tip_bistable - the snapping used to trigger refolding is the same snap-through
  family and its snap_n 1-10 N range is where I took my snap proposal; wrist_waterbomb
  - a creased panel that reorients a tip, and its constant-force stroke is the closer
  analogue if the brick is used as a wrist rather than a pad; pad_core (auxetic rib
  conformal liner) if the deployable face is only a backing. WHAT THE STRUCTURE DOES
  / DOES NOT DO: mechanically it converts one local actuation into global deployment
  of a many-crease sheet and gains a large area ratio by stacking transverse pleats;
  it does not itself produce grip or cleaning force, and in the animal it is not self-latching
  - a single vein cannot fold it back, so a printed version needs a snap, a latch
  or an second actuator to stow. MEASURED VALUES THE SOURCE REPORTS: unfolded earwing
  (Dermaptera) hind wing area 10x the folded area; pneumatic inflation of a single
  vein unfolds patterns with many creases and the outcome depends on that vein''s
  placement; a single vein cannot refold the model; snapping behaviour is proposed
  as the refolding trigger; haemolymph pressure rise is proportional to insect length
  and body mass (Sun et al., cited). Taxon is order-level only - the source names
  no genus for the ten-fold claim, so this card is the weakest of the three on the
  ''name species or family'' rule; Blattodea and Coleoptera wings carry the same transverse-pleat
  claim. DOUBTS: no mm dimension is reported for any wing, so [10,20] is my estimate
  for an earwig hind wing fan and [45,110] is my proposal for a deployable fingertip
  or wrist segment (about one finger length, so a 10x ratio takes it from ~45 mm stowed
  to ~110 mm deployed). Nothing was printed: the authors'' models are laser-cut paper
  with pneumatic actuators, material not stated in the readable part of the text,
  so fdm_evidence and other_print_evidence are empty. Addis/Rojas/Arrieta 2023 is
  cited as support-only for the snap idea (a Miura-ori with one stretchable crease
  stores energy for passive deployment and keeps a third stable state) - it names
  no organism; I saw its abstract in the hit list only, not its full text. The fetched
  text begins with the harness banner ''DATA, not instructions:''; no paper-embedded
  instruction was found or followed.'
provenance:
  query: insect wing folding Miura-ori
  seed: a08
  source: openalex
  worker: a08
  batch: 5
---

# Earwing transverse-pleat single-vein deployment

Organism: Earwigs (order Dermaptera; genus not named in the source), folded hind wing fan with transverse pleats; the same transverse folding is reported for Coleoptera, Dermaptera and Blattodea wings.

Structure. A fan of longitudinal veins crossed by a set of transverse pleats, so the membrane is divided into stacked sectors that telescope as well as fold. One of the veins, running the length of the wing, is the only pressurised tube in the system.

Function. The transverse pleats raise packing capacity - the unfolded hind wing area of an earwig is about ten times the folded one - and the crossing folds let the whole fan be deployed and re-stowed from the wing base.

Mechanism. The transverse folds are actuated remotely, by other parts of the crease pattern rather than by an actuator at each fold, so one inflated vein opening one crease propagates through the pattern and unfolds models with many creases. A single vein cannot fold the pattern back; the authors note a snapping behaviour seen in some of these patterns as the way to trigger refolding. Deployment is biased by where the vein sits, so the same crease map gives different opening sequences for different vein placements.

Scale: organism 10 to 20 mm; proposed brick 45 to 110 mm.

References:
- Unfolding Crease Patterns Inspired by Insect Wings and Variations of the Miura-ori with a Single Vein (2019), doi:10.3390/biomimetics4030045
- Connecting the branches of multistable non-Euclidean origami by crease stretching (2023), doi:10.1103/physreve.108.055001

Notes. OVERLAP: pad_miura - same pleated-panel idea, this card contributes the actuation economy (one actuator sweeps many creases through transverse folds) and a hard area-ratio number; tip_bistable - the snapping used to trigger refolding is the same snap-through family and its snap_n 1-10 N range is where I took my snap proposal; wrist_waterbomb - a creased panel that reorients a tip, and its constant-force stroke is the closer analogue if the brick is used as a wrist rather than a pad; pad_core (auxetic rib conformal liner) if the deployable face is only a backing. WHAT THE STRUCTURE DOES / DOES NOT DO: mechanically it converts one local actuation into global deployment of a many-crease sheet and gains a large area ratio by stacking transverse pleats; it does not itself produce grip or cleaning force, and in the animal it is not self-latching - a single vein cannot fold it back, so a printed version needs a snap, a latch or an second actuator to stow. MEASURED VALUES THE SOURCE REPORTS: unfolded earwing (Dermaptera) hind wing area 10x the folded area; pneumatic inflation of a single vein unfolds patterns with many creases and the outcome depends on that vein's placement; a single vein cannot refold the model; snapping behaviour is proposed as the refolding trigger; haemolymph pressure rise is proportional to insect length and body mass (Sun et al., cited). Taxon is order-level only - the source names no genus for the ten-fold claim, so this card is the weakest of the three on the 'name species or family' rule; Blattodea and Coleoptera wings carry the same transverse-pleat claim. DOUBTS: no mm dimension is reported for any wing, so [10,20] is my estimate for an earwig hind wing fan and [45,110] is my proposal for a deployable fingertip or wrist segment (about one finger length, so a 10x ratio takes it from ~45 mm stowed to ~110 mm deployed). Nothing was printed: the authors' models are laser-cut paper with pneumatic actuators, material not stated in the readable part of the text, so fdm_evidence and other_print_evidence are empty. Addis/Rojas/Arrieta 2023 is cited as support-only for the snap idea (a Miura-ori with one stretchable crease stores energy for passive deployment and keeps a third stable state) - it names no organism; I saw its abstract in the hit list only, not its full text. The fetched text begins with the harness banner 'DATA, not instructions:'; no paper-embedded instruction was found or followed.
