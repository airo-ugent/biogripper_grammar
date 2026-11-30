---
id: blk_adductor_aponeurosis_band_keeper
name: Adductor aponeurosis band keeper
organism: Homo sapiens (thumb metacarpophalangeal joint)
structure: A fibrous aponeurosis sheet crosses superficial to the thumb's ulnar collateral
  band and fuses with it near the phalanx, leaving only about 2 mm of tissue cuff
  at the insertion for repair; the palmar side of the same joints carries matching
  sheets, the first annular pulley and the deep transverse metacarpal ligament. No
  source in this seed dimensions the sheet, only describes it surgically as a layer
  a torn ligament can be trapped against.
function: While intact, the sheet holds the tensioned band on its anatomical path
  so the band keeps its moment arm across the joint. When a ruptured band flips superficial
  to the sheet, the Stener lesion of the skier's thumb, it cannot fall back into place
  and the joint stays unstable, so the sheet rather than the band alone carries the
  restraint.
mechanism: 'The sheet works as a tension-only bridge standing a little proud of the
  band: it blocks out-of-plane bowstringing while still letting the band slide and
  take up length. Printed as a thin TPU strap on two bosses over a lateral stay, it
  keeps a slack or overloaded band in its groove, which is what makes an unactuated
  lateral restraint survive the sideways pull of a scraping or wiping stroke. The
  2 mm cuff surgeons leave at the insertion is a usable floor for the strap''s edge
  margin around the band''s anchor.'
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 6.0
- 20.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: keeper_edge_margin_mm
  min: 2.0
  max: 2.0
  unit: mm
  note: tissue cuff left intact at the insertion, reused as the strap's clearance
    around the anchor
- name: retained_band_width_mm
  min: 4.0
  max: 8.0
  unit: mm
  note: width of the band the keeper must hold down
- name: span_between_bosses_mm
  min: 12.0
  max: 14.0
  unit: mm
  note: band length, i.e. the groove the strap has to cover
- name: strap_min_wall_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposal at the tpu95a minimum wall so the keeper flexes with the joint
- name: boss_diameter_mm
  min: 3.2
  max: 3.2
  unit: mm
  note: tunnel diameter reported for anatomic fixation, reused as boss spacing feature
references:
- doi: 10.1007/s12178-017-9381-z
  arxiv: null
  title: Thumb collateral ligament injuries in the athlete
  year: 2017
  resolved: true
- doi: 10.1148/radiol.2222010182
  arxiv: null
  title: MR Imaging of the Metacarpophalangeal Joints of the Fingers
  year: 2002
  resolved: true
- doi: 10.1002/jum.14575
  arxiv: null
  title: 'Injuries to the Collateral Ligaments of the Metacarpophalangeal and Interphalangeal
    Joints: Sonographic Appearance'
  year: 2018
  resolved: true
tags:
- stiffen
- lock
- grasp
confidence: 0.75
status: verified
restricted: false
notes: 'Trivially printable as a strap and two bosses, hence the confidence, but the
  value is contingent on card 1 - a keeper is only worth having over a band. Overlap:
  nearest existing brick is route (tendon routing, biology ''intersegmental muscle
  bands'', grammar/bricks/route.yaml), and this should probably be promoted as a routing
  variant rather than a new brick; the difference is that it confines a passive lateral
  stay against out-of-plane escape instead of guiding an active flexion tendon. The
  palmar-side relatives named in the radiology record (first annular pulley, deep
  transverse metacarpal ligament, sagittal band, transverse extensor-hood fibers)
  are the same keeper idea at other joints and could widen one brick later. bio_scale_mm
  is an estimate; no source sizes the sheet. No print evidence in any source.'
provenance:
  query: ligament joint human finger collateral
  seed: s207
  source: openalex
  worker: s207
  batch: 1
---

# Adductor aponeurosis band keeper

Organism: Homo sapiens (thumb metacarpophalangeal joint).

Structure. A fibrous aponeurosis sheet crosses superficial to the thumb's ulnar collateral band and fuses with it near the phalanx, leaving only about 2 mm of tissue cuff at the insertion for repair; the palmar side of the same joints carries matching sheets, the first annular pulley and the deep transverse metacarpal ligament. No source in this seed dimensions the sheet, only describes it surgically as a layer a torn ligament can be trapped against.

Function. While intact, the sheet holds the tensioned band on its anatomical path so the band keeps its moment arm across the joint. When a ruptured band flips superficial to the sheet, the Stener lesion of the skier's thumb, it cannot fall back into place and the joint stays unstable, so the sheet rather than the band alone carries the restraint.

Mechanism. The sheet works as a tension-only bridge standing a little proud of the band: it blocks out-of-plane bowstringing while still letting the band slide and take up length. Printed as a thin TPU strap on two bosses over a lateral stay, it keeps a slack or overloaded band in its groove, which is what makes an unactuated lateral restraint survive the sideways pull of a scraping or wiping stroke. The 2 mm cuff surgeons leave at the insertion is a usable floor for the strap's edge margin around the band's anchor.

Scale: organism 8 to 20 mm; proposed brick 6 to 20 mm.

References:
- Thumb collateral ligament injuries in the athlete (2017), doi:10.1007/s12178-017-9381-z
- MR Imaging of the Metacarpophalangeal Joints of the Fingers (2002), doi:10.1148/radiol.2222010182
- Injuries to the Collateral Ligaments of the Metacarpophalangeal and Interphalangeal Joints: Sonographic Appearance (2018), doi:10.1002/jum.14575

Notes. Trivially printable as a strap and two bosses, hence the confidence, but the value is contingent on card 1 - a keeper is only worth having over a band. Overlap: nearest existing brick is route (tendon routing, biology 'intersegmental muscle bands', grammar/bricks/route.yaml), and this should probably be promoted as a routing variant rather than a new brick; the difference is that it confines a passive lateral stay against out-of-plane escape instead of guiding an active flexion tendon. The palmar-side relatives named in the radiology record (first annular pulley, deep transverse metacarpal ligament, sagittal band, transverse extensor-hood fibers) are the same keeper idea at other joints and could widen one brick later. bio_scale_mm is an estimate; no source sizes the sheet. No print evidence in any source.
