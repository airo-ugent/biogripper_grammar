---
id: blk_recut_segmented_sleeve_steering_past
name: Recut segmented sleeve steering past obstacles
organism: Vermetidae (Vermetus triquetrus, V. granulatus, Serpulorbis arenaria)
structure: 'An upright calcareous feeding tube that the animal remoulds during its
  life: it first cuts away a portion of the existing shell wall with its radula on
  the side it means to turn toward, then deposits new tube segments in short lengths
  set at different angles until the desired direction is reached, leaving scars made
  of a succession of lamellae.'
function: It holds the aperture, and the mucous net the animal spreads from it, in
  better flow and clear of obstacles such as spring algal growth, so the snail competes
  for a volume of water it does not itself occupy. Field and lab work showed the deflecting
  tube is built in the presence of an obstacle, not in response to hydrodynamic conditions.
mechanism: Direction is changed by piecewise deflection - one trim plus one short
  angled segment per step - so the tip can be re-aimed repeatedly without rebuilding
  the sleeve, and the bend is distributed over many small angles instead of one kink.
  Each added segment keeps the bore continuous through the turn, which is what makes
  a re-steerable reach channel possible at all. A printed version is a stack of ring
  segments with angled bonding faces and a nock or break plane at the trim site, clipped
  to a finger or wrist to route a cleaning tip around an obstruction.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: deflection angle per segment
  min: 2
  max: 20
  unit: deg
  note: Source says short segments at different angles, no number; range is my printed
    knob.
- name: segment length
  min: 6
  max: 20
  unit: mm
  note: Printed knob; short relative to the bend radius, as in the described segments.
- name: sleeve bore
  min: 8
  max: 25
  unit: mm
  note: 'Printed: must pass a finger segment or a tool shaft.'
- name: wall thickness
  min: 1
  max: 3
  unit: mm
  note: Thin-walled shell, as described; also the printed minimum for a PETG ring.
- name: trim depth fraction of wall
  min: 0.2
  max: 0.5
  unit: ratio
  note: The animal cuts off part of the wall before turning; printed as a nock, my
    knob.
- name: number of segments to a re-aim
  min: 2
  max: 10
  unit: count
  note: Printed knob; the source reports segmented re-modelling without counting segments.
references:
- doi: 10.1111/j.1502-3931.1999.tb00579.x
  arxiv: null
  title: Functional morphology of vermetid feeding-tubes
  year: 1999
  resolved: true
tags:
- reach
- clean
- capture
- conform
confidence: 0.35
status: parked
restricted: false
notes: 'Abstract only; the weakest quantified card in this set and the least biological-fidelity
  one. Overlap: blk_circumnutation_by_one_sided_growth already owns steering a growing
  appendage clear of obstacles, and blk_peristaltic_dual-anchor_segment_chain, blk_hyper-yoshimura_self-packed_deployable_segment
  and the wrist/taper bricks own segmented re-aimable structures. The distinct part
  is re-settable steering by trimming the existing structure and adding small-angle
  segments while keeping the bore continuous, which reads as a printed sleeve of rings
  with angled joints and a nock for corner and gap reach. bio_scale_mm [10, 100] is
  explicitly NOT reported by the source - the abstract gives no measurement - so it
  is an assumption about the tube habit and should be replaced if a sized vermetid
  study is found. print_scale_mm chosen as a reach sleeve that fits a cobot finger
  with a bore large enough to pass a tool. Confidence 0.35 because no functional measurement,
  angle or stiffness is reported anywhere in the text available to me.'
provenance:
  query: radula functional morphology feeding gastropod
  seed: z009
  source: openalex
  worker: z009
  batch: 2
---

# Recut segmented sleeve steering past obstacles

Organism: Vermetidae (Vermetus triquetrus, V. granulatus, Serpulorbis arenaria).

Structure. An upright calcareous feeding tube that the animal remoulds during its life: it first cuts away a portion of the existing shell wall with its radula on the side it means to turn toward, then deposits new tube segments in short lengths set at different angles until the desired direction is reached, leaving scars made of a succession of lamellae.

Function. It holds the aperture, and the mucous net the animal spreads from it, in better flow and clear of obstacles such as spring algal growth, so the snail competes for a volume of water it does not itself occupy. Field and lab work showed the deflecting tube is built in the presence of an obstacle, not in response to hydrodynamic conditions.

Mechanism. Direction is changed by piecewise deflection - one trim plus one short angled segment per step - so the tip can be re-aimed repeatedly without rebuilding the sleeve, and the bend is distributed over many small angles instead of one kink. Each added segment keeps the bore continuous through the turn, which is what makes a re-steerable reach channel possible at all. A printed version is a stack of ring segments with angled bonding faces and a nock or break plane at the trim site, clipped to a finger or wrist to route a cleaning tip around an obstruction.

Scale: organism 10 to 100 mm; proposed brick 30 to 90 mm.

References:
- Functional morphology of vermetid feeding-tubes (1999), doi:10.1111/j.1502-3931.1999.tb00579.x

Notes. Abstract only; the weakest quantified card in this set and the least biological-fidelity one. Overlap: blk_circumnutation_by_one_sided_growth already owns steering a growing appendage clear of obstacles, and blk_peristaltic_dual-anchor_segment_chain, blk_hyper-yoshimura_self-packed_deployable_segment and the wrist/taper bricks own segmented re-aimable structures. The distinct part is re-settable steering by trimming the existing structure and adding small-angle segments while keeping the bore continuous, which reads as a printed sleeve of rings with angled joints and a nock for corner and gap reach. bio_scale_mm [10, 100] is explicitly NOT reported by the source - the abstract gives no measurement - so it is an assumption about the tube habit and should be replaced if a sized vermetid study is found. print_scale_mm chosen as a reach sleeve that fits a cobot finger with a bore large enough to pass a tool. Confidence 0.35 because no functional measurement, angle or stiffness is reported anywhere in the text available to me.
