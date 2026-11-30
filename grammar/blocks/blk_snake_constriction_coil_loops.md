---
id: blk_snake_constriction_coil_loops
name: Snake constriction coil loops
organism: Serpentes (gopher snake Pituophis melanoleucus, kingsnake Lampropeltis getula,
  pythons)
structure: A slender, heavily muscled trunk that the snake winds with lateral bends
  of the anterior body into stacked loops around its prey. A loop may fully encircle
  the prey, partially encircle it, or lie across it as a non-encircling pinion.
function: Immobilises and kills prey by squeezing it in body loops, and lets a kingsnake
  subdue snake prey larger than itself. The coil is held as a posture while the animal
  bites and re-tensions when the prey moves.
mechanism: Tightening is done by winding or pressing extra loops so the coil diameter
  shrinks, not by squeezing one fixed loop shut. Measured pressures on small-mammal
  prey are 6.1-30.9 kPa (about half to more than twice a mouse's systolic pressure)
  and peak pressure rises with snake body diameter; kingsnakes reach higher pressure
  than ratsnakes at similar muscle cross-sectional area, which the authors attribute
  to their consistent, distinctive coil posture. Muscle activity and pressure are
  intermittent and track prey movement while the posture is held, and the trunk muscles
  sit on the descending limb of the length-tension curve at rest, so force rises as
  the coil shortens around the prey.
bio_scale_mm:
- 25.0
- 300.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: loop_contact_pressure_kPa
  min: 6.1
  max: 30.9
  unit: kPa
  note: pressures snakes exert on small-mammal prey (Moon 2000); use as the target
    wall pressure on a wrapped object
- name: wrap_fraction
  min: 0.4
  max: 1.0
  unit: fraction of target circumference
  note: 'the three recorded postures: pinion (<0.5), partial encircling, fully encircling
    (Moon 2000)'
- name: turn_count
  min: 1
  max: 4
  unit: loops
  note: stacked loops per coil; the sources describe winding the trunk into a coil
    but give no loop count, so this is a proposed span
- name: coil_diameter_mm
  min: 25
  max: 150
  unit: mm
  note: proposed print span (bottle to bowl); the sources give no loop diameter
- name: band_to_coil_diameter_ratio
  min: 0.05
  max: 0.25
  unit: null
  note: one snake loop is roughly one body diameter thick; proposed printed analogue
    so stacked loops do not bridge each other
- name: band_width_mm
  min: 5
  max: 25
  unit: mm
  note: proposed; wall pressure is force per area, so width sets the holding force
    at a given pressure
- name: retake_up_travel_mm
  min: 1
  max: 5
  unit: mm
  note: proposed slack-recovery stroke per re-tensioning burst, mimicking the coil
    tightening after prey movement
references:
- doi: 10.1017/s0952836900009109
  arxiv: null
  title: The mechanics and muscular control of constriction in gopher snakes (Pituophis
    melanoleucus) and a king snake (Lampropeltis getula)
  year: 2000
  resolved: true
- doi: 10.1242/jeb.127449
  arxiv: null
  title: 'The big squeeze: scaling of constriction pressure in two of the world''s
    largest snakes, Python reticulatus and P. molurus bivittatus'
  year: 2015
  resolved: true
- doi: 10.1242/jeb.147082
  arxiv: null
  title: 'The king of snakes: performance and morphology of intraguild predators (Lampropeltis)
    and their prey (Pantherophis)'
  year: 2017
  resolved: true
- doi: 10.1093/iob/obac040
  arxiv: null
  title: Corn Snakes Show Consistent Sarcomere Length Ranges Across Muscle Groups
    and Ontogeny
  year: 2022
  resolved: true
- doi: 10.1088/1748-3190/aab19c
  arxiv: null
  title: Design and analysis of coiled fiber reinforced soft pneumatic actuator
  year: 2018
  resolved: true
tags:
- wrap
- grasp
- lock
- conform
confidence: 0.78
status: verified
restricted: false
notes: 'New mechanism for the library: the existing snake brick (blk_snake_scale /
  pad_scales) is belly-scale anisotropic friction only, and log_spiral (SpiRobs) curls
  from one tip into a spiral, whereas this brick is a band wound into stacked loops
  that shrinks its diameter and presses all along the wrap. Mechanical argument for
  printing (criterion 1): a TPU 95A band 5-25 mm wide and 40-150 mm long, anchored
  at the palm and tensioned by a tendon routed to its tail, closes into a hoop whose
  wall pressure is tension/band-width divided by radius; that is ordinary belt-and-buckle
  mechanics, no exotic material. Caution taken from Singh 2018 (their string model
  of a coiled actuator): tension applied at one end is shed into peripheral contact
  along the turns, so a multi-turn wrap loses clamping force distally - route the
  tensioning line to more than one point or keep the wrap short. The descending-limb
  result (Jurestovsky 2022) is the biological reason a coil gets stronger as it tightens;
  the printed analogue is a tendon cam whose mechanical advantage grows with closure,
  or pre-stressed segments, and that is an abstraction, not a reproduction. Doubt:
  none of the four snake papers states an absolute loop or body diameter in the abstracts
  I had, so bio_scale_mm is inferred from the prey and body size ranges they discuss
  (mouse- to rabbit-sized prey, small colubrids to giant pythons) and is not a quoted
  measurement. No FDM or other print of a constriction-coil gripper appeared in this
  hit set. Moon''s 1998 Michigan thesis (Structural and functional integration of
  the snake axial system, cam-follower model of force exertion) is in the hits but
  has no DOI or arXiv id, so it cannot be listed as a reference here; it is the same
  content as Moon 2000. The intermittent re-tensioning behaviour is control, not geometry,
  but maps onto the tactile pad_pocket brick: detect slip or movement, then add one
  coil turn.'
