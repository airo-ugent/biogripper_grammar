---
id: blk_stiffness_tunable_palpating_fingertip
name: Stiffness-tunable palpating fingertip pad
organism: Homo sapiens (fingertip pulp and dermis over the distal phalanx)
structure: 'The fingertip is a soft pulp of septated tissue and dermis carrying mechanoreceptors
  at several depths, riding on a stiff terminal phalanx and loaded through a joint
  whose internal impedance the nervous system sets with its antagonists. Sornkarn
  2016 copied the arrangement as a two-link probe: a tip link and a base link, an
  ATI Nano17 force/torque sensor at the proximal end standing in for the tendon organ,
  and a variable-stiffness joint at the pivot.'
function: During palpation a person regulates the internal stiffness of the finger
  as well as the probing motion and sweeping speed, apparently to place the tissue
  strain field where the receptors can use it, which improves the estimate of how
  deep a hidden stiff inclusion lies.
mechanism: 'A soft finger pad deforms with the tissue and reports mostly surface shear;
  a stiffened pad transmits the inclusion''s reaction to the joint sensor, changing
  what the same sweep reveals. Sornkarn 2016 swept its probe over silicone phantoms
  (RTV27905, 1:1 mix) with a 15 mm bead buried at 2, 4 and 8 mm and found internal
  stiffness to be statistically significant for depth estimation, with a Bayesian
  combination of stiffness, indentation and probe sweeping velocity reaching 99 %
  accuracy in active and 96 % in passive perception. The printed brick is a fingertip
  pad whose pre-load is switched by the same opposed tendon pair that bends it: slack
  for a conforming wipe over a curved surface, pre-tensioned for a stiff scrape or
  a forceful press.'
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Two-link variable-stiffness indentation probe with antagonistic spring pair and
  movable anchor ring, links stated only as ABS plastic, process unstated, Sornkarn
  et al. 2016
actuation:
- servo
- tendon
- passive
parameters:
- name: hidden inclusion diameter to be detected
  min: 0.5
  max: 20
  unit: mm
  note: Sornkarn 2016 cites the T1-stage tumour range and used a 15 mm bead; sets
    the pad's contact patch size
- name: inclusion depth below the surface
  min: 2
  max: 8
  unit: mm
  note: the three phantom depths Sornkarn 2016 tested; the stiffener must resolve
    this band of tissue depths
- name: indentation depth
  min: 0
  max: 30
  unit: mm
  note: travel of the 30 mm Firgelli indentation actuator in Sornkarn 2016
- name: stiffness command travel ra
  min: 0
  max: 15
  unit: mm
  note: anchor-ring position used as the stiffness rating throughout Sornkarn 2016
- name: tip link length
  min: 80
  max: 80
  unit: mm
  note: Sornkarn 2016 l1; with the 70 mm base link and 140 mm indentation link the
    probe rest length was 290 mm
- name: probe sweeping velocity
  min: null
  max: null
  unit: mm/s
  note: a third, independent variable in Sornkarn 2016 (speed-regulated XY stage);
    the numeric velocity levels are not in the portion of the paper available
references:
- doi: 10.1371/journal.pone.0156982
  arxiv: null
  title: Morphological Computation of Haptic Perception of a Controllable Stiffness
    Probe
  year: 2016
  resolved: true
- doi: 10.1155/2009/270829
  arxiv: null
  title: Design of a 2-Finger Hand Exoskeleton for Finger Stiffness Measurements
  year: 2009
  resolved: true
