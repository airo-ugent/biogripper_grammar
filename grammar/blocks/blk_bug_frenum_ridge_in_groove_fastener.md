---
id: blk_bug_frenum_ridge_in_groove_fastener
name: Bug frenum ridge-in-groove fastener
organism: Heteroptera and Auchenorrhyncha (true bugs, leafhoppers and cicadas)
structure: A frenum is a thickened finger or ridge on the costal margin of the fore
  wing that drops into a matching groove or fold along the margin of the mesoscutellum
  on the dorsal thorax. Where a true frenum is absent, the same interface is a low
  ridge or elevation on the body wall beset with tile-like microtrichia that the wing
  margin rides against.
function: It anchors the leading edge of the fore wing to the body, so the folded
  wings stay stacked and the wing root keeps its position through the stroke. Cassis
  and Weirauch record frenae in representatives of all Heteroptera infraorders examined
  except Gerromorpha, and also in Cicadomorpha and Fulgoromorpha but not Coleorrhyncha
  - the solution recurs, so it is a general interface, not a single-lineage oddity.
mechanism: 'A slide lock rather than a snap: the ridge travels freely along the groove
  and is stopped out of plane by the groove''s overhanging wall, so one translation
  is guided while peel-off is blocked. A slightly wedged ridge section makes pull-out
  tighten the fit, and tile relief on the walls adds friction against both sliding
  and peel. Because retention is spread along a line instead of concentrated at a
  point, the joint tolerates a range of engagement depths and keeps working when worn.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: rail_length_mm
  min: 25.0
  max: 90.0
  unit: mm
  note: guided travel available to the mounted pad or module
- name: ridge_width_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: crest width of the tongue
- name: engagement_depth_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: how far the ridge sits into the groove; sets peel resistance
- name: ridge_wedge_angle_deg
  min: 5
  max: 20
  unit: deg
  note: flank draft; positive values make pull-out self-tighten (my inference, not
    a source measurement)
- name: lip_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: overhanging groove wall that blocks peel
- name: slide_clearance_mm
  min: 0.1
  max: 0.4
  unit: mm
  note: ridge-to-groove fit along the travel axis
- name: tile_pitch_mm
  min: 0.3
  max: 1.2
  unit: mm
  note: microtrichia relief on the groove walls; shared parameter with the druckknopf
    card
- name: release_ramp_length_mm
  min: 3.0
  max: 8.0
  unit: mm
  note: thinned open end so the ridge can be lifted out without prying the whole rail
references:
- doi: 10.1163/187631209x458349
  arxiv: null
  title: 'Frena and druckknopf: a synopsis of two fore wing-to-body coupling mechanisms
    in Heteropterodea (Hemiptera)'
  year: 2009
  resolved: true
tags:
- lock
- stiffen
confidence: 0.65
status: verified
restricted: false
notes: 'Overlaps intervertebral / blk_brittle_star_lock (boss and recess) and ratchet
  (one-way hold), but the new content is the guided axis: it locks out of plane while
  allowing one translation, which is exactly what a wipe head or pad carrier needs
  - slide into place, then be held, and stay able to float over a curved surface.
  So this card is as much a wrists-and-compliant-mounts / mount brick as a lock brick;
  the curator may want it filed in both. Tile relief is shared with the druckknopf
  card (same source observation, a ridge here instead of a knob). EVIDENCE LEVEL:
  everything here comes from the abstract of Cassis and Weirauch 2009, which reports
  the SEM documentation of frenae ''interlocking the costal margin of the fore wing
  with the margin of the mesoscutellum'' and the tile-covered ridge in the other Panheteroptera,
  but gives no geometry and no sizes: bio_scale_mm [1,5] (engaged length of wing margin
  at the thorax) is my estimate, and the wedged self-tightening reading, the friction
  contribution and the wear tolerance are my own mechanical argument, not source claims.
  NOT cited as references per the worker rule (title only in the hit list, no abstract,
  no full text fetched), but they are the fetch targets that would fix this card''s
  evidence: D''Urso and Ippolito 1994, ''Wing-coupling apparatus of Auchenorrhyncha
  (insecta : Homoptera)'', doi:10.1016/0020-7322(94)90019-1; New 1974, ''Structural
  variation in psocopteran wing-coupling mechanisms'', doi:10.1016/0020-7322(74)90016-6;
  and especially Ma, Zhao, Ma and Ning 2021, ''Wing coupling mechanism in the butterfly
  Pieris rapae (Lepidoptera, Pieridae) and its role in taking off'', doi:10.1016/j.jinsphys.2021.104212,
  which is the likeliest place in this seed to find engagement-force numbers. PRINT
  EVIDENCE: none; both lists empty. MECHANICAL PRINT ARGUMENT: a 2-8 mm trapezoid
  ridge in a matching groove, 25-90 mm long, is a plain 2.5D print; the retaining
  lips need 0.8-2.5 mm walls to survive repeated peel, TPU 95A for those lips and
  PETG or PLA for the rail, printed with 0.1-0.4 mm clearance so it slides. print_scale_mm
  [30,90] chosen to match a finger segment or pad carrier, keeping the part inside
  the 5-150 mm window with the rail running along the build plate. No embedded instruction
  found.'
