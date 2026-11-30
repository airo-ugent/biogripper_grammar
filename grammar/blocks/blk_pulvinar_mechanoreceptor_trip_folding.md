---
id: blk_pulvinar_mechanoreceptor_trip_folding
name: Pulvinar mechanoreceptor trip folding the leaf
organism: Mimosa pudica L. tertiary pulvinus (Fabaceae), receptor and motor cells
structure: Visnovitz et al. describe excitable mechanoreceptor cells on the tertiary
  pulvini, joined by plasmodesmata to the pulvinar motor cells, with a double-vacuole
  system in both cell types. Gardiner's anatomy of pulvini had already shown open
  cytoplasmic continuity between neighbouring cells in Mimosa, Robinia and Phaseolus.
function: 'It senses mechanical contact on the leaf and converts it into receptor
  potentials that drive the motor cells, so a local touch makes the leaf fold elsewhere:
  a defensive whole-organ response rather than a local one.'
mechanism: A local stimulus launches an action potential that passes cell to cell
  through the open channels and triggers ion and water flux in the motor cells downstream,
  so the fluid change is actuated at a distance by the stimulus itself with no pump
  at the joint. The brick analogue is a trip chamber that collapses under local contact
  and, through a connected fluid or air line, dumps the pressure holding the next
  segment erect, so one touch folds a chain of segments in sequence. Reset is by re-pressurising
  from the base.
bio_scale_mm:
- 0.3
- 3.0
print_scale_mm:
- 30.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- other
parameters:
- name: trip chamber face area
  min: 20
  max: 400
  unit: mm^2
  note: proposed; source gives no threshold or size
- name: trip pressure
  min: 3
  max: 60
  unit: kPa
  note: proposed
- name: signal line bore
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed analogue of the open inter-cellular channels
- name: segments per chain
  min: 2
  max: 6
  unit: count
  note: proposed
- name: propagation delay per segment
  min: 0.2
  max: 3.0
  unit: s
  note: proposed; plant folds a leaf over seconds
- name: reset pressure
  min: 10
  max: 150
  unit: kPa
  note: proposed
references:
- doi: 10.56617/tl.4559
  arxiv: null
  title: Mechanoreceptor cells on the tertiary pulvinus of Mimosa pudica L.
  year: 2005
  resolved: true
- doi: 10.1242/jcs.s2-22.88.365
  arxiv: null
  title: Note on Open Communication between the Cells in the Pulvinus of Mimosa pudica
  year: 1882
  resolved: true
tags:
- lock
- conform
- wrap
confidence: 0.3
status: verified
restricted: false
notes: 'Weakest transfer in the set and the reason for the low confidence: the plant
  signal is electrical with unstated thresholds and no full text was available for
  this seed, so a printed version needs a fluidic or pneumatic trip valve, not a receptor
  cell. Overlap: blk_tendril_apical_touch_sensitivity is a graded touch gradient (Passiflora)
  rather than a trigger; the release-a-hold logic echoes blk_bird_tendon_lock and
  blk_brittle_star_lock. Candidate uses: fold the wiping pad away when it hits an
  obstacle, or one-touch release of all segments to eject a cloth. bio_scale_mm estimated.'
provenance:
  query: Mimosa pudica pulvinus
  seed: b019
  source: crossref
  worker: b019
  batch: 3
---

# Pulvinar mechanoreceptor trip folding the leaf

Organism: Mimosa pudica L. tertiary pulvinus (Fabaceae), receptor and motor cells.

Structure. Visnovitz et al. describe excitable mechanoreceptor cells on the tertiary pulvini, joined by plasmodesmata to the pulvinar motor cells, with a double-vacuole system in both cell types. Gardiner's anatomy of pulvini had already shown open cytoplasmic continuity between neighbouring cells in Mimosa, Robinia and Phaseolus.

Function. It senses mechanical contact on the leaf and converts it into receptor potentials that drive the motor cells, so a local touch makes the leaf fold elsewhere: a defensive whole-organ response rather than a local one.

Mechanism. A local stimulus launches an action potential that passes cell to cell through the open channels and triggers ion and water flux in the motor cells downstream, so the fluid change is actuated at a distance by the stimulus itself with no pump at the joint. The brick analogue is a trip chamber that collapses under local contact and, through a connected fluid or air line, dumps the pressure holding the next segment erect, so one touch folds a chain of segments in sequence. Reset is by re-pressurising from the base.

Scale: organism 0.3 to 3 mm; proposed brick 30 to 100 mm.

References:
- Mechanoreceptor cells on the tertiary pulvinus of Mimosa pudica L. (2005), doi:10.56617/tl.4559
- Note on Open Communication between the Cells in the Pulvinus of Mimosa pudica (1882), doi:10.1242/jcs.s2-22.88.365

Notes. Weakest transfer in the set and the reason for the low confidence: the plant signal is electrical with unstated thresholds and no full text was available for this seed, so a printed version needs a fluidic or pneumatic trip valve, not a receptor cell. Overlap: blk_tendril_apical_touch_sensitivity is a graded touch gradient (Passiflora) rather than a trigger; the release-a-hold logic echoes blk_bird_tendon_lock and blk_brittle_star_lock. Candidate uses: fold the wiping pad away when it hits an obstacle, or one-touch release of all segments to eject a cloth. bio_scale_mm estimated.
