---
id: blk_damselfly_cap_tape_with_speed_selective
name: Damselfly cap tape with speed-selective release
organism: 'Lestes barbarus (slender demoiselle, Odonata: Lestidae) head-arrester microtrichia'
structure: Two matching fields of sub-millimetre stalks topped by hemispherical caps,
  so the tape fastens to itself cap-to-cap instead of hook-to-loop. Dozens of these
  protuberances per square centimetre on a thin flexible backing.
function: In the insect, interlocking microtrichia on the back of the head and on
  the post-cervical sclerite brace the head during high-intensity flight, substituting
  for the head muscles the animal lacks. On a gripper it is a self-mating pad carrier
  that holds under a quick tug and lets go when peeled slowly.
mechanism: 'Load path goes through stem bending: the cap is stiffer in the peel direction
  than the stalk, so most input energy is stored as stem bending and release is set
  by the strain energy reaching a critical value. The polymer is strongly non-linear,
  so a fast peel raises peak force, secant stiffness and strength while the energy
  to detach and the displacement at detachment stay almost constant - rate-selective
  rather than angle-selective release. Normal-direction restraint is weak by design
  (friction only), which is what makes slow peel easy.'
bio_scale_mm:
- 0.3
- 30.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: stem diameter
  min: 0.3
  max: 0.3
  unit: mm
  note: baseline geometry of the interlocking element
- name: stem height
  min: 1.05
  max: 1.05
  unit: mm
  note: the compliant hinge of the whole joint
- name: pitch between adjacent stems
  min: 0.64
  max: 0.64
  unit: mm
  note: gives dozens of elements per cm2
- name: cap diameter
  min: 0.5
  max: 0.5
  unit: mm
  note: self-mating hemispherical head, no loop counterpart to wear out
- name: backing thickness
  min: 0.2
  max: 0.2
  unit: mm
  note: thin substrate keeps peel compliance high
- name: peel speed
  min: 10
  max: 100
  unit: mm/s
  note: peak peel force 4.14 -> 7.53 mN (+81.9%), secant stiffness 210 -> 668 N/m
- name: mating-surface friction coefficient
  min: 0
  max: 0.2
  unit: '-'
  note: peak force 4.09 -> 5.55 mN and strain energy +64.8%; stiffness essentially
    unchanged, so surface finish is the tuning knob
- name: stroke to full release
  min: 0.0176
  max: 0.0658
  unit: mm
  note: peak force at 0.0176 mm, de-adhesion (max strain energy) at ~0.066 mm, insensitive
    to speed
references:
- doi: 10.21595/vp.2022.22553
  arxiv: null
  title: Mechanical property analysis of a novel peel-speed sensitive flexible fastener
  year: 2022
  resolved: true
tags:
- adhere
- lock
- capture
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_self_mating_cap_snag_tape (that brick''s organism line is this
  same paper and species) and blk_dragonfly_arrester_pestle_loop_interlock; the addition
  is the rate-selective numbers - peel force and stiffness rise with peel speed while
  the release stroke and dissipated energy stay fixed - which is the behaviour you
  want for a cloth pad a operator can strip off slowly but that will not fling off
  during a fast wipe. Nothing printed here: the paper is finite-element explicit dynamics
  on a modified polyurethane whose constitutive curve was measured, so both evidence
  lists are empty and the speed effect cannot be claimed for PLA/PETG. Print_scale_mm
  40-120 mm is a self-mating tape segment wrapping a fingertip; FDM would have to
  run 2-3x the source geometry (0.6-1 mm stems, 1-1.5 mm caps) because a 0.3 mm stem
  is at the edge of a 0.4 mm nozzle, and TPU''s own viscoelasticity may supply the
  speed sensitivity that the modified polyurethane does in the paper. The source''s
  own reference list points at Gorb''s dragonfly head-arrester work (10.1098/rspb.1999.0668),
  which I did not read and therefore do not cite.'
provenance:
  query: hook and loop fastener mechanics
  seed: ro007
  source: openalex
  worker: ro007
  batch: 3
---

# Damselfly cap tape with speed-selective release

Organism: Lestes barbarus (slender demoiselle, Odonata: Lestidae) head-arrester microtrichia.

Structure. Two matching fields of sub-millimetre stalks topped by hemispherical caps, so the tape fastens to itself cap-to-cap instead of hook-to-loop. Dozens of these protuberances per square centimetre on a thin flexible backing.

Function. In the insect, interlocking microtrichia on the back of the head and on the post-cervical sclerite brace the head during high-intensity flight, substituting for the head muscles the animal lacks. On a gripper it is a self-mating pad carrier that holds under a quick tug and lets go when peeled slowly.

Mechanism. Load path goes through stem bending: the cap is stiffer in the peel direction than the stalk, so most input energy is stored as stem bending and release is set by the strain energy reaching a critical value. The polymer is strongly non-linear, so a fast peel raises peak force, secant stiffness and strength while the energy to detach and the displacement at detachment stay almost constant - rate-selective rather than angle-selective release. Normal-direction restraint is weak by design (friction only), which is what makes slow peel easy.

Scale: organism 0.3 to 30 mm; proposed brick 40 to 120 mm.

References:
- Mechanical property analysis of a novel peel-speed sensitive flexible fastener (2022), doi:10.21595/vp.2022.22553

Notes. Overlaps blk_self_mating_cap_snag_tape (that brick's organism line is this same paper and species) and blk_dragonfly_arrester_pestle_loop_interlock; the addition is the rate-selective numbers - peel force and stiffness rise with peel speed while the release stroke and dissipated energy stay fixed - which is the behaviour you want for a cloth pad a operator can strip off slowly but that will not fling off during a fast wipe. Nothing printed here: the paper is finite-element explicit dynamics on a modified polyurethane whose constitutive curve was measured, so both evidence lists are empty and the speed effect cannot be claimed for PLA/PETG. Print_scale_mm 40-120 mm is a self-mating tape segment wrapping a fingertip; FDM would have to run 2-3x the source geometry (0.6-1 mm stems, 1-1.5 mm caps) because a 0.3 mm stem is at the edge of a 0.4 mm nozzle, and TPU's own viscoelasticity may supply the speed sensitivity that the modified polyurethane does in the paper. The source's own reference list points at Gorb's dragonfly head-arrester work (10.1098/rspb.1999.0668), which I did not read and therefore do not cite.
