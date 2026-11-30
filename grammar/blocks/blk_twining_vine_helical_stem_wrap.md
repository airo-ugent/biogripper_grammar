---
id: blk_twining_vine_helical_stem_wrap
name: Twining vine helical stem wrap
organism: Twining angiosperm vines (Convolvulaceae / morning-glory and hop type);
  organism not named by the available source
structure: A slender, non-lignified stem apex whose elongating tip wraps a support
  in a short helical collar of one to a few turns. Off-axis arrangement of the cortical
  and vascular strands biases the growing axis into a spiral, so the collar's pitch
  is set by the support diameter rather than by a fixed mould.
function: Anchors a climbing plant without building rigid supporting tissue, and lets
  one organ pass from loose search to tight grip as the support diameter changes.
  The wrap self-tightens with continued growth instead of loosening, which is why
  a vine is hard to pull off a post once engaged.
mechanism: Circumnutation sweeps the elongating apex around until it touches a support;
  contact then drives differential growth on opposite sides of the stem so the tip
  winds into a helix that bears against the object. Gripping force comes from growth-driven
  interference at the moving tip, not from stored elastic deflection, so the wrap
  conforms to any diameter it meets. Once the load is carried, the inner side stiffens,
  converting a soft conforming wrap into a locked one.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 25.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: helix coil (wrap) diameter
  min: 15
  max: 80
  unit: mm
  note: Proposed, not source-reported. Range covers the tube, pipe and rail diameters
    a wiping gripper has to hook onto.
- name: helix pitch
  min: 5
  max: 40
  unit: mm
  note: Proposed. Pitch sets how many turns engage a given object length; a vine tightens
    pitch as it climbs.
- name: number of engaged turns
  min: 1
  max: 4
  unit: turns
  note: Proposed. Wrap angle 90-360 deg per turn; one turn already gives a hook, more
    turns convert slipping load into capstan-style wrap tension.
- name: stem / core diameter
  min: 2
  max: 8
  unit: mm
  note: Proposed, guided by the vine stems this mimics; sets bending compliance of
    the helix and printable wall count in TPU.
- name: grip interaction force ceiling
  min: 0
  max: 4.69
  unit: N
  note: 'From arXiv 2502.03914: the calibrated range of the FBG sensor that was closed-loop
    controlled on a soft grow-and-twine gripper. Gives a measurable force band for
    a twining brick.'
- name: asymmetric outer-shell stiffness
  min: null
  max: null
  unit: note
  note: 'Proposed brick feature: a stiffer print wall or inlay on the outer side of
    the helix only, mimicking lignification of the loaded side that locks the wrap.
    No source value.'
references:
- doi: null
  arxiv: '2502.03914'
  title: A Flexible FBG-Based Contact Force Sensor for Robotic Gripping Systems
  year: 2025
  resolved: true
tags:
- wrap
- grasp
- conform
- reach
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'UNDER-REFERENCED - do not promote as-is. Seed s016 (''twining gripper'', arxiv)
  returned exactly ONE hit, and that hit is a force-sensor paper: the twining gripper
  appears in it only as a citation to the authors'' own earlier work (their ref. [18],
  a ''soft grow-and-twine gripper''), which is not in this seed''s hits and which
  I could not fetch. What the one source actually supports is: (i) a grow-and-twine
  soft gripper exists and ''adapts to objects of varying weights, shapes, and sizes'',
  (ii) closed-loop force control on it ''significantly improved gripping stability''
  across three objects of various materials and weights, (iii) a 0-4.69 N interaction-force
  band. The organism, structure, function and mechanism paragraphs above are my own
  words from general plant biology (circumnutation, contact-induced differential growth,
  lignification) and are NOT claims made by arXiv 2502.03914; bio_scale_mm [1,20]
  is likewise general knowledge, not source-reported. Next batch should fetch the
  primary grow-and-twine / material-grown continuum literature and a twining-plant
  mechanics paper before this card is ranked. KEY BRICK-CRAFT LIMITATION worth keeping
  regardless: the biological mechanism gets its grip from tip growth (adding material
  at the apex), which a static FDM brick cannot reproduce; a printed version can only
  be a pre-formed helix, i.e. a hook that must be driven onto the object by the host
  gripper. Hence actuation ''other'' = the growth term, plus ''passive'' for the printed
  helix. That makes this brick a wrap-and-hook element (good for hauling a brush or
  scraper around a pipe), not a grower. OVERLAP: partially with existing blk_log_spiral
  (octopus trunk / SpiRobs continuum) and the taper brick - but those get conformance
  from a variable-radius continuum arm, whereas twining gets it from a diameter-agnostic
  helix that self-tightens; the twining card''s distinct contribution is the capstan-style
  multi-turn wrap and the asymmetric-stiffness lock, neither of which blk_log_spiral
  or blk_bird_tendon_lock covers (the tendon lock is a joint ratchet, not a wrap).
  print_scale_mm [25,120] chosen so one brick can take 1-3 turns on 15-60 mm targets
  at a 2-8 mm core while staying inside the 5-150 mm FDM band and matching existing
  finger/segment scale. No printed version of this mechanism is reported in the source
  I read, so both evidence lists are empty.'
