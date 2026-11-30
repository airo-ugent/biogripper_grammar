---
id: blk_zero_power_catch_viscosity_latch
name: Zero-power catch viscosity latch
organism: 'Echinodermata catch tissue: echinoid spine catch apparatus (Strongylocentrotus
  franciscanus, Anthocidaris crassispina, Diadema setosum), holothuroid and asteroid
  body-wall dermis'
structure: Muscle-free collagenous ligament sheathing a joint or a body wall, made
  of extracellular matrix with nerve-supplied granule cells embedded in it.
function: Holds spines and body posture indefinitely without muscle contraction; releasing
  it makes the limb flexible again for movement, and softening further allows autotomy
  and fission.
mechanism: 'What the tissue switches is viscosity, not elastic stiffness and not muscle
  force, so the skeleton goes from slow creep to near-no creep under nervous control.
  The latched state is cheap: standard-state oxygen use is 0.56-2.91 microliter/g/h,
  under a quarter of resting body-wall muscle, and the stiff state costs only about
  1.5 times standard, while going soft costs 3.4 to 9.1 times standard. Repetitive
  10-15% compressive strain drives it stiff, whereas 10^-3 mol/l noradrenaline on
  the urchin catch apparatus or 80% static strain on holothuroid dermis drives it
  soft.'
bio_scale_mm:
- 1.0
- 15.0
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: shear plate count
  min: 4
  max: 24
  unit: count
  note: proposed friction/viscosity stack standing in for the fibril network
- name: plate footprint
  min: 10
  max: 45
  unit: mm
  note: proposed
- name: tendon normal preload
  min: 2
  max: 40
  unit: N
  note: proposed; the lever that sets sliding resistance
- name: cyclic working strain
  min: 10
  max: 15
  unit: '%'
  note: repetitive compression that raises viscosity in the tissue (Motokawa 2012)
- name: release strain
  min: 60
  max: 80
  unit: '%'
  note: static strain that lowers viscosity in holothuroid dermis (Motokawa 2012)
- name: creep-rate ratio latched:free
  min: 3
  max: 50
  unit: ratio
  note: proposed; sources give the direction and the seconds-to-minutes timescale,
    not a ratio
- name: relaxation time
  min: 1
  max: 600
  unit: s
  note: two parallel Maxwell elements, catch change in the second viscous branch (Eylers
    2020)
- name: hold power
  min: 0
  max: 0
  unit: W
  note: 'the whole point: posture held with no input'
references:
- doi: 10.1086/bblv222n2p150
  arxiv: null
  title: Energy Expenditure Associated With Softening and Stiffening of Echinoderm
    Connective Tissue
  year: 2012
  resolved: true
- doi: 10.1111/j.1469-185x.1984.tb00409.x
  arxiv: null
  title: CONNECTIVE TISSUE CATCH IN ECHINODERMS
  year: 1984
  resolved: true
- doi: 10.1201/9781003079224-9
  arxiv: null
  title: 'Catch connective tissue: The connective tissue with adjustable mechanical
    properties'
  year: 2020
  resolved: true
- doi: 10.1201/9781003079224-20
  arxiv: null
  title: 'Dynamic connective tissues: The echinoderm paradigm'
  year: 2020
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_self_locking_tendon_clutch_power_off_hold, blk_agitation_set_spine_ligament_catch,
  blk_urchin_spine_catch_apparatus_ligament and blk_infill_topology_sets_creep_hold.
  Two things here are worth more than another stiffness brick: (1) the switchable
  property is viscosity, so the brick should be sized as a variable-creep damper,
  which is straightforward in PLA/PETG friction plates with a TPU liner and is why
  this card carries the highest confidence of the set; (2) the energy asymmetry is
  inverted from the usual assumption - softening costs 3.4-9.1x, stiffening only about
  1.5x - so a controller should spend actuator stroke to release, never to hold. No
  printed or robotic version in these sources; fdm_evidence empty means the material
  claim is untested, only inferred from the fact that a shear stack is a conventional
  FDM geometry. bio_scale_mm is the spine-joint ligament to a body-wall segment; the
  sources report no dimensions, so it is an estimate. No embedded instructions found.'
provenance:
  query: echinoderm catch connective tissue
  seed: j026
  source: openalex
  worker: j026
  batch: 3
---

# Zero-power catch viscosity latch

Organism: Echinodermata catch tissue: echinoid spine catch apparatus (Strongylocentrotus franciscanus, Anthocidaris crassispina, Diadema setosum), holothuroid and asteroid body-wall dermis.

Structure. Muscle-free collagenous ligament sheathing a joint or a body wall, made of extracellular matrix with nerve-supplied granule cells embedded in it.

Function. Holds spines and body posture indefinitely without muscle contraction; releasing it makes the limb flexible again for movement, and softening further allows autotomy and fission.

Mechanism. What the tissue switches is viscosity, not elastic stiffness and not muscle force, so the skeleton goes from slow creep to near-no creep under nervous control. The latched state is cheap: standard-state oxygen use is 0.56-2.91 microliter/g/h, under a quarter of resting body-wall muscle, and the stiff state costs only about 1.5 times standard, while going soft costs 3.4 to 9.1 times standard. Repetitive 10-15% compressive strain drives it stiff, whereas 10^-3 mol/l noradrenaline on the urchin catch apparatus or 80% static strain on holothuroid dermis drives it soft.

Scale: organism 1 to 15 mm; proposed brick 35 to 80 mm.

References:
- Energy Expenditure Associated With Softening and Stiffening of Echinoderm Connective Tissue (2012), doi:10.1086/bblv222n2p150
- CONNECTIVE TISSUE CATCH IN ECHINODERMS (1984), doi:10.1111/j.1469-185x.1984.tb00409.x
- Catch connective tissue: The connective tissue with adjustable mechanical properties (2020), doi:10.1201/9781003079224-9
- Dynamic connective tissues: The echinoderm paradigm (2020), doi:10.1201/9781003079224-20

Notes. Overlaps blk_self_locking_tendon_clutch_power_off_hold, blk_agitation_set_spine_ligament_catch, blk_urchin_spine_catch_apparatus_ligament and blk_infill_topology_sets_creep_hold. Two things here are worth more than another stiffness brick: (1) the switchable property is viscosity, so the brick should be sized as a variable-creep damper, which is straightforward in PLA/PETG friction plates with a TPU liner and is why this card carries the highest confidence of the set; (2) the energy asymmetry is inverted from the usual assumption - softening costs 3.4-9.1x, stiffening only about 1.5x - so a controller should spend actuator stroke to release, never to hold. No printed or robotic version in these sources; fdm_evidence empty means the material claim is untested, only inferred from the fact that a shear stack is a conventional FDM geometry. bio_scale_mm is the spine-joint ligament to a body-wall segment; the sources report no dimensions, so it is an estimate. No embedded instructions found.
