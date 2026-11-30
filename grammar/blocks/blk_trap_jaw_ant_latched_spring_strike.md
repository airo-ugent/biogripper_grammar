---
id: blk_trap_jaw_ant_latched_spring_strike
name: Trap-jaw ant latched spring strike
organism: Odontomachus spp. (trap-jaw ant)
structure: 'Jaws driven by head muscles that work in two modes: direct slow movement,
  or elastic energy pre-stored in the head with the jaws held cocked by a catch. The
  catch is a geometric stop rather than a muscle, and a light trigger lets it go.'
function: Gives a closing strike far more powerful than the animal's own muscle output,
  used for prey capture and for kicking itself off the substrate. The same catch holds
  a loaded state with no continuing muscle work.
mechanism: 'A latch holds a loaded elastic element so the muscle can strain it slowly,
  then release dumps the stored energy in one step, which is latch-mediated spring
  actuation. Pinto''s implementation keeps two properties worth putting in a brick:
  the release event depends only on the angle of the driving links, so timing needs
  no sensing, and the physical latch decouples release from spring stiffness, so a
  stiff high-force elastic element can serve fine control as well as a snap. Retraining
  the mechanism past a set retraction angle resets the catch by itself.'
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence:
- Whole latched 5-bar leg and arm structure of the Pinto jumper-percher, PLA and PETG,
  Xu 2024 (arXiv 2409.09203, Table I lists structure as 3D printed PLA, PETG)
other_print_evidence: []
actuation:
- passive
- tendon
- servo
- host_jaw
parameters:
- name: elastic strip length
  min: 85
  max: 85
  unit: mm
  note: Pinto's side and centre springs; pultruded carbon fibre in the source, printed
    as a PETG or TPU leaf spring in a brick
- name: elastic strip thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: same element; a printed version will want 1.0-1.6 mm wall in PETG
- name: elastic strip width
  min: 3
  max: 5
  unit: mm
  note: 3 mm side strips, 5 mm centre strips
- name: driving stroke
  min: 20
  max: 118
  unit: mm
  note: 118 mm is Pinto's reported leg stroke; lower bound is a finger-scale latch
    travel
- name: twisted-string diameter
  min: 1.1
  max: 1.1
  unit: mm
  note: the low-power preloader that cocks the latch; sets winding turns
- name: latch trigger angle
  min: null
  max: null
  unit: deg
  note: source states release depends solely on link angle but gives the value only
    in a figure, absent from the extracted text
- name: latch reset retraction
  min: null
  max: null
  unit: mm
  note: latches reset once the output links are sufficiently retracted; magnitude
    not reported
references:
- doi: null
  arxiv: '2409.09203'
  title: 'Pinto: A latched spring actuated robot for jumping and perching'
  year: 2024
  resolved: true
tags:
- lock
- grasp
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: complements brick ''ratchet'' (card blk_bird_tendon_lock, avian tendon
  lock). Both hold without power, but this one adds a sensor-free geometric RELEASE
  trigger, so it is a snap-close or quick-drop element rather than a grip lock. Also
  adjacent to ''tip_bistable'' (Venus flytrap), which is force-triggered and not position-triggered,
  so the latch geometry here is new to the library. Brick proposal: a finger-carrier
  insert with a pivot-angle catch holding a preloaded printed leaf spring that trips
  at a set angle, for a snap-close fingertip while scraping and for a zero-power debris
  drop. CAVEAT: the biology is second-hand. Pinto gives one sentence on the trapjaw
  ant and cites a primary LaMSA paper ([35]) that was not retrieved, so mandible morphology,
  the release mechanics and my [2,8] mm ant-head estimate (NOT reported by the source)
  all need a primary-source pass before promotion. print_scale_mm chosen from the
  printed robot: the reported 118 mm leg stroke scaled down to a cobot finger, giving
  a 30-70 mm latch block inside the 5-150 mm FDM envelope. Confidence 0.6 because
  a printed latch that trips at high rate wears poorly in TPU and wants PETG or PLA.'
provenance:
  query: latching gripper
  seed: s032
  source: arxiv
  worker: s032
  batch: 1
---

# Trap-jaw ant latched spring strike

Organism: Odontomachus spp. (trap-jaw ant).

Structure. Jaws driven by head muscles that work in two modes: direct slow movement, or elastic energy pre-stored in the head with the jaws held cocked by a catch. The catch is a geometric stop rather than a muscle, and a light trigger lets it go.

Function. Gives a closing strike far more powerful than the animal's own muscle output, used for prey capture and for kicking itself off the substrate. The same catch holds a loaded state with no continuing muscle work.

Mechanism. A latch holds a loaded elastic element so the muscle can strain it slowly, then release dumps the stored energy in one step, which is latch-mediated spring actuation. Pinto's implementation keeps two properties worth putting in a brick: the release event depends only on the angle of the driving links, so timing needs no sensing, and the physical latch decouples release from spring stiffness, so a stiff high-force elastic element can serve fine control as well as a snap. Retraining the mechanism past a set retraction angle resets the catch by itself.

Scale: organism 2 to 8 mm; proposed brick 30 to 70 mm.

FDM evidence:
- Whole latched 5-bar leg and arm structure of the Pinto jumper-percher, PLA and PETG, Xu 2024 (arXiv 2409.09203, Table I lists structure as 3D printed PLA, PETG)

References:
- Pinto: A latched spring actuated robot for jumping and perching (2024), arXiv:2409.09203

Notes. OVERLAP: complements brick 'ratchet' (card blk_bird_tendon_lock, avian tendon lock). Both hold without power, but this one adds a sensor-free geometric RELEASE trigger, so it is a snap-close or quick-drop element rather than a grip lock. Also adjacent to 'tip_bistable' (Venus flytrap), which is force-triggered and not position-triggered, so the latch geometry here is new to the library. Brick proposal: a finger-carrier insert with a pivot-angle catch holding a preloaded printed leaf spring that trips at a set angle, for a snap-close fingertip while scraping and for a zero-power debris drop. CAVEAT: the biology is second-hand. Pinto gives one sentence on the trapjaw ant and cites a primary LaMSA paper ([35]) that was not retrieved, so mandible morphology, the release mechanics and my [2,8] mm ant-head estimate (NOT reported by the source) all need a primary-source pass before promotion. print_scale_mm chosen from the printed robot: the reported 118 mm leg stroke scaled down to a cobot finger, giving a 30-70 mm latch block inside the 5-150 mm FDM envelope. Confidence 0.6 because a printed latch that trips at high rate wears poorly in TPU and wants PETG or PLA.
