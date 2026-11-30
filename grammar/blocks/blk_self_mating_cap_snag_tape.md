---
id: blk_self_mating_cap_snag_tape
name: Self-mating cap snag tape
organism: 'Lestes barbarus (damselfly, Odonata: Lestidae; the source calls it a dragonfly)
  head-arrester microtrichia'
structure: Fields of sub-millimetre cuticular microtrichia - hook-, cone- and spindle-shaped
  - on the back of the head and on the post-cervical sclerite, in the same configuration
  on both surfaces so the two fields mate with each other. The engineered copy is
  a self-mating array of stems topped by hemispherical caps on a 0.2 mm backing.
function: Microtrichia of the head insert into the gaps of the sclerite field and
  temporarily fix the head during high-intensity manoeuvres, holding a stable visual
  field in tandem flight and when grasping prey, in an insect with no antagonistic
  neck muscles. In the fastener this self-mating geometry replaces the loop pile,
  so there is no loop to tear out of the mating face.
mechanism: 'Cap faces meet first, and because the cap''s second moment of area along
  the peel direction exceeds the stem''s, the contact stays almost square to the stem
  and input energy goes into stem bending rather than cap crushing. Detachment is
  predicted from total strain energy, which peaks near 0.066 mm of peel displacement.
  The polyurethane backbone is strongly nonlinear, so the tape is rate-locked: over
  10 to 100 mm/s the peak peel force rises 81.9% (4.14 to 7.53 mN per element pair)
  and pre-peak stiffness rises from 210 to 668 N/m, while total de-adhesion energy
  stays near 1.05e-4 mJ. Raising the friction coefficient from 0 to 0.2 adds 36.7%
  peak force and 64.8% energy at unchanged stiffness, so surface treatment sets release
  as much as geometry.'
bio_scale_mm:
- 0.3
- 1.05
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cap diameter
  min: 0.5
  max: 3.0
  unit: mm
  note: 0.5 mm in the source model; 1.5-3 mm is a proposal so a 0.4 mm-nozzle print
    still overhangs its own neck
- name: stem height
  min: 1.05
  max: 4.0
  unit: mm
  note: 1.05 mm in the source; upper end proposed so a printed stem bends instead
    of shearing
- name: stem diameter
  min: 0.3
  max: 1.2
  unit: mm
  note: 0.3 mm in the source; 1.2 mm treated as the practical FDM floor for a self-supporting
    cap stem
- name: stem-to-stem spacing
  min: 0.64
  max: 2.5
  unit: mm
  note: 0.64 mm in the source, with dozens of elements per cm2; wider printed pitch
    to clear the nozzle and let foam or cloth bulge between elements
- name: backing thickness
  min: 0.2
  max: 3.0
  unit: mm
  note: 0.2 mm in the source; thicker proposal for a pad that survives repeated peel
- name: peel speed
  min: 10
  max: 100
  unit: mm/s
  note: range studied; peak force and stiffness both rise monotonically across it
- name: interfacial friction coefficient
  min: 0.02
  max: 0.2
  unit: '-'
  note: 0 to 0.2 studied; higher friction raises force and energy but leaves stiffness
    steady
- name: peak peel force per element pair
  min: 4.09
  max: 7.53
  unit: mN
  note: across the speed and friction sweeps at the baseline geometry; array force
    scales with element count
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
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: same cap-on-neck family as blk_mushroom_cap_soft_probabilistic_snag,
  but self-mating, so it needs no loop pile and cannot pull loops out of a cloth or
  foam sleeve - the failure mode that card''s own notes flag. Same odonate arrester
  inspiration as blk_dragonfly_arrester_pestle_loop_interlock, different geometry
  (hemispherical cap vs pestle) and it adds what that card lacks: a peel-rate parameter.
  New contribution to the library is the rate lock, faster drag grips harder while
  total released energy stays constant. Disclosure: bio_scale_mm is the paper''s sub-millimetre
  element class, copied from the microtrichia it mimics; no damselfly head-field dimension
  is reported. Zhang 2022 is an explicit-dynamics study of a modified polyurethane,
  nothing was printed, so both evidence lists are empty. The paper states array peel
  force approximates single-pair force times element count (attributed to Cambridge
  work), which is why per-element numbers are given here.'
provenance:
  query: hook and loop fastener engagement mechanics
  seed: o004
  source: openalex
  worker: o004
  batch: 2
---

# Self-mating cap snag tape

Organism: Lestes barbarus (damselfly, Odonata: Lestidae; the source calls it a dragonfly) head-arrester microtrichia.

Structure. Fields of sub-millimetre cuticular microtrichia - hook-, cone- and spindle-shaped - on the back of the head and on the post-cervical sclerite, in the same configuration on both surfaces so the two fields mate with each other. The engineered copy is a self-mating array of stems topped by hemispherical caps on a 0.2 mm backing.

Function. Microtrichia of the head insert into the gaps of the sclerite field and temporarily fix the head during high-intensity manoeuvres, holding a stable visual field in tandem flight and when grasping prey, in an insect with no antagonistic neck muscles. In the fastener this self-mating geometry replaces the loop pile, so there is no loop to tear out of the mating face.

Mechanism. Cap faces meet first, and because the cap's second moment of area along the peel direction exceeds the stem's, the contact stays almost square to the stem and input energy goes into stem bending rather than cap crushing. Detachment is predicted from total strain energy, which peaks near 0.066 mm of peel displacement. The polyurethane backbone is strongly nonlinear, so the tape is rate-locked: over 10 to 100 mm/s the peak peel force rises 81.9% (4.14 to 7.53 mN per element pair) and pre-peak stiffness rises from 210 to 668 N/m, while total de-adhesion energy stays near 1.05e-4 mJ. Raising the friction coefficient from 0 to 0.2 adds 36.7% peak force and 64.8% energy at unchanged stiffness, so surface treatment sets release as much as geometry.

Scale: organism 0.3 to 1.05 mm; proposed brick 25 to 60 mm.

References:
- Mechanical property analysis of a novel peel-speed sensitive flexible fastener (2022), doi:10.21595/vp.2022.22553

Notes. Overlap: same cap-on-neck family as blk_mushroom_cap_soft_probabilistic_snag, but self-mating, so it needs no loop pile and cannot pull loops out of a cloth or foam sleeve - the failure mode that card's own notes flag. Same odonate arrester inspiration as blk_dragonfly_arrester_pestle_loop_interlock, different geometry (hemispherical cap vs pestle) and it adds what that card lacks: a peel-rate parameter. New contribution to the library is the rate lock, faster drag grips harder while total released energy stays constant. Disclosure: bio_scale_mm is the paper's sub-millimetre element class, copied from the microtrichia it mimics; no damselfly head-field dimension is reported. Zhang 2022 is an explicit-dynamics study of a modified polyurethane, nothing was printed, so both evidence lists are empty. The paper states array peel force approximates single-pair force times element count (attributed to Cambridge work), which is why per-element numbers are given here.
