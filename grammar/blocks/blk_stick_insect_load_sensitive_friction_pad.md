---
id: blk_stick_insect_load_sensitive_friction_pad
name: Stick insect load-sensitive friction pad
organism: Carausius morosus (Indian stick insect, Phasmatidae) - tarsal euplantulae,
  the convex 'heel pads' on the distal end of tarsomeres 1-4
structure: Each of the four proximal tarsomeres carries a pair of soft, convex heel
  pads whose face is covered with an array of short conical outgrowths (acanthae)
  with hemispherical tips, tip radius of curvature 0.24 +/- 0.03 um and areal density
  0.19 +/- 0.03 um^-2 (pitch about 2.3 um). Only the crest of the convex pad touches
  a smooth surface at light load, so most of the hairs are out of contact until the
  pad is pressed down.
function: 'They supply traction while the insect pushes the foot into the substrate
  - upright standing, wall and vertical climbing - without ever gluing: adhesion of
  an unloaded pad is near the noise floor of the measurement (<0.05 mN), friction
  rises steeply with normal load, and coefficients of order 1 are reached. The animal
  releases by simply unloading, no peel or detaching effort needed.'
mechanism: 'Normal load is transduced into real contact area on three nested levels:
  the convex pad recruits a larger footprint, then more conical hairs come into contact
  per unit area, then each individual hair contact changes shape from a circular tip
  print to an elongated side print. Shear resistance follows that area at a near-constant
  interfacial shear stress, so friction is proportional to load while adhesion stays
  negligible - the pad behaves like a hard material when unloaded and like a soft
  one when loaded.'
bio_scale_mm:
- 0.15
- 0.6
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: nub tip diameter
  min: 0.3
  max: 0.8
  unit: mm
  note: printed; bio tip radius 0.24 +/- 0.03 um, i.e. about 1000x coarser than the
    insect - at FDM scale the nubs interlock with real relief rather than conforming
    to glass
- name: nub pitch
  min: 0.7
  max: 2.0
  unit: mm
  note: bio density 0.19 +/- 0.03 um^-2 -> 2.3 um pitch; printed pitch set by 0.4
    mm nozzle
- name: nub height
  min: 0.4
  max: 1.5
  unit: mm
  note: no bio height in the texts read; keep height >= pitch so the cone flank engages
    before the tip, which is where the load-dependence comes from
- name: pad face convexity radius
  min: 20
  max: 150
  unit: mm
  note: convexity is level 1 of the contact-area cascade; flatter face = less load
    sensitivity
- name: pad face diameter
  min: 10
  max: 30
  unit: mm
  note: brick footprint for a fingertip insert; one insect euplantula is 0.15-0.6
    mm
- name: normal preload
  min: 2
  max: 20
  unit: N
  note: bio 1/2/4 mN = 1/6, 1/3, 2/3 of body weight for a 0.58 g insect; the knob
    is FORCE, so drive the pad by a force set-point, not a displacement
- name: wipe sliding speed
  min: 5
  max: 150
  unit: mm/s
  note: bio kinetic friction measured at 0.1 mm/s, pull-off at 0.5 mm/s
- name: pad body Shore A
  min: null
  max: null
  unit: Shore A
  note: no source number; governs how fast the footprint grows with load - sweep 60A
    to 95A TPU
references:
- doi: 10.1371/journal.pone.0081943
  arxiv: null
  title: 'Functionally Different Pads on the Same Foot Allow Control of Attachment:
    Stick Insects Have Load-Sensitive ''Heel'' Pads for Friction and Shear-Sensitive
    ''Toe'' Pads for Adhesion'
  year: 2013
  resolved: true
- doi: 10.1098/rsif.2014.0034
  arxiv: null
  title: 'Surface contact and design of fibrillar ''friction pads'' in stick insects
    (Carausius morosus): mechanisms for large friction coefficients and negligible
    adhesion'
  year: 2014
  resolved: true
- doi: 10.1242/jeb.209833
  arxiv: null
  title: Complementary effect of attachment devices in stick insects (Phasmatodea)
  year: 2019
  resolved: true
- doi: 10.1111/1744-7917.12601
  arxiv: null
  title: The earliest Timematids in Burmese amber reveal diverse tarsal pads of stick
    insects in the mid-Cretaceous
  year: 2018
  resolved: true
