---
id: blk_sharpness_limited_thin_sheet_cutting
name: Sharpness-limited thin-sheet cutting edge
organism: Atta cephalotes and Atta vollenweideri (leaf-cutter ants)
structure: One mandible is driven in as a static anchor while the second is drawn
  through the leaf lamina like a blade, so a single cut is a slice, not a crush; the
  working edge is a row of distal teeth whose keenness is measured as a cutting-edge
  radius and wedge angle on FIB-milled cross-sections. Wear is scored as the average
  length lost from the two most distal teeth against a pristine reference.
function: Cuts the semicircular fragments the colony carries back to its fungus garden.
  Cutting force came out independent of mandible size but about a factor two higher
  for worn than pristine mandibles, up to fivefold above the physical minimum in the
  model test - so sharpness, not size, sets the effort.
mechanism: Cutting creates new surface, so there is a lower-bound force set only by
  the substrate's thickness and fracture toughness; the model in terms of a characteristic
  mandible dimension versus a material length scale separates that term from a dissipation
  term that grows with the cutting-edge radius. A pristine edge sits far below the
  material length scale and is therefore 'ideally sharp', taking only the tissue's
  own energy; wear ploughs instead of fracturing, and the added cost hurts small workers
  most because their absolute bite force is lowest.
bio_scale_mm:
- 0.5
- 2.5
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cutting_edge_radius
  min: 150
  max: 800
  unit: um
  note: design target for a printable blade; the critical variable in both papers,
    whose ant values sit in figures the fetched text truncates
- name: wedge_angle
  min: 15
  max: 45
  unit: deg
  note: measured on mandible cross-sections alongside edge radius; no numeric value
    in the fetched text
- name: force_penalty_blunted_edge
  min: 2
  max: 5
  unit: x
  note: worn vs pristine cutting force (factor two in the scaling paper, fivefold
    above the minimum in the model test)
- name: substrate_thickness
  min: 200
  max: 420
  unit: um
  note: PDMS pseudoleaves used as standard leaf proxies (210 +/- 10 and 420 +/- 15
    um); force scales with thickness
- name: substrate_toughness_pair
  min: 4
  max: 10
  unit: base:curing-agent ratio
  note: Sylgard 184 mix ratios that gave brittle vs tough sheets at each thickness
    - the four-cell benchmark matrix
- name: cutting_force_measured
  min: 19
  max: 172
  unit: mN
  note: range the ant rig resolved; sets the force class a fingertip blade should
    reach with a cobot pushing it
- name: bite_force_available
  min: 50
  max: 800
  unit: mN
  note: for a 2 mg vs a 40 mg worker, scaling as mass to the 0.90, well above the
    isometric 0.67
- name: starter_nick_angle
  min: 25
  max: 35
  unit: deg
  note: a 30 deg, 1.5 mm nick was cut into each sheet to start the cut; the same trick
    scores a printed edge into cured grime
references:
- doi: 10.1098/rstb.2022.0547
  arxiv: null
  title: 'Biomechanics of cutting: sharpness, wear sensitivity and the scaling of
    cutting forces in leaf-cutter ant mandibles'
  year: 2023
  resolved: true
- doi: 10.1098/rsif.2025.0091
  arxiv: null
  title: 'Biomechanical components of the plant-insect herbivore arms race: a model
    test in leaf-cutter ants'
  year: 2025
  resolved: true
tags:
- scrape
- wipe
- clean
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Two practical gifts. First, because cutting force is size-independent, a small
  thin blade is not handicapped: the brick should be sized by reach and by the gap
  it must enter, not by force. Second, the papers hand over a wear assay: hold the
  printed edge at about 90 deg to a PDMS pseudoleaf of known thickness and mix ratio,
  run it 2 mm, and record steady-state force minus the spacing force of a second pass
  through the same kerf; the fracture component drifting upward is the edge radius
  growing, which is the metric for a replaceable scraping insert. bio_scale_mm inferred
  from the 2 mm scale bar in the preprint figure (body masses 1.8-46 mg), not stated
  numerically. The published paper was read through its bioRxiv preprint, DOI 10.1101/2023.05.10.540164;
  the hit''s Fig. 1 also documents a 3D-printed PLA tube lid, which is a fixture and
  so is not in the evidence lists.'
provenance:
  query: insect mandible cutting edge wear
  seed: s076
  source: openalex
  worker: s076
  batch: 1
---

# Sharpness-limited thin-sheet cutting edge

Organism: Atta cephalotes and Atta vollenweideri (leaf-cutter ants).

Structure. One mandible is driven in as a static anchor while the second is drawn through the leaf lamina like a blade, so a single cut is a slice, not a crush; the working edge is a row of distal teeth whose keenness is measured as a cutting-edge radius and wedge angle on FIB-milled cross-sections. Wear is scored as the average length lost from the two most distal teeth against a pristine reference.

Function. Cuts the semicircular fragments the colony carries back to its fungus garden. Cutting force came out independent of mandible size but about a factor two higher for worn than pristine mandibles, up to fivefold above the physical minimum in the model test - so sharpness, not size, sets the effort.

Mechanism. Cutting creates new surface, so there is a lower-bound force set only by the substrate's thickness and fracture toughness; the model in terms of a characteristic mandible dimension versus a material length scale separates that term from a dissipation term that grows with the cutting-edge radius. A pristine edge sits far below the material length scale and is therefore 'ideally sharp', taking only the tissue's own energy; wear ploughs instead of fracturing, and the added cost hurts small workers most because their absolute bite force is lowest.

Scale: organism 0.5 to 2.5 mm; proposed brick 20 to 50 mm.

References:
- Biomechanics of cutting: sharpness, wear sensitivity and the scaling of cutting forces in leaf-cutter ant mandibles (2023), doi:10.1098/rstb.2022.0547
- Biomechanical components of the plant-insect herbivore arms race: a model test in leaf-cutter ants (2025), doi:10.1098/rsif.2025.0091

Notes. Two practical gifts. First, because cutting force is size-independent, a small thin blade is not handicapped: the brick should be sized by reach and by the gap it must enter, not by force. Second, the papers hand over a wear assay: hold the printed edge at about 90 deg to a PDMS pseudoleaf of known thickness and mix ratio, run it 2 mm, and record steady-state force minus the spacing force of a second pass through the same kerf; the fracture component drifting upward is the edge radius growing, which is the metric for a replaceable scraping insert. bio_scale_mm inferred from the 2 mm scale bar in the preprint figure (body masses 1.8-46 mg), not stated numerically. The published paper was read through its bioRxiv preprint, DOI 10.1101/2023.05.10.540164; the hit's Fig. 1 also documents a 3D-printed PLA tube lid, which is a fixture and so is not in the evidence lists.
