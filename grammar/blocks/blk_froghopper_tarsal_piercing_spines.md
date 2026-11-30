---
id: blk_froghopper_tarsal_piercing_spines
name: Froghopper tarsal piercing spines
organism: Cercopoidea (froghoppers, spittlebugs); sharp spines at the ends of the
  hind tibia and tarsus, the only contact during jump launch
structure: A small number of stout sharply pointed cuticular spines project from the
  hind tibia and tarsus and are the sole feet against the plant during the acceleration
  phase of a jump.
function: It lets the insect launch from smooth waxy plant surfaces without slipping,
  at accelerations far above what friction alone could hold.
mechanism: The spine tips indent and plastically deform the substrate; on ivy leaves
  they perforate the cuticle and the epidermal cell walls, and the wounds were visible
  after jumping by methylene-blue staining and SEM. Attachment is penetration plus
  mechanical interlock with a yielding surface, not suction, capillarity or van der
  Waals contact. The authors propose this as a widespread strategy and an explicit
  inspiration for robotic grippers.
bio_scale_mm:
- 0.3
- 2.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: printed spine height
  min: 1.0
  max: 2.5
  unit: mm
  note: proposed; the abstract gives no dimensions
- name: printed spine tip radius
  min: 0.2
  max: 0.5
  unit: mm
  note: proposed; roughly the FDM floor for a point that still penetrates
- name: tip included angle
  min: 20
  max: 45
  unit: deg
  note: proposed conical point; penetration force rises steeply with angle
- name: spine spacing
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; wide enough that each point yields the target on its own
- name: penetration depth into target
  min: 0.1
  max: 0.5
  unit: mm
  note: biological case is a perforated plant cuticle, tens of microns
- name: backing pad thickness behind spines
  min: 2.0
  max: 6.0
  unit: mm
  note: proposed TPU backing so the array conforms before points load
- name: pad curvature radius
  min: 10.0
  max: 40.0
  unit: mm
  note: proposed for curved and concave cleaning surfaces
references:
- doi: 10.1073/pnas.1814183116
  arxiv: null
  title: Froghoppers jump from smooth plant surfaces by piercing them with sharp spines
  year: 2019
  resolved: true
tags:
- adhere
- lock
- capture
- scrape
confidence: 0.5
status: verified
restricted: false
notes: 'New to the library: no existing brick covers traction by plastically penetrating
  a compliant substrate. It is the yield-and-penetration sibling of blk_hinged_microspine_array_in_soft_pad
  and blk_ground_beetle_tarsal_spine_array, which rely on dry friction or hinged asperities,
  so this sits in a different grip regime that will damage what it holds. Only the
  abstract was available; it names no species, so the taxon is given at superfamily
  level from the title, and bio_scale_mm is an order-of-magnitude estimate for a several-millimetre
  insect, not a reported measurement. Risk: a TPU point of 0.2-0.5 mm tip radius blunts,
  so the brick likely needs PETG or PLA points set into a TPU pad. No print evidence
  in the hit. No embedded instructions in the fetched text.'
provenance:
  query: caterpillar proleg crochets gripping
  seed: b005
  source: openalex
  worker: b005
  batch: 3
---

# Froghopper tarsal piercing spines

Organism: Cercopoidea (froghoppers, spittlebugs); sharp spines at the ends of the hind tibia and tarsus, the only contact during jump launch.

Structure. A small number of stout sharply pointed cuticular spines project from the hind tibia and tarsus and are the sole feet against the plant during the acceleration phase of a jump.

Function. It lets the insect launch from smooth waxy plant surfaces without slipping, at accelerations far above what friction alone could hold.

Mechanism. The spine tips indent and plastically deform the substrate; on ivy leaves they perforate the cuticle and the epidermal cell walls, and the wounds were visible after jumping by methylene-blue staining and SEM. Attachment is penetration plus mechanical interlock with a yielding surface, not suction, capillarity or van der Waals contact. The authors propose this as a widespread strategy and an explicit inspiration for robotic grippers.

Scale: organism 0.3 to 2 mm; proposed brick 15 to 30 mm.

References:
- Froghoppers jump from smooth plant surfaces by piercing them with sharp spines (2019), doi:10.1073/pnas.1814183116

Notes. New to the library: no existing brick covers traction by plastically penetrating a compliant substrate. It is the yield-and-penetration sibling of blk_hinged_microspine_array_in_soft_pad and blk_ground_beetle_tarsal_spine_array, which rely on dry friction or hinged asperities, so this sits in a different grip regime that will damage what it holds. Only the abstract was available; it names no species, so the taxon is given at superfamily level from the title, and bio_scale_mm is an order-of-magnitude estimate for a several-millimetre insect, not a reported measurement. Risk: a TPU point of 0.2-0.5 mm tip radius blunts, so the brick likely needs PETG or PLA points set into a TPU pad. No print evidence in the hit. No embedded instructions in the fetched text.
