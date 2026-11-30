---
id: blk_leaf_cutter_ant_fine_wedge_cutting_edge
name: Leaf-cutter ant fine wedge cutting edge
organism: Atta vollenweideri and Atta cephalotes (leaf-cutter ants), worker mandibular
  cutting edge
structure: 'The distal blade of a polymorphic worker mandible: a thin cuticular wedge
  whose edge is a narrow keel of sclerotised, zinc-bearing cuticle. Across the whole
  worker size range the shape barely changes, so the edge reduces to two lengths -
  the cutting-edge radius and the wedge angle of the two flanks at that keel.'
function: The ant anchors with one mandible and draws the other through the leaf lamina
  like a knife; in the assays it cuts thin polymer sheets. Required cutting force
  decides what fraction of a worker's maximum bite force a cut costs, which is why
  small workers with low absolute bite force suffer most from a blunted edge.
mechanism: 'Cutting is fracture: force is bounded below by sheet thickness times the
  critical surface energy per unit crack area, and a blunt tool adds a second term
  that grows with edge radius and a characteristic contact stress. When edge radius
  is small relative to the material length scale the tool is ''ideally sharp'' and
  force depends only on the substrate, independent of tool size and shape; wear thickens
  the radius, the second term takes over, and force rises by a factor of two between
  pristine and worn mandibles and up to fivefold above the physical minimum. Measured
  force was independent of mandible size, so edge radius, not tool scale, is the design
  knob, and a 30 degree / 1.5 mm deep starter wedge is what removes the cut-initiation
  force peak.'
bio_scale_mm:
- 0.5
- 2.5
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: edge_radius_mm
  min: 0.15
  max: 0.4
  unit: mm
  note: 'PROPOSED, not source-reported: floor for a 0.4 mm nozzle in PETG/PLA. The
    2025 paper measured cutting-edge radius and wedge angle on FIB-milled SEM cross-sections
    (n=8 callow, n=6 forager, n=1 scalpel) but the values fall beyond the 20 k characters
    of full text available to me.'
- name: wedge_angle_deg
  min: 20
  max: 30
  unit: deg
  note: 30 deg is the wedge cut into every PDMS sheet to facilitate cut initiation
    (Puffel 2023). Ant flank angles were measured but not in the readable text; keep
    the printed included angle under 90 deg so the tip still enters an inside corner.
- name: start_notch_depth_mm
  min: 1.0
  max: 1.5
  unit: mm
  note: Source starter wedge was ~1.5 mm deep at 30 deg; printed counterpart is a
    relief nick at the tip corner so a wipe does not have to initiate its own cut.
- name: substrate_thickness_mm
  min: 0.2
  max: 0.42
  unit: mm
  note: PDMS pseudoleaves averaged 210+/-10 um (4:1) and 420+/-15 um (10:1); four
    types spanned thin-stiff-brittle to thick-compliant-tough. Cutting force is proportional
    to thickness and toughness in the sharp regime.
- name: cut_length_mm
  min: 2.0
  max: 2.0
  unit: mm
  note: Steady-state force was averaged across 2 mm of cutting travel; a second pass
    through the same kerf separated spacing force (sheet bending + sidewall friction)
    from fracture force.
- name: wear_force_penalty_x
  min: 2.0
  max: 5.0
  unit: x
  note: 'Measured penalty for a worn vs pristine edge: factor of two (Puffel 2023),
    up to fivefold above the physical minimum (Walthaus 2025). This is the brick''s
    wear-indicator target.'
- name: edge_band_length_mm
  min: 6
  max: 25
  unit: mm
  note: PROPOSED; matches the existing tip_nail_scoop nail_width_mm 6..25 so the wedge
    drops into the same fingertip footprint.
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
- clean
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: restates the wedge family of tip_nail_scoop (nail-backed slanted
  peeling lip, wedge_deg 10..45, edge_mm 0.8..2) but adds what that brick lacks -
  a measured wear law: force is set by edge radius, not tool size, and blunting costs
  2x (up to 5x above the minimum). Useful measured values: total cutting forces 19-172
  mN; worker body mass 1.8-46.4 mg (Puffel) and 1.9-55.5 mg callows / 2.3-54.8 mg
  foragers (Walthaus); peak bite force scales as m^0.90 vs isometric m^0.67, so a
  40 mg forager bites ~800 mN and a 2 mg worker ~50 mN; wear index W = (dT2 + a dT1)/2
  from the two distal teeth; fibre-optic displacement sensor, 2.5 mm linear range,
  81.4 Hz, drift ~0.01 mN/s (6 mN/min), <5% of the smallest force; bending beam 0.35
  x 10.4 mm, 28.7 mm free length, calibrated 10-245 mN, linear below 150 mN (quadratic
  fit used above); free cutting region 1.5 x 8 mm. PRINT SCALE: 12-35 mm chosen to
  match the tip family (existing tip_nail_scoop length_mm 12..30) and stretch it because
  an inside-corner wedge needs a shoulder behind the keel. BIO SCALE: mandible length
  is NOT reported numerically by either source; 0.5-2.5 mm is inferred from the 2
  mm figure scale bar spanning mandibles of 2.1-42.1 mg workers. FDM EVIDENCE: none
  - the sources only 3D printed rig parts (a PLA tube lid with holes too small for
  workers, and a mount of unstated process holding the PDMS sheet), not a mandible,
  so nothing goes in the evidence lists. The peer-reviewed rstb paper is also posted
  as bioRxiv 10.1101/2023.05.10.540164 (seen in the fetched text). Residual risk for
  the brick: a 0.4 mm-nozzle edge radius is far above the biological one, so a printed
  wedge will sit in the geometry-dominated regime of eq. 1.3 - that is a reason to
  make the edge a thin replaceable PETG strip, not a reason the mechanism fails.'
