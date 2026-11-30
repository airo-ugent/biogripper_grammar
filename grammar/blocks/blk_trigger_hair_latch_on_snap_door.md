---
id: blk_trigger_hair_latch_on_snap_door
name: Trigger-hair latch on snap door
organism: Utricularia (bladderwort), four trigger hairs on the outer trapdoor surface;
  sessile glands and kriss-trichomes in terrestrial species
structure: A small set of long, thin-walled sensory hairs rooted on the convex door
  plate near its free edge, bent by anything that contacts them. Related structures
  (sessile glands, branched kriss-trichomes) replace the classic hairs in non-aquatic
  traps.
function: Turns a light touch by swimming prey into the release of an armed snap valve,
  so the plant does not spend its vacuum unless something is there; the hairs also
  fold flat in the incoming jet and survive repeated loading.
mechanism: Deflection of a hair acts on the door-edge region and breaks the latched
  buckled state, letting the plate invert. The hairs can bend far without fracturing,
  which the U. australis study reads as a fuse against overload, and they stream flat
  with the flow during suction.
bio_scale_mm:
- 0.3
- 1.3
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- vacuum
- other
parameters:
- name: trigger_hair_count
  min: 4
  max: 4
  unit: count
  note: 'Vincent 2011: triggered by a slight touch on one of its four trigger hairs'
- name: door_to_threshold_set_angle
  min: 19
  max: 92
  unit: deg
  note: Westermeier 2017 Table 1; hairs replaced by sessile glands at the acute-angle
    UUTT postures
- name: touch_to_inversion_time
  min: 4
  max: 46
  unit: ms
  note: duration of the initial trapdoor movement after triggering (Table 2)
- name: hair_flap_direction
  min: null
  max: null
  unit: mode up/down
  note: upwards onto the outer door surface in UVTT1 (U. gibba), downwards and already
    streamlined in UVTT2 and UPTT
- name: hair_bending_strain
  min: null
  max: null
  unit: not quantified
  note: 'only qualitative: strong bending deformation read as a safety feature against
    fracture (Poppinga 2017)'
- name: printed_hair_diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: my proposal at brick scale, one nozzle-width TPU strand; not a source value
- name: printed_hair_length
  min: 5
  max: 15
  unit: mm
  note: my proposal so a probing object reaches a hair before the pad face touches;
    not a source value
references:
- doi: 10.1371/journal.pone.0020205
  arxiv: null
  title: 'Spontaneous Firings of Carnivorous Aquatic Utricularia Traps: Temporal Patterns
    and Mechanical Oscillations'
  year: 2011
  resolved: true
- doi: 10.1038/s41598-017-12324-4
  arxiv: null
  title: Trap diversity and character evolution in carnivorous bladderworts (Utricularia,
    Lentibulariaceae)
  year: 2017
  resolved: true
- doi: 10.1038/s41598-017-01954-3
  arxiv: null
  title: Biomechanical analysis of prey capture in the carnivorous Southern bladderwort
    (Utricularia australis)
  year: 2017
  resolved: true
tags:
- capture
- grasp
- reach
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'A contact-triggered release: a bristle pick trips a pre-loaded snap door,
  so the fingertip holds energy until something touches it - usable as a tactile eject
  or a touch-opened intake valve. Lowest confidence in the set: no source reports
  hair length, stiffness, or the force needed to fire a door, so a printed version
  cannot be sized from this literature, and the causal path from hair deflection to
  inversion is hypothesis-level in the sources (cellular constrictions are described
  as hypothesised to facilitate inversion). Overlap: pad_bristle (bristles) - these
  hairs are sensors and latch picks, not contact elements, so the card extends that
  brick rather than restating it; pad_microspine (hinged spines) for the root-hinged
  flexible strand geometry.'
provenance:
  query: Utricularia suction trap door mechanics
  seed: rb018a
  source: openalex
  worker: rb018a
  batch: 4
---

# Trigger-hair latch on snap door

Organism: Utricularia (bladderwort), four trigger hairs on the outer trapdoor surface; sessile glands and kriss-trichomes in terrestrial species.

Structure. A small set of long, thin-walled sensory hairs rooted on the convex door plate near its free edge, bent by anything that contacts them. Related structures (sessile glands, branched kriss-trichomes) replace the classic hairs in non-aquatic traps.

Function. Turns a light touch by swimming prey into the release of an armed snap valve, so the plant does not spend its vacuum unless something is there; the hairs also fold flat in the incoming jet and survive repeated loading.

Mechanism. Deflection of a hair acts on the door-edge region and breaks the latched buckled state, letting the plate invert. The hairs can bend far without fracturing, which the U. australis study reads as a fuse against overload, and they stream flat with the flow during suction.

Scale: organism 0.3 to 1.3 mm; proposed brick 15 to 35 mm.

References:
- Spontaneous Firings of Carnivorous Aquatic Utricularia Traps: Temporal Patterns and Mechanical Oscillations (2011), doi:10.1371/journal.pone.0020205
- Trap diversity and character evolution in carnivorous bladderworts (Utricularia, Lentibulariaceae) (2017), doi:10.1038/s41598-017-12324-4
- Biomechanical analysis of prey capture in the carnivorous Southern bladderwort (Utricularia australis) (2017), doi:10.1038/s41598-017-01954-3

Notes. A contact-triggered release: a bristle pick trips a pre-loaded snap door, so the fingertip holds energy until something touches it - usable as a tactile eject or a touch-opened intake valve. Lowest confidence in the set: no source reports hair length, stiffness, or the force needed to fire a door, so a printed version cannot be sized from this literature, and the causal path from hair deflection to inversion is hypothesis-level in the sources (cellular constrictions are described as hypothesised to facilitate inversion). Overlap: pad_bristle (bristles) - these hairs are sensors and latch picks, not contact elements, so the card extends that brick rather than restating it; pad_microspine (hinged spines) for the root-hinged flexible strand geometry.
