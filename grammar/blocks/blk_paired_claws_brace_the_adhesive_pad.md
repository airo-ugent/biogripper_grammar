---
id: blk_paired_claws_brace_the_adhesive_pad
name: Paired claws brace the adhesive pad
organism: 'Sungaya inexpectata (Zompro, 1996; Heteropterygidae, stick insect) - pretarsus:
  the paired claws and the arolium they straddle'
structure: 'The pretarsus is a Y-shaped frame: two slender, pointed, curved claws
  with one tip each, and between them a smooth pan-shaped arolium that generates adhesion
  through a large intimate contact area. The euplantulae further up the tarsus stay
  intact and untouched in the experiment.'
function: 'Claws do the obvious job of interlocking with asperities in the size range
  between their own tip diameter and their height, but the finding is that they also
  matter where they cannot interlock at all: removing claws reduces holding force
  in both pull-off and shear on every substrate, including the smooth control plate.'
mechanism: 'Grip was measured on four epoxy substrates (smooth, and replicas of 12,
  35 and 425 um polishing paper) with two, one, then zero claws per leg. Two-claw
  pull-off was 229 mN on 425 um, 126 mN on 35 um, 85 mN on smooth and 15 mN on 12
  um; one claw gave 92/22/23/5 mN and no claws gave 18/5/13/4 mN, so on the coarsest
  plate a single claw lost 60% and both claws lost 92%. The proposed mechanism is
  bracing: the two claws stabilise each other against sideways rotation and the Y
  holds the soft pad at a fixed stand-off and attitude, so the arolium keeps an even,
  loaded contact instead of rolling off; the authors note this also explains why almost
  every insect has exactly two claws.'
bio_scale_mm:
- 0.25
- 1.0
print_scale_mm:
- 8.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: claws per pad element
  min: 1
  max: 2
  unit: count
  note: tested states 2/1/0; two beats one on every substrate, so a single hook is
    not half a pair
- name: claw tip radius
  min: 0.2
  max: 0.6
  unit: mm
  note: printed; interlocking requires asperities larger than the tip radius - the
    source gives no insect tip dimension
- name: claw protrusion past pad face
  min: 0.5
  max: 3.0
  unit: mm
  note: 'design proposal: tips reach first on rough counters, pad lands only when
    pressed'
- name: inter-claw spacing at tips
  min: 2
  max: 10
  unit: mm
  note: sets which asperity wavelength can be caught and how the pad is pinched between
    the limbs of the Y
- name: brace angle (claw pair to tarsus)
  min: 30
  max: 90
  unit: deg
  note: the Y geometry that resists sideways rotation; no value in the source
- name: counter asperity size
  min: 12
  max: 425
  unit: um
  note: the standard plates; performance peaks at the largest, collapses at 12 um
- name: shear:pull-off holding ratio
  min: 1.9
  max: 2.9
  unit: '-'
  note: traction/pull-off means for the same claw state (359/126, 434/229, 202/85)
    - the element holds about 2-3x harder along the surface than away from it
- name: setup force resolution
  min: 7
  max: 7
  unit: mN
  note: accuracy limit of the biological rig; a printed benchmark rig should beat
    this, and it is why the smallest forces are only trends
references:
- doi: 10.1007/s00359-022-01570-1
  arxiv: null
  title: Gripping performance in the stick insect Sungaya inexpectata in dependence
    on the pretarsal architecture
  year: 2022
  resolved: true
- doi: 10.1242/jeb.209833
  arxiv: null
  title: Complementary effect of attachment devices in stick insects (Phasmatodea)
  year: 2019
  resolved: true