provenance:
  query: insect mandible cutting edge wear
  seed: k020
  source: openalex
  worker: k020
  batch: 4
---

# Leaf-cutter ant fine wedge cutting edge

Organism: Atta vollenweideri and Atta cephalotes (leaf-cutter ants), worker mandibular cutting edge.

Structure. The distal blade of a polymorphic worker mandible: a thin cuticular wedge whose edge is a narrow keel of sclerotised, zinc-bearing cuticle. Across the whole worker size range the shape barely changes, so the edge reduces to two lengths - the cutting-edge radius and the wedge angle of the two flanks at that keel.

Function. The ant anchors with one mandible and draws the other through the leaf lamina like a knife; in the assays it cuts thin polymer sheets. Required cutting force decides what fraction of a worker's maximum bite force a cut costs, which is why small workers with low absolute bite force suffer most from a blunted edge.

Mechanism. Cutting is fracture: force is bounded below by sheet thickness times the critical surface energy per unit crack area, and a blunt tool adds a second term that grows with edge radius and a characteristic contact stress. When edge radius is small relative to the material length scale the tool is 'ideally sharp' and force depends only on the substrate, independent of tool size and shape; wear thickens the radius, the second term takes over, and force rises by a factor of two between pristine and worn mandibles and up to fivefold above the physical minimum. Measured force was independent of mandible size, so edge radius, not tool scale, is the design knob, and a 30 degree / 1.5 mm deep starter wedge is what removes the cut-initiation force peak.

Scale: organism 0.5 to 2.5 mm; proposed brick 12 to 35 mm.

References:
- Biomechanics of cutting: sharpness, wear sensitivity and the scaling of cutting forces in leaf-cutter ant mandibles (2023), doi:10.1098/rstb.2022.0547
- Biomechanical components of the plant-insect herbivore arms race: a model test in leaf-cutter ants (2025), doi:10.1098/rsif.2025.0091

Notes. OVERLAP: restates the wedge family of tip_nail_scoop (nail-backed slanted peeling lip, wedge_deg 10..45, edge_mm 0.8..2) but adds what that brick lacks - a measured wear law: force is set by edge radius, not tool size, and blunting costs 2x (up to 5x above the minimum). Useful measured values: total cutting forces 19-172 mN; worker body mass 1.8-46.4 mg (Puffel) and 1.9-55.5 mg callows / 2.3-54.8 mg foragers (Walthaus); peak bite force scales as m^0.90 vs isometric m^0.67, so a 40 mg forager bites ~800 mN and a 2 mg worker ~50 mN; wear index W = (dT2 + a dT1)/2 from the two distal teeth; fibre-optic displacement sensor, 2.5 mm linear range, 81.4 Hz, drift ~0.01 mN/s (6 mN/min), <5% of the smallest force; bending beam 0.35 x 10.4 mm, 28.7 mm free length, calibrated 10-245 mN, linear below 150 mN (quadratic fit used above); free cutting region 1.5 x 8 mm. PRINT SCALE: 12-35 mm chosen to match the tip family (existing tip_nail_scoop length_mm 12..30) and stretch it because an inside-corner wedge needs a shoulder behind the keel. BIO SCALE: mandible length is NOT reported numerically by either source; 0.5-2.5 mm is inferred from the 2 mm figure scale bar spanning mandibles of 2.1-42.1 mg workers. FDM EVIDENCE: none - the sources only 3D printed rig parts (a PLA tube lid with holes too small for workers, and a mount of unstated process holding the PDMS sheet), not a mandible, so nothing goes in the evidence lists. The peer-reviewed rstb paper is also posted as bioRxiv 10.1101/2023.05.10.540164 (seen in the fetched text). Residual risk for the brick: a 0.4 mm-nozzle edge radius is far above the biological one, so a printed wedge will sit in the geometry-dominated regime of eq. 1.3 - that is a reason to make the edge a thin replaceable PETG strip, not a reason the mechanism fails.
