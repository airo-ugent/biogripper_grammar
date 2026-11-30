---
id: blk_dragonfly_arrester_pestle_loop_interlock
name: Dragonfly arrester pestle-loop interlock
organism: Odonata (dragonflies), arrester apparatus, via an engineering analogue
structure: An array of pestle-shaped elements, each a stem whose head is wider than
  its shaft, presented as one face of a fastener tape paired with a loop pile tape;
  the shape replaces the open J of a conventional hook.
function: In the robot, a reversible interlock that holds in shear, releases on pull-off
  without destroying either face, and stays within tolerance after tens of thousands
  of cycles; the biological model is claimed to be the dragonfly arrester that locks
  paired abdominal appendages, which the abstract does not describe.
mechanism: Engagement deflects the compliant stem so the head snaps past the loop,
  and the neck then bears under the loop, so holding load goes into stem bending and
  the head does not have to pierce the fibre. Finite element simulation located the
  separation-induced strain at the base of the pestle, whereas in a hook it sits mid-shaft,
  which is why the pestle recovers and the hook plastically deforms or breaks. Peel
  force is set by geometry over 0.4-6.5 N, shear holding is about twice a commercial
  hook tape, and separation is far quieter.
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: peeling force
  min: 0.4
  max: 6.5
  unit: N
  note: tunable over this range by pestle geometry, reported as 0.4 +/- 0.14 to 6.5
    +/- 0.72 N
- name: cycles at retained force
  min: 4000
  max: 30000
  unit: cycles
  note: pestle kept force and structure to 30,000 detach/reattach cycles; most commercial
    hooks were deformed or broken by 4,000
- name: separation sound level
  min: 49
  max: 70
  unit: dB
  note: 49 +/- 7.4 dB pestle-loop vs 70 +/- 3.5 dB hook-loop, relevant to a cobot
    working near people
- name: shear holding relative to hook tape
  min: 1
  max: 2
  unit: x commercial hook tape
  note: pestle-loop shear adhesion about twice Velcro
- name: element height
  min: 2
  max: 4
  unit: mm
  note: 'proposal, not in the abstract: scale at which a 0.4 mm nozzle prints a head
    with three or more perimeters in TPU 95A or PETG'
- name: element pitch
  min: 2
  max: 6
  unit: mm
  note: 'proposal, not in the abstract: matched to the loop size of a microfibre cloth
    or a mesh sleeve rather than to a single fibre'
- name: strain concentration location
  min: null
  max: null
  unit: null
  note: 'qualitative FEA result, no number: keep the printed root thick and let the
    head carry the catch, so the element springs back instead of taking a set'
references:
- doi: 10.1002/advs.201700787
  arxiv: null
  title: Bioinspired Superdurable Pestle-Loop Mechanical Interlocker with Tunable
    Peeling Force, Strong Shear Adhesion, and Low Noise
  year: 2018
  resolved: true
- doi: 10.3389/fnano.2021.667287
  arxiv: null
  title: Bioinspired Smart Materials With Externally-Stimulated Switchable Adhesion
  year: 2021
  resolved: true
tags:
- adhere
- lock
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Disclosure: only the abstract was available, so the biological content is
  one clause (''inspired by the arrester system of dragonfly'') and no anatomy is
  described. bio_scale_mm is NOT reported by the source - I entered an odonate abdomen-segment
  size class as a placeholder and the curator should treat it as unverified; if the
  pipeline requires source-backed biology, demote this to an engineering-analogue
  card or merge it with the burdock card. The value carried here is the quantitative
  durability, peel-force and noise envelope, the best evidence in this seed for a
  reusable printed snag pad that survives contact disturbance while wiping. The second
  reference is a review whose abstract classifies mechanically-based adhesion as one
  of four switchable-adhesion routes; it supports the category, not the geometry.
  No printing evidence either kind: the pestle tape is moulded or woven nylon and
  the process is not stated, so both lists are empty by the rule against inferring
  a process. Possible merge target with the mushroom-cap card (same wide-head-on-narrow-stem
  family, different stiffness regime), flagged rather than merged so the curator chooses.'
provenance:
  query: burdock hook velcro attachment mechanics
  seed: s119
  source: openalex
  worker: s119
  batch: 1
---

# Dragonfly arrester pestle-loop interlock

Organism: Odonata (dragonflies), arrester apparatus, via an engineering analogue.

Structure. An array of pestle-shaped elements, each a stem whose head is wider than its shaft, presented as one face of a fastener tape paired with a loop pile tape; the shape replaces the open J of a conventional hook.

Function. In the robot, a reversible interlock that holds in shear, releases on pull-off without destroying either face, and stays within tolerance after tens of thousands of cycles; the biological model is claimed to be the dragonfly arrester that locks paired abdominal appendages, which the abstract does not describe.

Mechanism. Engagement deflects the compliant stem so the head snaps past the loop, and the neck then bears under the loop, so holding load goes into stem bending and the head does not have to pierce the fibre. Finite element simulation located the separation-induced strain at the base of the pestle, whereas in a hook it sits mid-shaft, which is why the pestle recovers and the hook plastically deforms or breaks. Peel force is set by geometry over 0.4-6.5 N, shear holding is about twice a commercial hook tape, and separation is far quieter.

Scale: organism 3 to 15 mm; proposed brick 30 to 60 mm.

References:
- Bioinspired Superdurable Pestle-Loop Mechanical Interlocker with Tunable Peeling Force, Strong Shear Adhesion, and Low Noise (2018), doi:10.1002/advs.201700787
- Bioinspired Smart Materials With Externally-Stimulated Switchable Adhesion (2021), doi:10.3389/fnano.2021.667287

Notes. Disclosure: only the abstract was available, so the biological content is one clause ('inspired by the arrester system of dragonfly') and no anatomy is described. bio_scale_mm is NOT reported by the source - I entered an odonate abdomen-segment size class as a placeholder and the curator should treat it as unverified; if the pipeline requires source-backed biology, demote this to an engineering-analogue card or merge it with the burdock card. The value carried here is the quantitative durability, peel-force and noise envelope, the best evidence in this seed for a reusable printed snag pad that survives contact disturbance while wiping. The second reference is a review whose abstract classifies mechanically-based adhesion as one of four switchable-adhesion routes; it supports the category, not the geometry. No printing evidence either kind: the pestle tape is moulded or woven nylon and the process is not stated, so both lists are empty by the rule against inferring a process. Possible merge target with the mushroom-cap card (same wide-head-on-narrow-stem family, different stiffness regime), flagged rather than merged so the curator chooses.
