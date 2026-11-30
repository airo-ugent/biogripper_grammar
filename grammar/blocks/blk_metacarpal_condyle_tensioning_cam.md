---
id: blk_metacarpal_condyle_tensioning_cam
name: Metacarpal condyle tensioning cam
organism: Homo sapiens (finger metacarpophalangeal joint)
structure: The metacarpal head is a double condyle whose articular radius changes
  from dorsal to volar, and the collateral bands attach on small dense footprints
  set off the geometric centre of that joint. Averaged footprint centres measured
  on cadaver specimens lie 4.2 mm from the dorsal surface and 5.3 mm proximal to the
  articular surface at the origin, and 2.8 mm from the volar surface and 3.4 mm distal
  to the phalangeal base at the insertion.
function: The cam shape converts joint angle into a definite slack-and-tension schedule
  for the collateral bands, so the knuckle is loose for reach and tight for pinch.
  A scoping review of the joint's mechanics links the shape of the metacarpal head
  directly to band tension and, through it, to the usable range of motion.
mechanism: With anchors off-centre and a radius that changes along the arc, one portion
  of the band holds near-constant length through flexion - the reported isometric
  behaviour of the volar part in extension - while the rest lengthens, so tension
  only climbs inside a chosen angle window. The surgical literature reports that the
  same band moved to a non-anatomic anchor alters joint biomechanics, which is direct
  evidence that geometry rather than material sets the behaviour. A printed version
  is a finger segment whose joint face is a shaped cam with two lateral anchor bosses
  at fixed offsets, giving angle-selective pretension from geometry alone.
bio_scale_mm:
- 12.0
- 22.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: origin_dorsal_offset_mm
  min: 4.2
  max: 4.2
  unit: mm
  note: anchor boss position from the dorsal face of the printed condyle
- name: origin_proximal_offset_mm
  min: 5.3
  max: 5.3
  unit: mm
  note: anchor boss position proximal to the joint surface
- name: insertion_volar_offset_mm
  min: 2.8
  max: 2.8
  unit: mm
  note: distal anchor boss from the volar face
- name: insertion_distal_offset_mm
  min: 3.4
  max: 3.4
  unit: mm
  note: distal anchor boss distal to the phalangeal-side base
- name: tension_window_deg
  min: 0
  max: 30
  unit: deg
  note: arc over which the cam moves the band from slack to taut (accessory tight
    at 0, proper tight at 30)
- name: condyle_radius_growth_mm
  min: null
  max: null
  unit: mm
  note: not reported by any source in this seed; needs a measured or fitted cam, the
    main open parameter
- name: anchor_boss_diameter_mm
  min: 3.2
  max: 3.2
  unit: mm
  note: bicortical tunnel diameter used for anatomic graft fixation, reused as the
    printed boss/tunnel size
- name: hinge_pin_diameter_mm
  min: 1.14
  max: 1.14
  unit: mm
  note: 0.045 in Kirschner wire used to hold the joint at 20-30 deg while tissue heals
references:
- doi: 10.1016/j.morpho.2024.100770
  arxiv: null
  title: 'The mechanics of the collateral ligaments in the metacarpophalangeal joints:
    A scoping review'
  year: 2024
  resolved: true
- doi: 10.1007/s12178-017-9381-z
  arxiv: null
  title: Thumb collateral ligament injuries in the athlete
  year: 2017
  resolved: true
- doi: 10.1148/radiol.2222010181
  arxiv: null
  title: MR Imaging of the Metacarpophalangeal Joints of the Fingers
  year: 2002
  resolved: true
tags:
- stiffen
- grasp
- reach
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'bio_scale_mm is my estimate, not a source figure: the condyle is nowhere dimensioned
  in this seed, and 12-22 mm is inferred from the 4.2/5.3 mm footprint offsets and
  the 12-14 mm band length. print_scale_mm 10-30 mm is one knuckle segment within
  the existing flexure/vertebra envelope. The one hard number a template needs - how
  much the cam radius grows along the arc - is not in any source, so the brick should
  start as a fitted profile measured off the printed joint, which is why confidence
  sits at 0.7 rather than higher. Overlap: this is the joint-face counterpart of the
  reciprocal-band card above and should be promoted together with it; against the
  library it adds a shaped joint face to vertebra, whose joint enum is only round
  / rectangular / full_width / half_round_lock (grammar/bricks/vertebra.yaml), and
  it is not flexure, which gets compliance from a hinge thickness rather than from
  an off-centre cam. No print evidence in any source.'
provenance:
  query: ligament joint human finger collateral
  seed: s207
  source: openalex
  worker: s207
  batch: 1
---

# Metacarpal condyle tensioning cam

Organism: Homo sapiens (finger metacarpophalangeal joint).

Structure. The metacarpal head is a double condyle whose articular radius changes from dorsal to volar, and the collateral bands attach on small dense footprints set off the geometric centre of that joint. Averaged footprint centres measured on cadaver specimens lie 4.2 mm from the dorsal surface and 5.3 mm proximal to the articular surface at the origin, and 2.8 mm from the volar surface and 3.4 mm distal to the phalangeal base at the insertion.

Function. The cam shape converts joint angle into a definite slack-and-tension schedule for the collateral bands, so the knuckle is loose for reach and tight for pinch. A scoping review of the joint's mechanics links the shape of the metacarpal head directly to band tension and, through it, to the usable range of motion.

Mechanism. With anchors off-centre and a radius that changes along the arc, one portion of the band holds near-constant length through flexion - the reported isometric behaviour of the volar part in extension - while the rest lengthens, so tension only climbs inside a chosen angle window. The surgical literature reports that the same band moved to a non-anatomic anchor alters joint biomechanics, which is direct evidence that geometry rather than material sets the behaviour. A printed version is a finger segment whose joint face is a shaped cam with two lateral anchor bosses at fixed offsets, giving angle-selective pretension from geometry alone.

Scale: organism 12 to 22 mm; proposed brick 10 to 30 mm.

References:
- The mechanics of the collateral ligaments in the metacarpophalangeal joints: A scoping review (2024), doi:10.1016/j.morpho.2024.100770
- Thumb collateral ligament injuries in the athlete (2017), doi:10.1007/s12178-017-9381-z
- MR Imaging of the Metacarpophalangeal Joints of the Fingers (2002), doi:10.1148/radiol.2222010181

Notes. bio_scale_mm is my estimate, not a source figure: the condyle is nowhere dimensioned in this seed, and 12-22 mm is inferred from the 4.2/5.3 mm footprint offsets and the 12-14 mm band length. print_scale_mm 10-30 mm is one knuckle segment within the existing flexure/vertebra envelope. The one hard number a template needs - how much the cam radius grows along the arc - is not in any source, so the brick should start as a fitted profile measured off the printed joint, which is why confidence sits at 0.7 rather than higher. Overlap: this is the joint-face counterpart of the reciprocal-band card above and should be promoted together with it; against the library it adds a shaped joint face to vertebra, whose joint enum is only round / rectangular / full_width / half_round_lock (grammar/bricks/vertebra.yaml), and it is not flexure, which gets compliance from a hinge thickness rather than from an off-centre cam. No print evidence in any source.
