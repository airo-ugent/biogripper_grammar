---
id: blk_hook_puncture_anchor_in_foam
name: Hook puncture anchor in foam
organism: 'None named by the source: the tested substrates are cork board, plywood
  and brick facade, engaged by robot foot hooks'
structure: A single about 0.6 mm gauge point with a barb, held in a printed toe so
  only its tip leaves the surface of the blade, set at a shallow built-in angle on
  an independently sprung carrier.
function: 'The point engages three very different media by three different routes:
  it punctures and tears a soft pseudo-granular sheet such as cork, it shares between
  pre-existing asperities and active digging on a smoother board, and it catches strong
  pre-formed asperities on hard pitted material. For a gripper this is the difference
  between holding a sponge or a microfibre cloth and holding a tile or a pitted basin.'
mechanism: 'Engagement force scales with the normal preload applied to the point,
  and the binding failure mode moves with substrate stiffness: overloading a soft
  sheet tears the medium, a smooth hard surface starves the array of purchase, and
  on a hard pitted surface the point itself fractures or plastically deforms when
  the foot fails to disengage. Measured maximum static cling (Table I means, five
  tests) was 52 to 79.2 deg on cork, 52.6 to 92 deg on brick and 36.2 to 62.4 deg
  on plywood with hooks, against 20.8 to 57.2 deg for blank printed tines with no
  points across the same three surfaces. Hook size made no discernible difference
  within the group tested, so substrate and preload, not gauge, are the parameters
  that matter.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence:
- PLA toes printed in batches over embedded, cut to length size 12 fish hooks, Martone
  et al. 2019 (process stated only as 3D printing / additive manufacturing)
- Blank (hookless) legs fabricated as printed tines for the control condition, Martone
  et al. 2019
actuation:
- passive
- servo
parameters:
- name: hook wire diameter
  min: 0.6
  max: 0.6
  unit: mm
  note: no adhesion difference found across the hook sizes the source tried, so gauge
    is a weak parameter
- name: hook stock
  min: null
  max: null
  unit: null
  note: size 12 plain shank fish hook cut to length; a commercial point, not a printed
    one
- name: toe / blade thickness
  min: 1.5
  max: 3.0
  unit: mm
  note: thick enough to bury the hook and expose only the tip
- name: points per pad
  min: 9
  max: 81
  unit: count
  note: source uses 9 per leg; microspine grippers in general distribute load over
    hundreds of millimetre-scale hooks, so a printed pad can go well past nine
- name: static cling on soft sheet (cork)
  min: 52
  max: 79.2
  unit: deg
  note: Table I, no tail, two postures; with the preload tail 60.4 to 66.4, i.e. preload
    helps least on the softest substrate
- name: static cling on hard pitted (brick)
  min: 52.6
  max: 92
  unit: deg
  note: Table I; highly placement dependent, 16 to 22 deg standard deviation because
    asperity quality varies across the face and edges
- name: static cling on smooth board (plywood)
  min: 36.2
  max: 62.4
  unit: deg
  note: Table I; the underperforming surface, with tightly clustered results
- name: static cling with hookless tines
  min: 20.8
  max: 57.2
  unit: deg
  note: control cassettes; the point of this card is the delta between these and the
    three rows above
references:
- doi: null
  arxiv: '1906.04811'
  title: Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines
  year: 2019
  resolved: true
