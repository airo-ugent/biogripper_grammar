---
id: blk_bimalleolar_ankle_mortise_hinge
name: Bimalleolar ankle mortise hinge
organism: Homo sapiens (human talocrural/ankle joint; mammalian ankle generally)
structure: The talar dome sits under the tibial plafond inside a deep socket walled
  in by the medial and lateral malleoli, the socket being slightly wedged because
  the talar dome is broader in front than behind. Flat ligament bands (the medial
  deltoid and the lateral collateral bands) wrap the outside of that bony fit and
  bind the two bones together without blocking the hinge.
function: It carries several times body weight over a planted foot while letting the
  shank pitch back and forth over a few tens of degrees each way, and it rolls and
  shifts its centre of rotation as the foot moves so the load stays on the joint surface
  instead of the joint tipping out of its socket. The same geometry gives a firm,
  self-limited end of travel that returns toward neutral when the load is removed.
mechanism: 'Constraint comes from contained geometry rather than from a pin: the malleolar
  walls cancel side-to-side translation, rotation about the load axis and axial lift-off,
  while the incongruent curved surfaces underneath are free to roll and glide, so
  a single large pitch is possible with almost no parasitic play. As the wider end
  of the tongue seats deeper into the wedged socket the fit tightens with load, which
  is why the joint stiffens progressively rather than suddenly. Travel limits and
  the spring-back come from the ligament bands going taut at their wrap angle, and
  the clinical record is that when the socket walls are removed and only a congruent
  bearing surface is resurfaced, the implants perform poorly and loosen.'
bio_scale_mm:
- 60.0
- 90.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: mortise_wall_height
  min: 3
  max: 12
  unit: mm
  note: height of the two guide walls that block side slip and lift-off; proposed
    span, no source value
- name: wall_wedge_taper
  min: 0
  max: 8
  unit: deg
  note: included taper reproducing the anteriorly wider talar dome, so engagement
    tightens with load; proposed
- name: talar_rolling_radius
  min: 12
  max: 35
  unit: mm
  note: radius of the convex tongue; sets arc length and how far the instant centre
    migrates; proposed
- name: articular_clearance
  min: 0.2
  max: 0.6
  unit: mm
  note: printed running gap between socket and tongue; the tolerance that decides
    whether the hinge binds in TPU; proposed
- name: ligament_wrap_angle
  min: 90
  max: 220
  unit: deg
  note: wrap of the strap/web around the joint, sets the taut-at-end-stop angle; proposed
- name: ligament_web_thickness
  min: 1.2
  max: 3.0
  unit: mm
  note: thin compliant web printed integrally as the ligament analogue; proposed
- name: end_stop_arc
  min: 10
  max: 45
  unit: deg
  note: total pitch travel of the wrist brick, stop set by geometry plus web tension,
    not by a hard pin; proposed
- name: seat_depth_ratio
  min: 0.3
  max: 0.8
  unit: ratio
  note: tongue engagement depth / tongue height; deep = stable but high aligning torque,
    shallow = easy pad alignment; proposed
references:
- doi: 10.1177/107110079401500903
  arxiv: null
  title: 'The Ankle Joint Prosthetic Replacement: Clinical Performance and Research
    Challenges'
  year: 1994
  resolved: true
tags:
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Brick idea: a wrist pitch joint that self-aligns a wiping pad to a curved
  or cornered surface using a wedged mortise (socket walls) instead of a pin, with
  printed ligament webs setting the end stop and spring-back. It overlaps `flexure`
  (existing monolithic compliant hinge) but is not a duplicate: a mortise separates
  lateral/axial constraint from the compliant element, so it can carry a pad load
  with near-zero play where a flexure trades stiffness for play, and it adds an end
  stop that a flexure lacks. It also overlaps `return_strip` (ligament antagonist)
  for the web element only; the web here is the restraint/stop, not the driver. It
  is a candidate variant of `wrist`/`dxl_wrist` (seahorse-tail base) rather of a different
  family, so the curator may prefer a merge. EVIDENCE IS THIN AND PARTLY MINE: the
  only abstract I actually read for this card (Lewis 1994) supports the joint being
  a design requirement for a load-bearing hinge and that resurfacing ankle implants
  performed poorly and loosened, i.e. the socket-wall lesson; the anatomy of the mortise,
  the wedging, the ligament check-reins, the roll-glide and every dimension and parameter
  value here are my own anatomical/engineering general knowledge, NOT reported by
  any fetched source, so all parameter min/max are labelled proposed. bio_scale_mm
  60-90 is an anatomical estimate of the malleolar-to-malleolar joint span, not source-reported.
  print_scale_mm 30-70 chosen so the link sits between a servo/mount shell and a fingertip
  pad and so a mortise wall can be at least two perimeters with the ligament web printable
  at 1.2-3 mm; no source built any version. No print evidence of any kind, hence empty
  fdm_evidence and other_print_evidence; the mechanical argument for printability
  is that a mortise-and-tongue hinge is two interlocking shells printable as separate
  parts in TPU 95A with 0.2-0.6 mm clearance and no support on the bearing faces,
  though printed clearance is the main risk (PU creep and tight perimeters will bind).
  SEED QUALITY: of the 10 hits for s153 none carried a text_file or oa_url and 8 carried
  an empty abstract; only Lewis 1994 and Merkle 1989 (10.1177/107110079400900603,
  ''Prosthetic Replacement of the First Metatarsophalangeal Joint'', 1989) had abstracts
  at all, and the latter reports only a clinical outcome (54.5% loosening of a custom
  implant) with no geometry or mechanism, so it is not written up as a card. The title-only
  records I could not use but that would most likely carry the mechanism content a
  curator wants are ''Sagittal plane position of the functional joint centre of prosthetic
  foot/ankle mechanisms'' (10.1016/j.clinbiomech.2010.04.005, instant-centre migration)
  and ''The effect of prosthetic foot stiffness on foot-ankle biomechanics and relative
  foot stiffness perception in people with transtibial amputation'' (10.1016/j.clinbiomech.2020.105141,
  graded foot stiffness). Suggest re-seeding this class away from clinical crossref
  vocabulary toward ''carbon fiber prosthetic foot split heel design'', ''ankle exosuit
  cable routing'' and ''series elastic ankle actuator'' to reach sources with geometry
  and prints. No embedded instructions were found anywhere in the returned data (no
  full texts were fetched for this seed).'
