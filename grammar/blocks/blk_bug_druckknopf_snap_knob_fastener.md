---
id: blk_bug_druckknopf_snap_knob_fastener
name: Bug druckknopf snap-knob fastener
organism: Heteropterodea (true bugs and relatives, Hemiptera)
structure: On the side of the thorax (mesepimeron) many bugs carry a knob-shaped cuticular
  elevation, a druckknopf, whose face is covered with a field of tile-like microtrichia.
  The folded hind margin of the fore wing lies against this knob and is bent down
  behind it.
function: It fastens the fore wing to the body rather than to the hind wing, holding
  the wing folded at rest and keeping its margin located through the stroke. Cassis
  and Weirauch document it by SEM in Cimicomorpha, Leptopodomorpha and Coreidae, and
  a lower tile-covered ridge serving the same purpose in Dipsocoridae, Schizopteridae
  and the remaining Pentatomomorpha they examined.
mechanism: 'It is a biological press stud: the wing margin is pushed over the knob
  and snaps into the recess behind it, so withdrawal means bending that wall outward
  again - snap-through, not sliding. Retention comes from form closure on the knob''s
  shoulder plus friction from the tile field, which multiplies real contact area and
  also resists in-plane sliding. Because the entry is a rounded knob under a stiffer
  rim, the pair self-aligns and tolerates mis-registration.'
bio_scale_mm:
- 0.1
- 0.6
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: knob_diameter_mm
  min: 4.0
  max: 12.0
  unit: mm
  note: diameter of the press-stud head
- name: knob_height_mm
  min: 3.0
  max: 10.0
  unit: mm
  note: stem plus head, sets how far the socket wall must stretch
- name: undercut_shoulder_depth_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: radial overhang the socket lip catches behind
- name: socket_wall_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: deflecting wall; TPU 95A for repeated snap-through
- name: entry_chamfer_deg
  min: 30
  max: 60
  unit: deg
  note: lead-in that makes assembly self-aligning
- name: tile_pitch_mm
  min: 0.3
  max: 1.2
  unit: mm
  note: spacing of the printed microtrichia relief on the knob face
- name: tile_height_mm
  min: 0.15
  max: 0.6
  unit: mm
  note: one or two extrusion widths; the friction texture
- name: radial_interference_mm
  min: 0.1
  max: 0.4
  unit: mm
  note: socket bore under knob diameter; achievable on FDM without calibration changes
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
confidence: 0.72
status: verified
restricted: false
notes: 'Closest existing brick is intervertebral / blk_brittle_star_lock (boss and
  recess). What this adds over it: (a) a snap-through entry, so the joint assembles
  by press rather than by align-and-close, and (b) a printed tile relief on the boss
  supplying friction and in-plane restraint. Not a duplicate of ratchet (toothed,
  one-way) or pad_scales (friction without form closure). Intended use is brick-to-brick
  rather than brick-to-object: a quick-swap coupler for fingertip pads, pad carriers
  and wrist modules, so it is lock and hold at the mount. EVIDENCE LEVEL: this is
  the only hit in s022 with a substantive abstract, and that abstract gives presence/absence
  across taxa plus the SEM description of the knob and its tile-like microtrichia
  - it gives NO measurements. bio_scale_mm [0.1,0.6] is my estimate of a bug thoracic
  knob; the snap-through reading, the friction role of the tiles and the self-alignment
  claim are my mechanical inference from a knob-shaped structure ''interlocking the
  hind margin of the fore wing with the mesothorax'' plus the name druckknopf (press-button).
  Verify against the paper''s figures. PRINT EVIDENCE: none reported in this seed;
  both lists empty. MECHANICAL PRINT ARGUMENT: a 4-12 mm spherical-cap stud with a
  1-3 mm undercut and a 0.8-2.0 mm deflection wall prints as two parts; TPU 95A for
  the socket wall and PETG or PLA for the stud, or one piece with a living hinge if
  the tiles stay shallow; 0.1-0.4 mm interference is routine on FDM. print_scale_mm
  [8,30] = stud plus the carrier plate it sits in, i.e. fingertip/pad-module size;
  the biological knob is about 20x smaller, so this is an intentional upscaling, which
  is what makes the snap-through force printable and controllable. No embedded instruction
  found (no fetched text for this seed).'
provenance:
  query: insect wing coupling hooks hamuli
  seed: s022
  source: crossref
  worker: s022
  batch: 1
---

# Bug druckknopf snap-knob fastener

Organism: Heteropterodea (true bugs and relatives, Hemiptera).

Structure. On the side of the thorax (mesepimeron) many bugs carry a knob-shaped cuticular elevation, a druckknopf, whose face is covered with a field of tile-like microtrichia. The folded hind margin of the fore wing lies against this knob and is bent down behind it.

Function. It fastens the fore wing to the body rather than to the hind wing, holding the wing folded at rest and keeping its margin located through the stroke. Cassis and Weirauch document it by SEM in Cimicomorpha, Leptopodomorpha and Coreidae, and a lower tile-covered ridge serving the same purpose in Dipsocoridae, Schizopteridae and the remaining Pentatomomorpha they examined.

Mechanism. It is a biological press stud: the wing margin is pushed over the knob and snaps into the recess behind it, so withdrawal means bending that wall outward again - snap-through, not sliding. Retention comes from form closure on the knob's shoulder plus friction from the tile field, which multiplies real contact area and also resists in-plane sliding. Because the entry is a rounded knob under a stiffer rim, the pair self-aligns and tolerates mis-registration.

Scale: organism 0.1 to 0.6 mm; proposed brick 8 to 30 mm.

References:
- Frena and druckknopf: a synopsis of two fore wing-to-body coupling mechanisms in Heteropterodea (Hemiptera) (2009), doi:10.1163/187631209x458349

Notes. Closest existing brick is intervertebral / blk_brittle_star_lock (boss and recess). What this adds over it: (a) a snap-through entry, so the joint assembles by press rather than by align-and-close, and (b) a printed tile relief on the boss supplying friction and in-plane restraint. Not a duplicate of ratchet (toothed, one-way) or pad_scales (friction without form closure). Intended use is brick-to-brick rather than brick-to-object: a quick-swap coupler for fingertip pads, pad carriers and wrist modules, so it is lock and hold at the mount. EVIDENCE LEVEL: this is the only hit in s022 with a substantive abstract, and that abstract gives presence/absence across taxa plus the SEM description of the knob and its tile-like microtrichia - it gives NO measurements. bio_scale_mm [0.1,0.6] is my estimate of a bug thoracic knob; the snap-through reading, the friction role of the tiles and the self-alignment claim are my mechanical inference from a knob-shaped structure 'interlocking the hind margin of the fore wing with the mesothorax' plus the name druckknopf (press-button). Verify against the paper's figures. PRINT EVIDENCE: none reported in this seed; both lists empty. MECHANICAL PRINT ARGUMENT: a 4-12 mm spherical-cap stud with a 1-3 mm undercut and a 0.8-2.0 mm deflection wall prints as two parts; TPU 95A for the socket wall and PETG or PLA for the stud, or one piece with a living hinge if the tiles stay shallow; 0.1-0.4 mm interference is routine on FDM. print_scale_mm [8,30] = stud plus the carrier plate it sits in, i.e. fingertip/pad-module size; the biological knob is about 20x smaller, so this is an intentional upscaling, which is what makes the snap-through force printable and controllable. No embedded instruction found (no fetched text for this seed).