tags:
- grasp
- adhere
- capture
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'This is the card that answers gap 6 of the batch brief, which asks to ground
  pad_microspine on the media rather than on rock: it is the only one of this seed''s
  surfaces that behaves like open-cell foam or cloth (cork is described as soft and
  pseudo-granular, engaged by puncture and tearing), and its headline number is that
  on that soft surface hooks raised static cling from 34.6-40 deg to 52-79.2 deg.
  Overlaps pad_microspine, blk_hinged_microspine_carrier_array and blk_squirrel_claw_asperity_hook_lock;
  differs from all of them in that the substrate, not the hook geometry, is the object
  of study, so treat it as a parameter set for the existing pad_microspine template
  rather than a new brick. Caveats for the curator: the working point is a steel fish
  hook, and an all-printed point would need rigid PETG or PLA at roughly that gauge
  because soft TPU will not puncture cork or a sponge skin; the soft-substrate failure
  mode is tearing the media, which for a cloth-carrying gripper means this anchor
  will damage what it holds; no forces are reported, only angles; the source reports
  no size for any organism, so bio_scale_mm [1,5] is a nominal insect foot-hair field
  bracket and print_scale_mm [10,40] is my proposal for a hooked patch on a fingertip,
  sized from the printed toe (only the tip of a 1.5 mm blade carries the point) rather
  than from a published printed pad.'
provenance:
  query: microspine fabric
  seed: o001
  source: arxiv
  worker: o001
  batch: 2
---

# Hook puncture anchor in foam

Organism: None named by the source: the tested substrates are cork board, plywood and brick facade, engaged by robot foot hooks.

Structure. A single about 0.6 mm gauge point with a barb, held in a printed toe so only its tip leaves the surface of the blade, set at a shallow built-in angle on an independently sprung carrier.

Function. The point engages three very different media by three different routes: it punctures and tears a soft pseudo-granular sheet such as cork, it shares between pre-existing asperities and active digging on a smoother board, and it catches strong pre-formed asperities on hard pitted material. For a gripper this is the difference between holding a sponge or a microfibre cloth and holding a tile or a pitted basin.

Mechanism. Engagement force scales with the normal preload applied to the point, and the binding failure mode moves with substrate stiffness: overloading a soft sheet tears the medium, a smooth hard surface starves the array of purchase, and on a hard pitted surface the point itself fractures or plastically deforms when the foot fails to disengage. Measured maximum static cling (Table I means, five tests) was 52 to 79.2 deg on cork, 52.6 to 92 deg on brick and 36.2 to 62.4 deg on plywood with hooks, against 20.8 to 57.2 deg for blank printed tines with no points across the same three surfaces. Hook size made no discernible difference within the group tested, so substrate and preload, not gauge, are the parameters that matter.

Scale: organism 1 to 5 mm; proposed brick 10 to 40 mm.

Other print evidence (not FDM):
- PLA toes printed in batches over embedded, cut to length size 12 fish hooks, Martone et al. 2019 (process stated only as 3D printing / additive manufacturing)
- Blank (hookless) legs fabricated as printed tines for the control condition, Martone et al. 2019

References:
- Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines (2019), arXiv:1906.04811

Notes. This is the card that answers gap 6 of the batch brief, which asks to ground pad_microspine on the media rather than on rock: it is the only one of this seed's surfaces that behaves like open-cell foam or cloth (cork is described as soft and pseudo-granular, engaged by puncture and tearing), and its headline number is that on that soft surface hooks raised static cling from 34.6-40 deg to 52-79.2 deg. Overlaps pad_microspine, blk_hinged_microspine_carrier_array and blk_squirrel_claw_asperity_hook_lock; differs from all of them in that the substrate, not the hook geometry, is the object of study, so treat it as a parameter set for the existing pad_microspine template rather than a new brick. Caveats for the curator: the working point is a steel fish hook, and an all-printed point would need rigid PETG or PLA at roughly that gauge because soft TPU will not puncture cork or a sponge skin; the soft-substrate failure mode is tearing the media, which for a cloth-carrying gripper means this anchor will damage what it holds; no forces are reported, only angles; the source reports no size for any organism, so bio_scale_mm [1,5] is a nominal insect foot-hair field bracket and print_scale_mm [10,40] is my proposal for a hooked patch on a fingertip, sized from the printed toe (only the tip of a 1.5 mm blade carries the point) rather than from a published printed pad.