tags:
- grasp
- lock
- adhere
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: this repeats the mechanism of blk_claw_rim_with_soft_pad_synergy
  (bricks.json:1141, ''Insecta tarsi: pretarsal claws combined with arolium/plantular
  adhesive pads''), so its value is the evidence, not a new brick shape: species-level
  data (Sungaya inexpectata), the claw-count series 2/1/0 with absolute forces per
  roughness, the shear:pull-off ratio, and the fact that claws help even where they
  cannot interlock. Also adjacent to blk_Insect claw frictional self-lock on protrusions
  (:2456), blk_Paired elastically connected pretarsal claws (:3146), blk_Beetle claw
  spiny interlocking grip (:788) and pad_microspine''s blk_squirrel_claw_asperity_hook_lock.
  MATERIAL NOTE: the test substrates were made by two-step moulding (polyvinylsiloxane
  dental negative -> epoxy positive, cured 24 h at 70 C), i.e. casting, NOT a print
  of the mechanism, so they do not belong in either evidence list; they are still
  the cheapest benchmark rig to reproduce for our pads. DATE DISCREPANCY: the hit
  record gives year 2022 (published online 24 Sep 2022) while the article header in
  the full text reads J Comp Physiol A (2023) 209:313-323 - I kept 2022 as in the
  tool result. bio_scale_mm from figure 1 scale bar (1 mm) of the tarsus, not a stated
  claw dimension. No source printed this element; print_scale_mm (a pretarsal claw-and-rim
  element 8-25 mm, printable in PETG or TPU over a compliant pad) is my proposal.'
provenance:
  query: stick insect euplantulae friction
  seed: b002
  source: openalex
  worker: b002
  batch: 3
---

# Paired claws brace the adhesive pad

Organism: Sungaya inexpectata (Zompro, 1996; Heteropterygidae, stick insect) - pretarsus: the paired claws and the arolium they straddle.

Structure. The pretarsus is a Y-shaped frame: two slender, pointed, curved claws with one tip each, and between them a smooth pan-shaped arolium that generates adhesion through a large intimate contact area. The euplantulae further up the tarsus stay intact and untouched in the experiment.

Function. Claws do the obvious job of interlocking with asperities in the size range between their own tip diameter and their height, but the finding is that they also matter where they cannot interlock at all: removing claws reduces holding force in both pull-off and shear on every substrate, including the smooth control plate.

Mechanism. Grip was measured on four epoxy substrates (smooth, and replicas of 12, 35 and 425 um polishing paper) with two, one, then zero claws per leg. Two-claw pull-off was 229 mN on 425 um, 126 mN on 35 um, 85 mN on smooth and 15 mN on 12 um; one claw gave 92/22/23/5 mN and no claws gave 18/5/13/4 mN, so on the coarsest plate a single claw lost 60% and both claws lost 92%. The proposed mechanism is bracing: the two claws stabilise each other against sideways rotation and the Y holds the soft pad at a fixed stand-off and attitude, so the arolium keeps an even, loaded contact instead of rolling off; the authors note this also explains why almost every insect has exactly two claws.

Scale: organism 0.25 to 1 mm; proposed brick 8 to 25 mm.

References:
- Gripping performance in the stick insect Sungaya inexpectata in dependence on the pretarsal architecture (2022), doi:10.1007/s00359-022-01570-1
- Complementary effect of attachment devices in stick insects (Phasmatodea) (2019), doi:10.1242/jeb.209833

Notes. OVERLAP: this repeats the mechanism of blk_claw_rim_with_soft_pad_synergy (bricks.json:1141, 'Insecta tarsi: pretarsal claws combined with arolium/plantular adhesive pads'), so its value is the evidence, not a new brick shape: species-level data (Sungaya inexpectata), the claw-count series 2/1/0 with absolute forces per roughness, the shear:pull-off ratio, and the fact that claws help even where they cannot interlock. Also adjacent to blk_Insect claw frictional self-lock on protrusions (:2456), blk_Paired elastically connected pretarsal claws (:3146), blk_Beetle claw spiny interlocking grip (:788) and pad_microspine's blk_squirrel_claw_asperity_hook_lock. MATERIAL NOTE: the test substrates were made by two-step moulding (polyvinylsiloxane dental negative -> epoxy positive, cured 24 h at 70 C), i.e. casting, NOT a print of the mechanism, so they do not belong in either evidence list; they are still the cheapest benchmark rig to reproduce for our pads. DATE DISCREPANCY: the hit record gives year 2022 (published online 24 Sep 2022) while the article header in the full text reads J Comp Physiol A (2023) 209:313-323 - I kept 2022 as in the tool result. bio_scale_mm from figure 1 scale bar (1 mm) of the tarsus, not a stated claw dimension. No source printed this element; print_scale_mm (a pretarsal claw-and-rim element 8-25 mm, printable in PETG or TPU over a compliant pad) is my proposal.