tags:
- conform
- stiffen
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Tip-level counterpart of the co-contraction card, and it deliberately keeps
  the perception half of the finding: contact stiffness and strain depth, not just
  joint impedance. Overlap: ''pad_plain'' is the same envelope with no biology, so
  this card is the switchable version of it; it also shares its stiffener with card
  1 (one tendon pair, two uses) and with ''tip_bistable'' only in the sense of a discrete
  state change - bistability is snap-through, this is pre-load. Fiorilla 2009 is abstract-level
  support that finger stiffness varies with grasping posture and that measuring it
  needs a device applying fast force transients, which is the requirement a printable
  pad has to meet if the state switch is to be characterised. bio_scale_mm 10-25 mm
  is a proxy: no source here gives fingertip pad dimensions, so I used the contact
  scale implied by the 15 mm inclusion and 2-8 mm depths; print_scale_mm 15-35 mm
  chosen to sit on the existing tip family and to stay compatible with the plan''s
  tip-pad test against a 30 mm rigid cylinder. Doubt: the brick''s value is partly
  sensing, which this gripper brief only needs if a stiffness switch is fitted anyway;
  if the switch is not built, the card reduces to pad_plain. The silicone phantom
  itself is moulded, not printed, so it is not listed as print evidence.'
provenance:
  query: antagonistic tendon co-contraction stiffness finger
  seed: s035
  source: openalex
  worker: s035
  batch: 1
---

# Stiffness-tunable palpating fingertip pad

Organism: Homo sapiens (fingertip pulp and dermis over the distal phalanx).

Structure. The fingertip is a soft pulp of septated tissue and dermis carrying mechanoreceptors at several depths, riding on a stiff terminal phalanx and loaded through a joint whose internal impedance the nervous system sets with its antagonists. Sornkarn 2016 copied the arrangement as a two-link probe: a tip link and a base link, an ATI Nano17 force/torque sensor at the proximal end standing in for the tendon organ, and a variable-stiffness joint at the pivot.

Function. During palpation a person regulates the internal stiffness of the finger as well as the probing motion and sweeping speed, apparently to place the tissue strain field where the receptors can use it, which improves the estimate of how deep a hidden stiff inclusion lies.

Mechanism. A soft finger pad deforms with the tissue and reports mostly surface shear; a stiffened pad transmits the inclusion's reaction to the joint sensor, changing what the same sweep reveals. Sornkarn 2016 swept its probe over silicone phantoms (RTV27905, 1:1 mix) with a 15 mm bead buried at 2, 4 and 8 mm and found internal stiffness to be statistically significant for depth estimation, with a Bayesian combination of stiffness, indentation and probe sweeping velocity reaching 99 % accuracy in active and 96 % in passive perception. The printed brick is a fingertip pad whose pre-load is switched by the same opposed tendon pair that bends it: slack for a conforming wipe over a curved surface, pre-tensioned for a stiff scrape or a forceful press.

Scale: organism 10 to 25 mm; proposed brick 15 to 35 mm.

Other print evidence (not FDM):
- Two-link variable-stiffness indentation probe with antagonistic spring pair and movable anchor ring, links stated only as ABS plastic, process unstated, Sornkarn et al. 2016

References:
- Morphological Computation of Haptic Perception of a Controllable Stiffness Probe (2016), doi:10.1371/journal.pone.0156982
- Design of a 2-Finger Hand Exoskeleton for Finger Stiffness Measurements (2009), doi:10.1155/2009/270829

Notes. Tip-level counterpart of the co-contraction card, and it deliberately keeps the perception half of the finding: contact stiffness and strain depth, not just joint impedance. Overlap: 'pad_plain' is the same envelope with no biology, so this card is the switchable version of it; it also shares its stiffener with card 1 (one tendon pair, two uses) and with 'tip_bistable' only in the sense of a discrete state change - bistability is snap-through, this is pre-load. Fiorilla 2009 is abstract-level support that finger stiffness varies with grasping posture and that measuring it needs a device applying fast force transients, which is the requirement a printable pad has to meet if the state switch is to be characterised. bio_scale_mm 10-25 mm is a proxy: no source here gives fingertip pad dimensions, so I used the contact scale implied by the 15 mm inclusion and 2-8 mm depths; print_scale_mm 15-35 mm chosen to sit on the existing tip family and to stay compatible with the plan's tip-pad test against a 30 mm rigid cylinder. Doubt: the brick's value is partly sensing, which this gripper brief only needs if a stiffness switch is fitted anyway; if the switch is not built, the card reduces to pad_plain. The silicone phantom itself is moulded, not printed, so it is not listed as print evidence.