tags:
- wipe
- clean
- conform
- grasp
confidence: 0.72
status: verified
restricted: false
notes: 'OVERLAP: closest existing brick is blk_Load-switched roller-and-pad friction
  fingertip (bricks.json:2702) - same ''grip only while pressed'' behaviour, but there
  it is a roller and here it is contact-area recruitment in a fibrillar convex pad;
  also adjacent to the pad_bristle family (bristles = tall, this = low-aspect-ratio
  fibrils) and to pad_plain sources blk_infill_graded_tpu_friction_face and blk_spring_array_tpu_fingertip_pad.
  This card is the seed''s core: nothing in bricks.json covers euplantulae. NEW PARAMETER
  EVIDENCE: tip radius 0.24 +/- 0.03 um, density 0.19 +/- 0.03 um^-2, the 1/6-1/3-2/3
  body-weight load series, and the three-level contact cascade, all read in the full
  text of 10.1371/journal.pone.0081943 and the abstract of 10.1098/rsif.2014.0034.
  The Cretaceous amber hit is cited only as support for the pad-area-to-friction principle
  (expanded euplantula on tarsomere II, ''increased friction''); it has no engineering
  content. CAVEATS: (1) the PLoS ONE abstract renders the friction coefficient as
  an unextracted formula (''[Formula: see text] 1''), so read it as coefficient of
  about 1 or higher, not a precise value; (2) the plain-text extraction drops the
  mu-prefix on some scale bars, so my bio_scale_mm for one pad (0.15-0.6 mm) is derived
  from the reported figure scale bars (whole tarsus at 1 mm, pad SEM fields at 100-200
  um) rather than a stated pad dimension; (3) no source printed this, so fdm_evidence
  and other_print_evidence are empty by rule, and the printed version can only reproduce
  levels 1 and 3 of the cascade, not true micrometre conformation. print_scale_mm
  is my proposal (fingertip pad insert), not from a source.'
provenance:
  query: stick insect euplantulae friction
  seed: b002
  source: openalex
  worker: b002
  batch: 3
---

# Stick insect load-sensitive friction pad

Organism: Carausius morosus (Indian stick insect, Phasmatidae) - tarsal euplantulae, the convex 'heel pads' on the distal end of tarsomeres 1-4.

Structure. Each of the four proximal tarsomeres carries a pair of soft, convex heel pads whose face is covered with an array of short conical outgrowths (acanthae) with hemispherical tips, tip radius of curvature 0.24 +/- 0.03 um and areal density 0.19 +/- 0.03 um^-2 (pitch about 2.3 um). Only the crest of the convex pad touches a smooth surface at light load, so most of the hairs are out of contact until the pad is pressed down.

Function. They supply traction while the insect pushes the foot into the substrate - upright standing, wall and vertical climbing - without ever gluing: adhesion of an unloaded pad is near the noise floor of the measurement (<0.05 mN), friction rises steeply with normal load, and coefficients of order 1 are reached. The animal releases by simply unloading, no peel or detaching effort needed.

Mechanism. Normal load is transduced into real contact area on three nested levels: the convex pad recruits a larger footprint, then more conical hairs come into contact per unit area, then each individual hair contact changes shape from a circular tip print to an elongated side print. Shear resistance follows that area at a near-constant interfacial shear stress, so friction is proportional to load while adhesion stays negligible - the pad behaves like a hard material when unloaded and like a soft one when loaded.

Scale: organism 0.15 to 0.6 mm; proposed brick 15 to 40 mm.

References:
- Functionally Different Pads on the Same Foot Allow Control of Attachment: Stick Insects Have Load-Sensitive 'Heel' Pads for Friction and Shear-Sensitive 'Toe' Pads for Adhesion (2013), doi:10.1371/journal.pone.0081943
- Surface contact and design of fibrillar 'friction pads' in stick insects (Carausius morosus): mechanisms for large friction coefficients and negligible adhesion (2014), doi:10.1098/rsif.2014.0034
- Complementary effect of attachment devices in stick insects (Phasmatodea) (2019), doi:10.1242/jeb.209833
- The earliest Timematids in Burmese amber reveal diverse tarsal pads of stick insects in the mid-Cretaceous (2018), doi:10.1111/1744-7917.12601

Notes. OVERLAP: closest existing brick is blk_Load-switched roller-and-pad friction fingertip (bricks.json:2702) - same 'grip only while pressed' behaviour, but there it is a roller and here it is contact-area recruitment in a fibrillar convex pad; also adjacent to the pad_bristle family (bristles = tall, this = low-aspect-ratio fibrils) and to pad_plain sources blk_infill_graded_tpu_friction_face and blk_spring_array_tpu_fingertip_pad. This card is the seed's core: nothing in bricks.json covers euplantulae. NEW PARAMETER EVIDENCE: tip radius 0.24 +/- 0.03 um, density 0.19 +/- 0.03 um^-2, the 1/6-1/3-2/3 body-weight load series, and the three-level contact cascade, all read in the full text of 10.1371/journal.pone.0081943 and the abstract of 10.1098/rsif.2014.0034. The Cretaceous amber hit is cited only as support for the pad-area-to-friction principle (expanded euplantula on tarsomere II, 'increased friction'); it has no engineering content. CAVEATS: (1) the PLoS ONE abstract renders the friction coefficient as an unextracted formula ('[Formula: see text] 1'), so read it as coefficient of about 1 or higher, not a precise value; (2) the plain-text extraction drops the mu-prefix on some scale bars, so my bio_scale_mm for one pad (0.15-0.6 mm) is derived from the reported figure scale bars (whole tarsus at 1 mm, pad SEM fields at 100-200 um) rather than a stated pad dimension; (3) no source printed this, so fdm_evidence and other_print_evidence are empty by rule, and the printed version can only reproduce levels 1 and 3 of the cascade, not true micrometre conformation. print_scale_mm is my proposal (fingertip pad insert), not from a source.