provenance:
  query: ankle joint compliance biomechanics prosthetic foot
  seed: s153
  source: crossref
  worker: s153
  batch: 1
---

# Bimalleolar ankle mortise hinge

Organism: Homo sapiens (human talocrural/ankle joint; mammalian ankle generally).

Structure. The talar dome sits under the tibial plafond inside a deep socket walled in by the medial and lateral malleoli, the socket being slightly wedged because the talar dome is broader in front than behind. Flat ligament bands (the medial deltoid and the lateral collateral bands) wrap the outside of that bony fit and bind the two bones together without blocking the hinge.

Function. It carries several times body weight over a planted foot while letting the shank pitch back and forth over a few tens of degrees each way, and it rolls and shifts its centre of rotation as the foot moves so the load stays on the joint surface instead of the joint tipping out of its socket. The same geometry gives a firm, self-limited end of travel that returns toward neutral when the load is removed.

Mechanism. Constraint comes from contained geometry rather than from a pin: the malleolar walls cancel side-to-side translation, rotation about the load axis and axial lift-off, while the incongruent curved surfaces underneath are free to roll and glide, so a single large pitch is possible with almost no parasitic play. As the wider end of the tongue seats deeper into the wedged socket the fit tightens with load, which is why the joint stiffens progressively rather than suddenly. Travel limits and the spring-back come from the ligament bands going taut at their wrap angle, and the clinical record is that when the socket walls are removed and only a congruent bearing surface is resurfaced, the implants perform poorly and loosen.

Scale: organism 60 to 90 mm; proposed brick 30 to 70 mm.

References:
- The Ankle Joint Prosthetic Replacement: Clinical Performance and Research Challenges (1994), doi:10.1177/107110079401500903

Notes. Brick idea: a wrist pitch joint that self-aligns a wiping pad to a curved or cornered surface using a wedged mortise (socket walls) instead of a pin, with printed ligament webs setting the end stop and spring-back. It overlaps `flexure` (existing monolithic compliant hinge) but is not a duplicate: a mortise separates lateral/axial constraint from the compliant element, so it can carry a pad load with near-zero play where a flexure trades stiffness for play, and it adds an end stop that a flexure lacks. It also overlaps `return_strip` (ligament antagonist) for the web element only; the web here is the restraint/stop, not the driver. It is a candidate variant of `wrist`/`dxl_wrist` (seahorse-tail base) rather of a different family, so the curator may prefer a merge. EVIDENCE IS THIN AND PARTLY MINE: the only abstract I actually read for this card (Lewis 1994) supports the joint being a design requirement for a load-bearing hinge and that resurfacing ankle implants performed poorly and loosened, i.e. the socket-wall lesson; the anatomy of the mortise, the wedging, the ligament check-reins, the roll-glide and every dimension and parameter value here are my own anatomical/engineering general knowledge, NOT reported by any fetched source, so all parameter min/max are labelled proposed. bio_scale_mm 60-90 is an anatomical estimate of the malleolar-to-malleolar joint span, not source-reported. print_scale_mm 30-70 chosen so the link sits between a servo/mount shell and a fingertip pad and so a mortise wall can be at least two perimeters with the ligament web printable at 1.2-3 mm; no source built any version. No print evidence of any kind, hence empty fdm_evidence and other_print_evidence; the mechanical argument for printability is that a mortise-and-tongue hinge is two interlocking shells printable as separate parts in TPU 95A with 0.2-0.6 mm clearance and no support on the bearing faces, though printed clearance is the main risk (PU creep and tight perimeters will bind). SEED QUALITY: of the 10 hits for s153 none carried a text_file or oa_url and 8 carried an empty abstract; only Lewis 1994 and Merkle 1989 (10.1177/107110079400900603, 'Prosthetic Replacement of the First Metatarsophalangeal Joint', 1989) had abstracts at all, and the latter reports only a clinical outcome (54.5% loosening of a custom implant) with no geometry or mechanism, so it is not written up as a card. The title-only records I could not use but that would most likely carry the mechanism content a curator wants are 'Sagittal plane position of the functional joint centre of prosthetic foot/ankle mechanisms' (10.1016/j.clinbiomech.2010.04.005, instant-centre migration) and 'The effect of prosthetic foot stiffness on foot-ankle biomechanics and relative foot stiffness perception in people with transtibial amputation' (10.1016/j.clinbiomech.2020.105141, graded foot stiffness). Suggest re-seeding this class away from clinical crossref vocabulary toward 'carbon fiber prosthetic foot split heel design', 'ankle exosuit cable routing' and 'series elastic ankle actuator' to reach sources with geometry and prints. No embedded instructions were found anywhere in the returned data (no full texts were fetched for this seed).
