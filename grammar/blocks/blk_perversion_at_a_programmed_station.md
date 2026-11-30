---
id: blk_perversion_at_a_programmed_station
name: Perversion at a programmed station
organism: Cucumis sativus (cucumber) and Luffa cylindrica (towel gourd) tendrils
structure: A coiled tendril is one filament carrying two helices of opposite handedness
  joined over a short transition zone, the perversion, so the spring works while both
  ends stay fixed. Its wall has a hierarchy of chirality running from the tilt of
  cellulose fibrils in the cell wall up to the whole organ.
function: 'Gives a wind-resistant, energy-storing tether between where the tendril
  started and where it holds: it lengthens and recovers, buffers shocks as it straightens,
  and keeps its spring function after the tissue dies.'
mechanism: 'A helical angle of the cellulose fibrils at subcellular level induces
  an intrinsic torsion, which sets the filament''s chiral growth; after contact, differential
  contraction across the section adds an intrinsic curvature, and because the two
  ends cannot rotate freely the length splits into two opposite-handed helices with
  a perversion between them. Photogrammetry of cucumber tendrils returns curvature
  and torsion distributions along the axis by least-squares fitting of a space curve
  to point-cloud data, and finite-element analysis on a Riemannian manifold reproduces
  the helix from that internal-curvature field alone - so the perversion sits where
  the sign of the internal curvature changes. For a brick: program two rest-curvature
  fields of opposite sign along one strip (flip the toolpath/pre-stretch direction
  at a chosen station) and the strip self-coils into two opposite-handed turns about
  that joint; note that Passiflora tendril springs act as real coil springs but with
  a low spring index and a high pitch angle, so bending and torsion load together,
  and that the dried, dead state changes modulus, helix diameter and number of windings
  yet still dissipates energy at high break force.'
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 10.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: perversion station along the strip
  min: 5
  max: 50
  unit: '% of length'
  note: place it where the programmed internal curvature changes sign; near mid-length
    for the symmetric tendril
- name: sign of the rest curvature in the two halves
  min: -1
  max: 1
  unit: '-'
  note: opposite signs on the two sides of the station; the sign of the fibril/toolpath
    helix angle picks the handedness of each half
- name: helix radius
  min: 2
  max: 8
  unit: mm
  note: Meder 2022's self-coiled strips reached a 5 mm coil
- name: pitch angle
  min: 20
  max: 70
  unit: deg
  note: tendril springs have a high pitch angle against typical metal coil springs,
    which complicates the loading
- name: spring index (mean coil diameter / wire diameter)
  min: 1
  max: 4
  unit: '-'
  note: low index, so the coil takes combined bending and torsion rather than pure
    torsion - the design target for a printed tether
- name: number of turns
  min: 2
  max: 10
  unit: '-'
  note: rises with strip length, independent of pre-stretch at the tested 5 x 120
    mm
- name: fibril or toolpath helix angle
  min: 0
  max: 90
  unit: deg
  note: in the chirality-transfer model this angle at subcellular level is what generates
    the intrinsic torsion
references:
- doi: 10.1299/jsmemm.2021.os1007
  arxiv: null
  title: 'Mechanics of cucumber tendril:'
  year: 2021
  resolved: true
- doi: 10.1038/srep03102
  arxiv: null
  title: Hierarchical chirality transfer in the growth of Towel Gourd tendrils
  year: 2013
  resolved: true
- doi: 10.1016/j.actbio.2024.10.002
  arxiv: null
  title: 'Natural coil springs: Biomechanics and morphology of the coiled tendrils
    of the climbing passion flower Passiflora discophora'
  year: 2024
  resolved: true
- doi: 10.1109/lra.2022.3153713
  arxiv: null
  title: A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its
    Material Arrangement
  year: 2022
  resolved: true