provenance:
  query: snake constriction coiling force
  seed: s014
  source: openalex
  worker: s014
  batch: 1
---

# Snake constriction coil loops

Organism: Serpentes (gopher snake Pituophis melanoleucus, kingsnake Lampropeltis getula, pythons).

Structure. A slender, heavily muscled trunk that the snake winds with lateral bends of the anterior body into stacked loops around its prey. A loop may fully encircle the prey, partially encircle it, or lie across it as a non-encircling pinion.

Function. Immobilises and kills prey by squeezing it in body loops, and lets a kingsnake subdue snake prey larger than itself. The coil is held as a posture while the animal bites and re-tensions when the prey moves.

Mechanism. Tightening is done by winding or pressing extra loops so the coil diameter shrinks, not by squeezing one fixed loop shut. Measured pressures on small-mammal prey are 6.1-30.9 kPa (about half to more than twice a mouse's systolic pressure) and peak pressure rises with snake body diameter; kingsnakes reach higher pressure than ratsnakes at similar muscle cross-sectional area, which the authors attribute to their consistent, distinctive coil posture. Muscle activity and pressure are intermittent and track prey movement while the posture is held, and the trunk muscles sit on the descending limb of the length-tension curve at rest, so force rises as the coil shortens around the prey.

Scale: organism 25 to 300 mm; proposed brick 40 to 150 mm.

References:
- The mechanics and muscular control of constriction in gopher snakes (Pituophis melanoleucus) and a king snake (Lampropeltis getula) (2000), doi:10.1017/s0952836900009109
- The big squeeze: scaling of constriction pressure in two of the world's largest snakes, Python reticulatus and P. molurus bivittatus (2015), doi:10.1242/jeb.127449
- The king of snakes: performance and morphology of intraguild predators (Lampropeltis) and their prey (Pantherophis) (2017), doi:10.1242/jeb.147082
- Corn Snakes Show Consistent Sarcomere Length Ranges Across Muscle Groups and Ontogeny (2022), doi:10.1093/iob/obac040
- Design and analysis of coiled fiber reinforced soft pneumatic actuator (2018), doi:10.1088/1748-3190/aab19c

Notes. New mechanism for the library: the existing snake brick (blk_snake_scale / pad_scales) is belly-scale anisotropic friction only, and log_spiral (SpiRobs) curls from one tip into a spiral, whereas this brick is a band wound into stacked loops that shrinks its diameter and presses all along the wrap. Mechanical argument for printing (criterion 1): a TPU 95A band 5-25 mm wide and 40-150 mm long, anchored at the palm and tensioned by a tendon routed to its tail, closes into a hoop whose wall pressure is tension/band-width divided by radius; that is ordinary belt-and-buckle mechanics, no exotic material. Caution taken from Singh 2018 (their string model of a coiled actuator): tension applied at one end is shed into peripheral contact along the turns, so a multi-turn wrap loses clamping force distally - route the tensioning line to more than one point or keep the wrap short. The descending-limb result (Jurestovsky 2022) is the biological reason a coil gets stronger as it tightens; the printed analogue is a tendon cam whose mechanical advantage grows with closure, or pre-stressed segments, and that is an abstraction, not a reproduction. Doubt: none of the four snake papers states an absolute loop or body diameter in the abstracts I had, so bio_scale_mm is inferred from the prey and body size ranges they discuss (mouse- to rabbit-sized prey, small colubrids to giant pythons) and is not a quoted measurement. No FDM or other print of a constriction-coil gripper appeared in this hit set. Moon's 1998 Michigan thesis (Structural and functional integration of the snake axial system, cam-follower model of force exertion) is in the hits but has no DOI or arXiv id, so it cannot be listed as a reference here; it is the same content as Moon 2000. The intermittent re-tensioning behaviour is control, not geometry, but maps onto the tactile pad_pocket brick: detect slip or movement, then add one coil turn.
