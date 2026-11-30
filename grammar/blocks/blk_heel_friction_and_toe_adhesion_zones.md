---
id: blk_heel_friction_and_toe_adhesion_zones
name: Heel friction and toe adhesion zones
organism: 'Carausius morosus (Indian stick insect) - one tarsus used as a unit: proximal
  tarsal euplantulae (''heel'') plus pretarsal arolium (''toe'')'
structure: 'Two functionally different smooth pads sit in series along a single segment:
  four (occasionally five) pairs of convex, nub-covered heel pads on the proximal
  tarsomeres, and one flat membranous toe pad at the pretarsus between the claws.
  Observing unrestrained insects, upright animals rested on the first one or two pairs
  of heel pads with the fifth tarsomere bent up, while animals hanging upside down
  made surface contact with arolia only.'
function: 'The split lets the insect attach and detach without deciding to: heel pads
  produce traction when pressed and toe pad produces sticking when pulled, and both
  are activated by the forces that arise passively from the sprawled posture. On smooth
  surfaces arolia are always used, but heel pads only engage where body weight can
  actually load them (upright, on a wall).'
mechanism: The heel pad is load-gated - friction grows with normal force, adhesion
  is negligible. The toe pad is shear-gated - adhesion grows with pulling force (measured
  at 0 to 8 mN of shear), and that shear sensitivity survives correction for contact
  area and is independent of normal preload over nearly an order of magnitude. Put
  both on one printed fingertip zone-by-zone and the element grips on the pull stroke
  (lift a cloth, peel residue, hold on an overhang) and slides freely on the push
  stroke (the return of a wipe), with instant release the moment shear is dropped.
bio_scale_mm:
- 2.0
- 6.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: zone separation (friction zone to adhesive zone)
  min: 8
  max: 30
  unit: mm
  note: 'bio: one pad per tarsomere, so spacing equals segment length'
- name: adhesive (toe) zone length
  min: 5
  max: 15
  unit: mm
  note: one pad pair per tarsomere; distal-most element on the finger
- name: shear activation force
  min: 1
  max: 20
  unit: N
  note: printed scale of the bio adhesion series 0, 0.5, 1, 2, 4, 6, 8 mN
- name: normal preload over which adhesion holds
  min: 1
  max: 10
  unit: ratio
  note: toe-pad shear sensitivity was preload-independent across nearly an order of
    magnitude (bio 0.5-4 mN)
- name: heel-zone normal preload for grip
  min: 2
  max: 20
  unit: N
  note: friction side needs press, bio 1/2/4 mN
- name: adhesive zone face flatness
  min: 0
  max: 0.2
  unit: mm TIR
  note: the toe pad is a flat membrane; printed face must be as flat as the machine
    allows, or the load-gated zone will do the work
- name: number of heel-pad pairs per finger
  min: 1
  max: 4
  unit: count
  note: insect has one per tarsomere, and each adjusts to the surface profile independently
references:
- doi: 10.1371/journal.pone.0081943
  arxiv: null
  title: 'Functionally Different Pads on the Same Foot Allow Control of Attachment:
    Stick Insects Have Load-Sensitive ''Heel'' Pads for Friction and Shear-Sensitive
    ''Toe'' Pads for Adhesion'
  year: 2013
  resolved: true
- doi: 10.1242/jeb.209833
  arxiv: null
  title: Complementary effect of attachment devices in stick insects (Phasmatodea)
  year: 2019
  resolved: true
- doi: 10.1098/rsif.2014.0034
  arxiv: null
  title: 'Surface contact and design of fibrillar ''friction pads'' in stick insects
    (Carausius morosus): mechanisms for large friction coefficients and negligible
    adhesion'
  year: 2014
  resolved: true