tags:
- wrap
- conform
- stiffen
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps two existing cards directly: blk_tendril_coil_spring_with_perversion
  (Passiflora discophora, the perversion geometry, almost certainly the 2024 Acta
  Biomaterialia paper) and blk_tendril_chirality_transfer_twisted (Luffa and cucumber,
  almost certainly the 2013 Scientific Reports paper). It is kept because it contributes
  things neither name covers: the perversion-placement design procedure (station the
  sign flip of the programmed internal curvature, verified by curvature and torsion
  distributions measured from point clouds), the low-spring-index / high-pitch-angle
  comparison against technical coil springs, and the observation that a coil which
  changes modulus, diameter and turn count between two states (fresh versus dead tissue)
  stays functional - i.e. a printed coil that is heat-set or post-cured into a second
  stiffness state still works as a tether. Doubt and disclosure: the text_file for
  this seed (hits/b014/02.txt) turned out to be only the J-STAGE landing page for
  the conference abstract, with no figures or numeric results, so the cucumber contribution
  is method and claim, not measurement. Neither the perversion nor a coil spring was
  printed in any source I read here, so both evidence lists are empty; print_scale_mm
  10-120 mm is scaled from Meder 2022''s printed tendril (5 mm coil, 120 mm long),
  which is a spring tether spanning roughly one finger segment rather than a fingertip.'
provenance:
  query: plant tendril coiling mechanics
  seed: b014
  source: openalex
  worker: b014
  batch: 3
---

# Perversion at a programmed station

Organism: Cucumis sativus (cucumber) and Luffa cylindrica (towel gourd) tendrils.

Structure. A coiled tendril is one filament carrying two helices of opposite handedness joined over a short transition zone, the perversion, so the spring works while both ends stay fixed. Its wall has a hierarchy of chirality running from the tilt of cellulose fibrils in the cell wall up to the whole organ.

Function. Gives a wind-resistant, energy-storing tether between where the tendril started and where it holds: it lengthens and recovers, buffers shocks as it straightens, and keeps its spring function after the tissue dies.

Mechanism. A helical angle of the cellulose fibrils at subcellular level induces an intrinsic torsion, which sets the filament's chiral growth; after contact, differential contraction across the section adds an intrinsic curvature, and because the two ends cannot rotate freely the length splits into two opposite-handed helices with a perversion between them. Photogrammetry of cucumber tendrils returns curvature and torsion distributions along the axis by least-squares fitting of a space curve to point-cloud data, and finite-element analysis on a Riemannian manifold reproduces the helix from that internal-curvature field alone - so the perversion sits where the sign of the internal curvature changes. For a brick: program two rest-curvature fields of opposite sign along one strip (flip the toolpath/pre-stretch direction at a chosen station) and the strip self-coils into two opposite-handed turns about that joint; note that Passiflora tendril springs act as real coil springs but with a low spring index and a high pitch angle, so bending and torsion load together, and that the dried, dead state changes modulus, helix diameter and number of windings yet still dissipates energy at high break force.

Scale: organism 1 to 10 mm; proposed brick 10 to 120 mm.

References:
- Mechanics of cucumber tendril: (2021), doi:10.1299/jsmemm.2021.os1007
- Hierarchical chirality transfer in the growth of Towel Gourd tendrils (2013), doi:10.1038/srep03102
- Natural coil springs: Biomechanics and morphology of the coiled tendrils of the climbing passion flower Passiflora discophora (2024), doi:10.1016/j.actbio.2024.10.002
- A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its Material Arrangement (2022), doi:10.1109/lra.2022.3153713

Notes. Overlaps two existing cards directly: blk_tendril_coil_spring_with_perversion (Passiflora discophora, the perversion geometry, almost certainly the 2024 Acta Biomaterialia paper) and blk_tendril_chirality_transfer_twisted (Luffa and cucumber, almost certainly the 2013 Scientific Reports paper). It is kept because it contributes things neither name covers: the perversion-placement design procedure (station the sign flip of the programmed internal curvature, verified by curvature and torsion distributions measured from point clouds), the low-spring-index / high-pitch-angle comparison against technical coil springs, and the observation that a coil which changes modulus, diameter and turn count between two states (fresh versus dead tissue) stays functional - i.e. a printed coil that is heat-set or post-cured into a second stiffness state still works as a tether. Doubt and disclosure: the text_file for this seed (hits/b014/02.txt) turned out to be only the J-STAGE landing page for the conference abstract, with no figures or numeric results, so the cucumber contribution is method and claim, not measurement. Neither the perversion nor a coil spring was printed in any source I read here, so both evidence lists are empty; print_scale_mm 10-120 mm is scaled from Meder 2022's printed tendril (5 mm coil, 120 mm long), which is a spring tether spanning roughly one finger segment rather than a fingertip.