provenance:
  query: insect wing coupling hooks hamuli
  seed: s022
  source: crossref
  worker: s022
  batch: 1
---

# Bug frenum ridge-in-groove fastener

Organism: Heteroptera and Auchenorrhyncha (true bugs, leafhoppers and cicadas).

Structure. A frenum is a thickened finger or ridge on the costal margin of the fore wing that drops into a matching groove or fold along the margin of the mesoscutellum on the dorsal thorax. Where a true frenum is absent, the same interface is a low ridge or elevation on the body wall beset with tile-like microtrichia that the wing margin rides against.

Function. It anchors the leading edge of the fore wing to the body, so the folded wings stay stacked and the wing root keeps its position through the stroke. Cassis and Weirauch record frenae in representatives of all Heteroptera infraorders examined except Gerromorpha, and also in Cicadomorpha and Fulgoromorpha but not Coleorrhyncha - the solution recurs, so it is a general interface, not a single-lineage oddity.

Mechanism. A slide lock rather than a snap: the ridge travels freely along the groove and is stopped out of plane by the groove's overhanging wall, so one translation is guided while peel-off is blocked. A slightly wedged ridge section makes pull-out tighten the fit, and tile relief on the walls adds friction against both sliding and peel. Because retention is spread along a line instead of concentrated at a point, the joint tolerates a range of engagement depths and keeps working when worn.

Scale: organism 1 to 5 mm; proposed brick 30 to 90 mm.

References:
- Frena and druckknopf: a synopsis of two fore wing-to-body coupling mechanisms in Heteropterodea (Hemiptera) (2009), doi:10.1163/187631209x458349

Notes. Overlaps intervertebral / blk_brittle_star_lock (boss and recess) and ratchet (one-way hold), but the new content is the guided axis: it locks out of plane while allowing one translation, which is exactly what a wipe head or pad carrier needs - slide into place, then be held, and stay able to float over a curved surface. So this card is as much a wrists-and-compliant-mounts / mount brick as a lock brick; the curator may want it filed in both. Tile relief is shared with the druckknopf card (same source observation, a ridge here instead of a knob). EVIDENCE LEVEL: everything here comes from the abstract of Cassis and Weirauch 2009, which reports the SEM documentation of frenae 'interlocking the costal margin of the fore wing with the margin of the mesoscutellum' and the tile-covered ridge in the other Panheteroptera, but gives no geometry and no sizes: bio_scale_mm [1,5] (engaged length of wing margin at the thorax) is my estimate, and the wedged self-tightening reading, the friction contribution and the wear tolerance are my own mechanical argument, not source claims. NOT cited as references per the worker rule (title only in the hit list, no abstract, no full text fetched), but they are the fetch targets that would fix this card's evidence: D'Urso and Ippolito 1994, 'Wing-coupling apparatus of Auchenorrhyncha (insecta : Homoptera)', doi:10.1016/0020-7322(94)90019-1; New 1974, 'Structural variation in psocopteran wing-coupling mechanisms', doi:10.1016/0020-7322(74)90016-6; and especially Ma, Zhao, Ma and Ning 2021, 'Wing coupling mechanism in the butterfly Pieris rapae (Lepidoptera, Pieridae) and its role in taking off', doi:10.1016/j.jinsphys.2021.104212, which is the likeliest place in this seed to find engagement-force numbers. PRINT EVIDENCE: none; both lists empty. MECHANICAL PRINT ARGUMENT: a 2-8 mm trapezoid ridge in a matching groove, 25-90 mm long, is a plain 2.5D print; the retaining lips need 0.8-2.5 mm walls to survive repeated peel, TPU 95A for those lips and PETG or PLA for the rail, printed with 0.1-0.4 mm clearance so it slides. print_scale_mm [30,90] chosen to match a finger segment or pad carrier, keeping the part inside the 5-150 mm window with the rail running along the build plate. No embedded instruction found.