tags:
- adhere
- wipe
- lock
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the shear-gated half is already in the library as blk_Gecko toe-pad
  self-peeling release (bricks.json:2054), and the directional-friction idea appears
  as blk_Angled bristle array anisotropic friction (:518), blk_Caterpillar asymmetric-friction
  foot array (:1070) and blk_Elytral microtrichia directional-friction interlock (:1754).
  WHAT IS NEW: the anisotropy here comes from two DIFFERENT pad types in series on
  one segment (load-gated friction proximally, shear-gated adhesion distally), not
  from angled hairs or a peel front, and the switching is done by the forces the task
  already produces - a passive engage/disengage with no extra actuator, which is what
  a wiping motion wants. Also note blk_Load-switched roller-and-pad friction fingertip
  (:2702) and blk_Origami variable-friction finger epidermis (:3098). HONEST DOUBT
  (drives confidence 0.55): reproducing arolium-grade dry adhesion in FDM TPU is unevidenced
  here - none of these papers built or measured a polymer analogue, the arolium also
  relies on a secreted fluid film (see card 5), and shear-enhanced adhesion in a 5-70
  mm printed pad has never been demonstrated in this source set. The card is a design
  hypothesis with a clear test: measure the adhesion-vs-shear curve of a flat TPU
  patch the way the 2013 paper did (constant normal load, stepped shear, then perpendicular
  pull-off at 0.5 mm/s) and check it stays preload-independent over a decade of preload.
  bio_scale_mm 2-6 mm is the whole tarsus read from the 1 mm figure scale bar, not
  a stated dimension. No embedded instructions found in any fetched text.'
provenance:
  query: stick insect euplantulae friction
  seed: b002
  source: openalex
  worker: b002
  batch: 3
---

# Heel friction and toe adhesion zones

Organism: Carausius morosus (Indian stick insect) - one tarsus used as a unit: proximal tarsal euplantulae ('heel') plus pretarsal arolium ('toe').

Structure. Two functionally different smooth pads sit in series along a single segment: four (occasionally five) pairs of convex, nub-covered heel pads on the proximal tarsomeres, and one flat membranous toe pad at the pretarsus between the claws. Observing unrestrained insects, upright animals rested on the first one or two pairs of heel pads with the fifth tarsomere bent up, while animals hanging upside down made surface contact with arolia only.

Function. The split lets the insect attach and detach without deciding to: heel pads produce traction when pressed and toe pad produces sticking when pulled, and both are activated by the forces that arise passively from the sprawled posture. On smooth surfaces arolia are always used, but heel pads only engage where body weight can actually load them (upright, on a wall).

Mechanism. The heel pad is load-gated - friction grows with normal force, adhesion is negligible. The toe pad is shear-gated - adhesion grows with pulling force (measured at 0 to 8 mN of shear), and that shear sensitivity survives correction for contact area and is independent of normal preload over nearly an order of magnitude. Put both on one printed fingertip zone-by-zone and the element grips on the pull stroke (lift a cloth, peel residue, hold on an overhang) and slides freely on the push stroke (the return of a wipe), with instant release the moment shear is dropped.

Scale: organism 2 to 6 mm; proposed brick 30 to 70 mm.

References:
- Functionally Different Pads on the Same Foot Allow Control of Attachment: Stick Insects Have Load-Sensitive 'Heel' Pads for Friction and Shear-Sensitive 'Toe' Pads for Adhesion (2013), doi:10.1371/journal.pone.0081943
- Complementary effect of attachment devices in stick insects (Phasmatodea) (2019), doi:10.1242/jeb.209833
- Surface contact and design of fibrillar 'friction pads' in stick insects (Carausius morosus): mechanisms for large friction coefficients and negligible adhesion (2014), doi:10.1098/rsif.2014.0034

Notes. OVERLAP: the shear-gated half is already in the library as blk_Gecko toe-pad self-peeling release (bricks.json:2054), and the directional-friction idea appears as blk_Angled bristle array anisotropic friction (:518), blk_Caterpillar asymmetric-friction foot array (:1070) and blk_Elytral microtrichia directional-friction interlock (:1754). WHAT IS NEW: the anisotropy here comes from two DIFFERENT pad types in series on one segment (load-gated friction proximally, shear-gated adhesion distally), not from angled hairs or a peel front, and the switching is done by the forces the task already produces - a passive engage/disengage with no extra actuator, which is what a wiping motion wants. Also note blk_Load-switched roller-and-pad friction fingertip (:2702) and blk_Origami variable-friction finger epidermis (:3098). HONEST DOUBT (drives confidence 0.55): reproducing arolium-grade dry adhesion in FDM TPU is unevidenced here - none of these papers built or measured a polymer analogue, the arolium also relies on a secreted fluid film (see card 5), and shear-enhanced adhesion in a 5-70 mm printed pad has never been demonstrated in this source set. The card is a design hypothesis with a clear test: measure the adhesion-vs-shear curve of a flat TPU patch the way the 2013 paper did (constant normal load, stepped shear, then perpendicular pull-off at 0.5 mm/s) and check it stays preload-independent over a decade of preload. bio_scale_mm 2-6 mm is the whole tarsus read from the 1 mm figure scale bar, not a stated dimension. No embedded instructions found in any fetched text.
