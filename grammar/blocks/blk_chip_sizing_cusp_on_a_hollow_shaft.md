---
id: blk_chip_sizing_cusp_on_a_hollow_shaft
name: Chip-sizing cusp on a hollow shaft
organism: Xylotrechus quadripes (coffee wood stem-borer beetle, larva)
structure: A larval mandible ending in a highly sharp cusp, with zinc-enhanced cuticle
  hardness at the tip, softer intermediate and base regions, and a hollow internal
  cross-section beginning some way behind the tip. The larva lives and tunnels inside
  hardwood throughout its feeding phase.
function: Bores and tunnels through wood while dodging predators, and the removed
  material must be swallowed. The cusp initiates fractures in the wood and the mandible
  shape generates small chips sized for digestion.
mechanism: Finite-element modelling on differential tip-to-base material properties
  puts the highest stresses at the cusp and a sharp drop at the start of the hollow
  section, so the hollow architecture reduces bending stress at the mandible base
  without giving up structural integrity. A fracture-mechanics scaling model then
  shows that the tool's shape, not just its force, sets the chip size, so one geometry
  controls both the cut and the fragment size that follows.
bio_scale_mm:
- 0.3
- 2.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cusp_tip_radius
  min: 150
  max: 800
  unit: um
  note: printable floor for a stress-concentrating cusp; sharper than a flat blade
    edge and tougher than a knife
- name: hollow_section_start
  min: 0.2
  max: 0.5
  unit: fraction of length
  note: where the hollow core begins behind the tip; the FEM shows the stress relief
    starts there
- name: wall_thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: two to three perimeters at 0.4 mm nozzle, giving the stiffness that a solid
    bar of the same mass cannot
- name: target_chip_size
  min: 0.3
  max: 3.0
  unit: mm
  note: larval chips are sized for gut passage; for a gripper, size them so a bristle
    pad or vacuum can carry them away instead of smearing
- name: cusp_included_angle
  min: 15
  max: 45
  unit: deg
  note: printable range for a fracture-initiating cusp; narrower initiates easier
    but chips
- name: tip_to_base_hardness_ratio
  min: 2
  max: 8
  unit: x
  note: direction from the differential-material FEM; magnitude not reported in the
    fetched abstract
references:
- doi: 10.1101/568089
  arxiv: null
  title: Mechanics of wood boring by beetle mandibles
  year: 2019
  resolved: true
- doi: 10.26180/4264553
  arxiv: null
  title: Do mandibles matter? Towards explaining the economy of mandible functional
    morphology in 'chewing' herbivores using the spiny leaf insect, Extatosoma tiaratum,
    as an exemplar.
  year: 2016
  resolved: true
tags:
- scrape
- clean
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'Best fit of the batch to the scraping brief: breaking a cured deposit into
  controlled flakes that a pad or a vacuum can then remove, instead of polishing it
  around the surface. The hollow shaft is the free lunch - honeycomb or thin-wall-with-perimeters
  printing gives the same bending stiffness at a fraction of the mass, which matters
  on a long-reach fingertip. bio_scale_mm inferred from larval size, no dimension
  in the fetched abstract. The Extatosoma thesis is cited only for the argument that
  mouthpart shape is chosen for the fragment size the gut can handle (its abstract
  reports digestibility and gut data, not mechanics), so drop it if the curator wants
  mechanics-only references; it is a Figshare DOI. The journal version of the beetle
  work (10.1016/j.jmbbm.2020.104027, ''Cutting mechanics of wood by beetle larval
  mandibles'') came back on this query with an empty abstract, so per the rules it
  is not cited anywhere.'
provenance:
  query: insect mandible cutting edge wear
  seed: s076
  source: openalex
  worker: s076
  batch: 1
---

# Chip-sizing cusp on a hollow shaft

Organism: Xylotrechus quadripes (coffee wood stem-borer beetle, larva).

Structure. A larval mandible ending in a highly sharp cusp, with zinc-enhanced cuticle hardness at the tip, softer intermediate and base regions, and a hollow internal cross-section beginning some way behind the tip. The larva lives and tunnels inside hardwood throughout its feeding phase.

Function. Bores and tunnels through wood while dodging predators, and the removed material must be swallowed. The cusp initiates fractures in the wood and the mandible shape generates small chips sized for digestion.

Mechanism. Finite-element modelling on differential tip-to-base material properties puts the highest stresses at the cusp and a sharp drop at the start of the hollow section, so the hollow architecture reduces bending stress at the mandible base without giving up structural integrity. A fracture-mechanics scaling model then shows that the tool's shape, not just its force, sets the chip size, so one geometry controls both the cut and the fragment size that follows.

Scale: organism 0.3 to 2 mm; proposed brick 15 to 40 mm.

References:
- Mechanics of wood boring by beetle mandibles (2019), doi:10.1101/568089
- Do mandibles matter? Towards explaining the economy of mandible functional morphology in 'chewing' herbivores using the spiny leaf insect, Extatosoma tiaratum, as an exemplar. (2016), doi:10.26180/4264553

Notes. Best fit of the batch to the scraping brief: breaking a cured deposit into controlled flakes that a pad or a vacuum can then remove, instead of polishing it around the surface. The hollow shaft is the free lunch - honeycomb or thin-wall-with-perimeters printing gives the same bending stiffness at a fraction of the mass, which matters on a long-reach fingertip. bio_scale_mm inferred from larval size, no dimension in the fetched abstract. The Extatosoma thesis is cited only for the argument that mouthpart shape is chosen for the fragment size the gut can handle (its abstract reports digestibility and gut data, not mechanics), so drop it if the curator wants mechanics-only references; it is a Figshare DOI. The journal version of the beetle work (10.1016/j.jmbbm.2020.104027, 'Cutting mechanics of wood by beetle larval mandibles') came back on this query with an empty abstract, so per the rules it is not cited anywhere.
