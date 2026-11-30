---
id: blk_giraffe_prehensile_tongue_wrap_and_strip
name: Giraffe prehensile tongue wrap-and-strip
organism: Giraffa camelopardalis (giraffe)
structure: A long protrusible muscular hydrostat that reaches well past the lower
  incisors, can be hooked around a leafy shoot, and is covered dorsally by a keratinised
  papillae face; it works against the dental pad and lower incisor row.
function: It seizes a shoot, draws it into the mouth and pulls it back out so that
  one grasp harvests many leaves from a single stem, and it is the same organ used
  to strip bark and to lick enclosure walls, bars and trees. Captive animals perform
  tongue-playing and repetitive licking when no browse is offered, which shows the
  organ needs a substrate to work on.
mechanism: Closing around a stem converts the tongue into a tension loop, so retraction
  loads the shoot instead of sliding off it. The shoot is then dragged through the
  nip between tongue and dental pad in a sideways motion that shears petioles rather
  than cutting them, while the caudally tilted papillae add friction only in the drawing
  direction. Because the soft part reaches ahead of the jaws, it also selects which
  leaves enter the nip, so bite size and leaf fraction are set by the extension rather
  than by intradental mouth volume.
bio_scale_mm:
- 300.0
- 500.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: wrap loop inner diameter (grasped object)
  min: 5
  max: 25
  unit: mm
  note: browse twigs and coarse hay in the zoo study, whose smallest feed item is
    a 4 mm pellet; bracket proposed
- name: unsupported protruding length
  min: 40
  max: 120
  unit: mm
  note: proposed for a gripper finger that carries the wrap tip past the jaw line
- name: hydrostat sleeve wall thickness
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed
- name: longitudinal flexure groove count
  min: 3
  max: 8
  unit: count
  note: grooves let one axis-bendable sleeve bend toward any branch, standing in for
    hydrostat omni-directionality; proposed
- name: tip taper (tip width / base width)
  min: 0.3
  max: 0.7
  unit: ratio
  note: browsers use narrow muzzles to work into dense foliage (Pretorius et al. 2016);
    ratio proposed
- name: draw stroke length
  min: 30
  max: 100
  unit: mm
  note: stroke that pulls a shoot through the nip; proposed from the sideways stripping
    motion
references:
- doi: 10.1111/azo.12121
  arxiv: null
  title: 'Why elephant have trunks and giraffe long tongues: how plants shape large
    herbivore mouth morphology'
  year: 2015
  resolved: true
- doi: 10.1017/s0962728600024052
  arxiv: null
  title: The Effect of Increasing Dietary Fibre on Feeding, Rumination and Oral Stereotypies
    in Captive Giraffes (Giraffa Camelopardalis)
  year: 2001
  resolved: true
tags:
- grasp
- wrap
- reach
- scrape
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps blk_log_spiral / taper (continuous tapered soft appendage) and the
  tip pads; it adds the closed-loop wrap plus draw-through-nip action that a log-spiral
  finger alone does not describe, and a browser-vs-grazer narrowing of the tip. bio_scale_mm
  [300,500] is NOT reported by any source I could read: Pretorius et al. define a
  ''tongue protrusion length'' measured in cm from the incisors to the tip, but the
  numerical results are past the 20 k-character cut of the fetched text, so this bracket
  is my estimate for a large ruminant''s protrusible tongue and should be re-checked
  against a morphometric source before it is quoted. print_scale_mm [60,120] chosen
  as a full-finger brick that can encircle 5-25 mm stems and still reach into a canopy
  gap. No hit in this seed reports any 3D print, so fdm/other_print evidence is empty
  and confidence rests only on generic FDM capability of a TPU sleeve. Bark stripping
  by the young male (and its absence in the tooth-worn female) is the same nip action,
  so it is folded into this card rather than given its own brick.'
provenance:
  query: giraffe tongue prehensile
  seed: s073
  source: s2
  worker: s073
  batch: 1
---

# Giraffe prehensile tongue wrap-and-strip

Organism: Giraffa camelopardalis (giraffe).

Structure. A long protrusible muscular hydrostat that reaches well past the lower incisors, can be hooked around a leafy shoot, and is covered dorsally by a keratinised papillae face; it works against the dental pad and lower incisor row.

Function. It seizes a shoot, draws it into the mouth and pulls it back out so that one grasp harvests many leaves from a single stem, and it is the same organ used to strip bark and to lick enclosure walls, bars and trees. Captive animals perform tongue-playing and repetitive licking when no browse is offered, which shows the organ needs a substrate to work on.

Mechanism. Closing around a stem converts the tongue into a tension loop, so retraction loads the shoot instead of sliding off it. The shoot is then dragged through the nip between tongue and dental pad in a sideways motion that shears petioles rather than cutting them, while the caudally tilted papillae add friction only in the drawing direction. Because the soft part reaches ahead of the jaws, it also selects which leaves enter the nip, so bite size and leaf fraction are set by the extension rather than by intradental mouth volume.

Scale: organism 300 to 500 mm; proposed brick 60 to 120 mm.

References:
- Why elephant have trunks and giraffe long tongues: how plants shape large herbivore mouth morphology (2015), doi:10.1111/azo.12121
- The Effect of Increasing Dietary Fibre on Feeding, Rumination and Oral Stereotypies in Captive Giraffes (Giraffa Camelopardalis) (2001), doi:10.1017/s0962728600024052

Notes. Overlaps blk_log_spiral / taper (continuous tapered soft appendage) and the tip pads; it adds the closed-loop wrap plus draw-through-nip action that a log-spiral finger alone does not describe, and a browser-vs-grazer narrowing of the tip. bio_scale_mm [300,500] is NOT reported by any source I could read: Pretorius et al. define a 'tongue protrusion length' measured in cm from the incisors to the tip, but the numerical results are past the 20 k-character cut of the fetched text, so this bracket is my estimate for a large ruminant's protrusible tongue and should be re-checked against a morphometric source before it is quoted. print_scale_mm [60,120] chosen as a full-finger brick that can encircle 5-25 mm stems and still reach into a canopy gap. No hit in this seed reports any 3D print, so fdm/other_print evidence is empty and confidence rests only on generic FDM capability of a TPU sleeve. Bark stripping by the young male (and its absence in the tooth-worn female) is the same nip action, so it is folded into this card rather than given its own brick.
