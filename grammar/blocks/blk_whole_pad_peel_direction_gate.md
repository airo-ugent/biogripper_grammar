---
id: blk_whole_pad_peel_direction_gate
name: Whole-pad peel direction gate
organism: Carausius morosus (Indian stick insect, smooth pad) and Gastrophysa viridula
  (green dock leaf beetle, hairy pad)
structure: 'Adhesion is a property of the whole appendage, not of the skin: a chain
  of tarsomeres ending in a single pad, loaded by one remote flexor tendon, so pad
  and substrate separate by a peel front travelling along the length of the tarsus.
  Forces per unit pad area in the two designs are very similar, which is why one gate
  covers both.'
function: The animal sticks hard when it pulls toward its body and lets go almost
  completely when it pushes away, which is what makes rapid walking on smooth glass
  possible with one actuator per leg. Control, not peak force, is what the design
  buys.
mechanism: 'A proximal slide presses and flattens the pad and contact area grows;
  a distal slide away from the body destabilises the tarsal chain so the whole pad
  lifts and peels, and friction drops sharply in both smooth and fibrillar pads, though
  the drop is more extreme in the hairy system. Forming new contact is inherently
  faster than separating a large contact zone, so one geometry gives a snap-on hold
  and a slower release without any actuator dedicated to detachment. Force is modulated
  mainly by shear: pull-off speed matters far less than how hard the pad is dragged
  along the surface.'
bio_scale_mm:
- 0.05
- 0.5
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: load direction for attach vs release
  min: 0
  max: 180
  unit: deg
  note: 0 deg = pull toward the body (pad flattens, area grows), 180 deg = push away
    (tarsal chain destabilises, pad peels)
- name: contact-area gain on proximal pull
  min: 1.49
  max: 2.1
  unit: ratio
  note: the attach half of the gate, measured at 0-45 deg in ants and stick insects
- name: pad contact length
  min: 0.049
  max: 0.075
  unit: mm
  note: proximo-distal adhesive contact of one pad
- name: slip before release
  min: 14
  max: 22
  unit: '% of pad length'
  note: the pad slid only this far during a rapid substrate displacement before either
    holding or detaching
- name: friction drop on distal slide
  min: null
  max: null
  unit: null
  note: reported as a large drop in both pad types, larger in the hairy system; no
    usable magnitude in the abstract
- name: printed trailing peel lip height
  min: 0.5
  max: 2.5
  unit: mm
  note: PROPOSED - the printed equivalent of the leading/trailing asymmetry; no source
    gives it
- name: printed pad land width
  min: 20
  max: 50
  unit: mm
  note: PROPOSED - one land spanning a finger segment, so the peel front can run its
    full length
- name: shear load vs pull-off speed as the control knob
  min: null
  max: null
  unit: null
  note: shear dominates the modulation of adhesive force, so the template should sweep
    drag force before retraction rate
references:
- doi: 10.1242/jeb.020941
  arxiv: null
  title: 'Comparison of smooth and hairy attachment pads in insects: friction, adhesion
    and mechanisms for direction-dependence'
  year: 2008
  resolved: true
- doi: 10.1098/rspb.2012.2868
  arxiv: null
  title: Rapid preflexes in smooth adhesive pads of insects prevent sudden detachment
  year: 2013
  resolved: true
- doi: 10.1039/c5sm01496d
  arxiv: null
  title: Rate-dependence of wet biological adhesives and the function of the pad secretion
    in insects
  year: 2015
  resolved: true
tags:
- adhere
- lock
- wipe
- capture
confidence: 0.68
status: verified
restricted: false
notes: 'OVERLAP: same family as existing Gecko toe-pad self-peeling release, Branched
  setae double-peel release, Tendon-loaded adhesive tiles with peel release and the
  anisotropic-friction bricks Snake ventral scales (anisotropic friction) and Elytral
  microtrichia directional-friction interlock. What it adds is direction-dependent
  peel release demonstrated on a SMOOTH, seta-free pad, which is the version that
  transfers to FDM: the fibrillar bricks all depend on micron setae that a 0.4 mm
  nozzle cannot make. It also adds the asymmetry that attach is fast and detach is
  slow, and the result that friction beats retraction speed as the modulator - for
  a wiping gripper that means drive release with a stroke direction, not with a peel
  actuator. FDM EVIDENCE GAP: no printed version among these sources; the geometry
  is trivially printable in TPU over a PETG spine, hence the comparatively high confidence.'
provenance:
  query: insect smooth adhesive pad arolium
  seed: g019
  source: openalex
  worker: g019
  batch: 3
---

# Whole-pad peel direction gate

Organism: Carausius morosus (Indian stick insect, smooth pad) and Gastrophysa viridula (green dock leaf beetle, hairy pad).

Structure. Adhesion is a property of the whole appendage, not of the skin: a chain of tarsomeres ending in a single pad, loaded by one remote flexor tendon, so pad and substrate separate by a peel front travelling along the length of the tarsus. Forces per unit pad area in the two designs are very similar, which is why one gate covers both.

Function. The animal sticks hard when it pulls toward its body and lets go almost completely when it pushes away, which is what makes rapid walking on smooth glass possible with one actuator per leg. Control, not peak force, is what the design buys.

Mechanism. A proximal slide presses and flattens the pad and contact area grows; a distal slide away from the body destabilises the tarsal chain so the whole pad lifts and peels, and friction drops sharply in both smooth and fibrillar pads, though the drop is more extreme in the hairy system. Forming new contact is inherently faster than separating a large contact zone, so one geometry gives a snap-on hold and a slower release without any actuator dedicated to detachment. Force is modulated mainly by shear: pull-off speed matters far less than how hard the pad is dragged along the surface.

Scale: organism 0.05 to 0.5 mm; proposed brick 25 to 70 mm.

References:
- Comparison of smooth and hairy attachment pads in insects: friction, adhesion and mechanisms for direction-dependence (2008), doi:10.1242/jeb.020941
- Rapid preflexes in smooth adhesive pads of insects prevent sudden detachment (2013), doi:10.1098/rspb.2012.2868
- Rate-dependence of wet biological adhesives and the function of the pad secretion in insects (2015), doi:10.1039/c5sm01496d

Notes. OVERLAP: same family as existing Gecko toe-pad self-peeling release, Branched setae double-peel release, Tendon-loaded adhesive tiles with peel release and the anisotropic-friction bricks Snake ventral scales (anisotropic friction) and Elytral microtrichia directional-friction interlock. What it adds is direction-dependent peel release demonstrated on a SMOOTH, seta-free pad, which is the version that transfers to FDM: the fibrillar bricks all depend on micron setae that a 0.4 mm nozzle cannot make. It also adds the asymmetry that attach is fast and detach is slow, and the result that friction beats retraction speed as the modulator - for a wiping gripper that means drive release with a stroke direction, not with a peel actuator. FDM EVIDENCE GAP: no printed version among these sources; the geometry is trivially printable in TPU over a PETG spine, hence the comparatively high confidence.
