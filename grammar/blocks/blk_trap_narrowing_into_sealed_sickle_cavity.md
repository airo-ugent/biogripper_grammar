---
id: blk_trap_narrowing_into_sealed_sickle_cavity
name: Trap narrowing into sealed sickle cavity
organism: Aldrovanda vesiculosa (waterwheel plant)
structure: 'The same two-lobed trap after it has shut: a motile zone beside the midrib
  keeps changing volume, the lobes press further together and the trap narrows into
  the so-called sickle-shaped cavity, a stomach-like enclosure around the prey. Virtual
  3D histology by CT gives the trap shape and volume at successive narrowing stages.'
function: 'Turns a fast closing grip into a sustained sealed hold: narrowing increases
  contact around the captured item, expels the water between the lobes and keeps small
  or slippery prey inside long enough to digest. The same motile zone also drives
  reopening, so the cycle is repeatable.'
mechanism: Two displacement stages on one bending spine - a fast stage releasing the
  pre-tension of the midrib, then a slower turgor-driven bend in the motile zone that
  shrinks the enclosed volume and pulls the rims together. Because the load path is
  stable rather than bistable, stage two is a continuous, reversible travel that tightens
  around whatever is inside instead of slamming to a hard stop. Above a stronger stimulus
  the plant goes to the narrowing stage on its own, which is how the 2018 set-up separated
  closure from narrowing.
bio_scale_mm:
- 3.0
- 5.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- tendon
- passive
parameters:
- name: jaw span in open state
  min: 40
  max: 90
  unit: mm
  note: printed; same organ as card 1, 3-5 mm in the plant
- name: stage-1 closure time
  min: 10
  max: 100
  unit: ms
  note: 'biological: 10-20 ms in the 2020 study, 20-100 ms in the 2018 kinematics;
    a printed pneumatic or tendon version will be an order of magnitude slower'
- name: stage-2 narrowing travel
  min: null
  max: null
  unit: mm
  note: not dimensioned in the sources - the 2020 CT study reports trap volume at
    several narrowing stages without giving a linear travel; propose 20-40% of stage-1
    travel in the template
- name: enclosed volume reduction in stage 2
  min: 20
  max: 60
  unit: '%'
  note: proposed for the template; the sources give the effect qualitatively, the
    ratio itself is not in the fetched text
- name: motile band width along the midrib
  min: 15
  max: 40
  unit: '% of lobe length'
  note: printed share given to the volume-changing band; the plant's counterpart is
    the three-layered central zone next to the one-layered flexible margin
- name: rim overlap in narrowed state
  min: 1
  max: 5
  unit: mm
  note: printed; needed to hold fluid and a soft object inside the closed pocket
- name: wall durometer for the narrowing band
  min: 60
  max: 95
  unit: Shore A equivalent
  note: not from the sources; chosen so stage 2 deflects several mm under a few N
    while the midrib stays stiff (see the 3:1 stiffness ratio in card 1)
references:
- doi: 10.1093/aob/mcaa135
  arxiv: null
  title: Functional-morphological analyses of the delicate snap-traps of the aquatic
    carnivorous waterwheel plant (Aldrovanda vesiculosa) with 2D and 3D imaging techniques
  year: 2020
  resolved: true
- doi: 10.1098/rspb.2018.0012
  arxiv: null
  title: How the carnivorous waterwheel plant (Aldrovanda vesiculosa) snaps
  year: 2018
  resolved: true
- doi: 10.1038/s41598-019-54857-w
  arxiv: null
  title: Prey capture analyses in the carnivorous aquatic waterwheel plant (Aldrovanda
    vesiculosa L., Droseraceae)
  year: 2019
  resolved: true
tags:
- capture
- wrap
- lock
- conform
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: closest to blk_anemone_sphincter_volume_trap_lock, which also cinches
  a second stage to trap an object in a sealed volume - but that one is a sphincter
  ring, this is an asymmetric two-stage bending of the same spine, and it is reversible
  by re-pressurising rather than by muscle tone. Also adjacent to blk_liquid_redistribution_bistable_grasp
  and blk_inverting-everting_hydrostat_enclosing_grip. Value for the gripper: the
  stage that tightens around a limp object instead of simply adding normal force,
  which is how a cloth or sponge edge could be swaddled without being squeezed out,
  and the fluid-expulsion behaviour maps directly onto a wet pad. Print scale follows
  card 1 because it is the same organ at the same stage. Only two of the ten hits
  describe narrowing (Westermeier 2020 abstract, and the 2018 electrical-triggering
  note that higher potential ''enforces narrowing movement''), and neither gives a
  narrowing displacement or force, so this card is thinner on numbers than card 1.'
provenance:
  query: Aldrovanda snap trap
  seed: b016
  source: openalex
  worker: b016
  batch: 3
---

# Trap narrowing into sealed sickle cavity

Organism: Aldrovanda vesiculosa (waterwheel plant).

Structure. The same two-lobed trap after it has shut: a motile zone beside the midrib keeps changing volume, the lobes press further together and the trap narrows into the so-called sickle-shaped cavity, a stomach-like enclosure around the prey. Virtual 3D histology by CT gives the trap shape and volume at successive narrowing stages.

Function. Turns a fast closing grip into a sustained sealed hold: narrowing increases contact around the captured item, expels the water between the lobes and keeps small or slippery prey inside long enough to digest. The same motile zone also drives reopening, so the cycle is repeatable.

Mechanism. Two displacement stages on one bending spine - a fast stage releasing the pre-tension of the midrib, then a slower turgor-driven bend in the motile zone that shrinks the enclosed volume and pulls the rims together. Because the load path is stable rather than bistable, stage two is a continuous, reversible travel that tightens around whatever is inside instead of slamming to a hard stop. Above a stronger stimulus the plant goes to the narrowing stage on its own, which is how the 2018 set-up separated closure from narrowing.

Scale: organism 3 to 5 mm; proposed brick 40 to 90 mm.

References:
- Functional-morphological analyses of the delicate snap-traps of the aquatic carnivorous waterwheel plant (Aldrovanda vesiculosa) with 2D and 3D imaging techniques (2020), doi:10.1093/aob/mcaa135
- How the carnivorous waterwheel plant (Aldrovanda vesiculosa) snaps (2018), doi:10.1098/rspb.2018.0012
- Prey capture analyses in the carnivorous aquatic waterwheel plant (Aldrovanda vesiculosa L., Droseraceae) (2019), doi:10.1038/s41598-019-54857-w

Notes. Overlap: closest to blk_anemone_sphincter_volume_trap_lock, which also cinches a second stage to trap an object in a sealed volume - but that one is a sphincter ring, this is an asymmetric two-stage bending of the same spine, and it is reversible by re-pressurising rather than by muscle tone. Also adjacent to blk_liquid_redistribution_bistable_grasp and blk_inverting-everting_hydrostat_enclosing_grip. Value for the gripper: the stage that tightens around a limp object instead of simply adding normal force, which is how a cloth or sponge edge could be swaddled without being squeezed out, and the fluid-expulsion behaviour maps directly onto a wet pad. Print scale follows card 1 because it is the same organ at the same stage. Only two of the ten hits describe narrowing (Westermeier 2020 abstract, and the 2018 electrical-triggering note that higher potential 'enforces narrowing movement'), and neither gives a narrowing displacement or force, so this card is thinner on numbers than card 1.