provenance:
  query: twining gripper
  seed: s016
  source: arxiv
  worker: s016
  batch: 1
---

# Twining vine helical stem wrap

Organism: Twining angiosperm vines (Convolvulaceae / morning-glory and hop type); organism not named by the available source.

Structure. A slender, non-lignified stem apex whose elongating tip wraps a support in a short helical collar of one to a few turns. Off-axis arrangement of the cortical and vascular strands biases the growing axis into a spiral, so the collar's pitch is set by the support diameter rather than by a fixed mould.

Function. Anchors a climbing plant without building rigid supporting tissue, and lets one organ pass from loose search to tight grip as the support diameter changes. The wrap self-tightens with continued growth instead of loosening, which is why a vine is hard to pull off a post once engaged.

Mechanism. Circumnutation sweeps the elongating apex around until it touches a support; contact then drives differential growth on opposite sides of the stem so the tip winds into a helix that bears against the object. Gripping force comes from growth-driven interference at the moving tip, not from stored elastic deflection, so the wrap conforms to any diameter it meets. Once the load is carried, the inner side stiffens, converting a soft conforming wrap into a locked one.

Scale: organism 1 to 20 mm; proposed brick 25 to 120 mm.

References:
- A Flexible FBG-Based Contact Force Sensor for Robotic Gripping Systems (2025), arXiv:2502.03914

Notes. UNDER-REFERENCED - do not promote as-is. Seed s016 ('twining gripper', arxiv) returned exactly ONE hit, and that hit is a force-sensor paper: the twining gripper appears in it only as a citation to the authors' own earlier work (their ref. [18], a 'soft grow-and-twine gripper'), which is not in this seed's hits and which I could not fetch. What the one source actually supports is: (i) a grow-and-twine soft gripper exists and 'adapts to objects of varying weights, shapes, and sizes', (ii) closed-loop force control on it 'significantly improved gripping stability' across three objects of various materials and weights, (iii) a 0-4.69 N interaction-force band. The organism, structure, function and mechanism paragraphs above are my own words from general plant biology (circumnutation, contact-induced differential growth, lignification) and are NOT claims made by arXiv 2502.03914; bio_scale_mm [1,20] is likewise general knowledge, not source-reported. Next batch should fetch the primary grow-and-twine / material-grown continuum literature and a twining-plant mechanics paper before this card is ranked. KEY BRICK-CRAFT LIMITATION worth keeping regardless: the biological mechanism gets its grip from tip growth (adding material at the apex), which a static FDM brick cannot reproduce; a printed version can only be a pre-formed helix, i.e. a hook that must be driven onto the object by the host gripper. Hence actuation 'other' = the growth term, plus 'passive' for the printed helix. That makes this brick a wrap-and-hook element (good for hauling a brush or scraper around a pipe), not a grower. OVERLAP: partially with existing blk_log_spiral (octopus trunk / SpiRobs continuum) and the taper brick - but those get conformance from a variable-radius continuum arm, whereas twining gets it from a diameter-agnostic helix that self-tightens; the twining card's distinct contribution is the capstan-style multi-turn wrap and the asymmetric-stiffness lock, neither of which blk_log_spiral or blk_bird_tendon_lock covers (the tendon lock is a joint ratchet, not a wrap). print_scale_mm [25,120] chosen so one brick can take 1-3 turns on 15-60 mm targets at a 2-8 mm core while staying inside the 5-150 mm FDM band and matching existing finger/segment scale. No printed version of this mechanism is reported in the source I read, so both evidence lists are empty.
