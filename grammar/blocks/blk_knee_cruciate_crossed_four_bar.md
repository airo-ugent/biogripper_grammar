---
id: blk_knee_cruciate_crossed_four_bar
name: Knee cruciate ligaments as a crossed four-bar
organism: 'Homo sapiens (human), knee (tibio-femoral joint): anterior and posterior
  cruciate ligaments with the femur and the tibia; the 1993 and 1998 titles extend
  the cruciate four-bar to knee joints in general (mammalian knee joint types), which
  I have not read'
structure: The anterior and posterior cruciate ligaments run between the femur and
  the tibia inside the joint and cross each other. Their four attachment points, two
  on the femur and two on the tibia, together with the two ligaments form a closed
  four-bar loop whose two ligament links cross (a crossed four-bar). The femoral condyles
  roll and glide on the tibial plateau under the ligaments.
function: 'Guides flexion and extension of the knee in the sagittal plane: the ligaments
  set the path of the flexion axis and, with the articular surfaces, the combined
  rolling and gliding of the femur on the tibia, while each ligament stays at about
  constant length.'
mechanism: O'Connor 1989 (abstract) models the two cruciates as inextensible fibres
  that, with femur and tibia, form a crossed four-bar linkage. The instant centre
  of rotation lies at the intersection of the cruciates and moves relative to each
  bone as the knee flexes. Articular surfaces shaped so that both ligaments keep constant
  length agree closely with the natural surfaces, and the predicted contact-point
  movement agrees with cadaver measurements. The ligaments carry tension only; compression
  goes through the condylar contact. For a compliant joint the analogue is two crossing
  members fixed between two bodies, each holding the distance between its ends, so
  that rotation happens about a centre near the crossing; in a printed cross-axis
  flexural pivot the blades also carry compression and bending, which the ligaments
  do not.
bio_scale_mm:
- 25.0
- 40.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: long_link_mm
  min: 10
  max: 40
  unit: mm
  note: 'proposed: length of the longer crossing member, the span of wrist_cross_flexure
    blade_len_mm; no ligament length read in the sources'
- name: link_length_ratio
  min: 1.0
  max: 1.3
  unit: ratio
  note: 'proposed: longer over shorter crossing member; the cruciates differ in length
    (abstract does not give numbers); 1.0 is the equal-blade pivot'
- name: crossing_frac
  min: 0.3
  max: 0.7
  unit: fraction of link length
  note: 'proposed: where the members cross along their length; 0.5 is the midpoint
    crossing of a symmetric flexural pivot'
- name: crossing_angle_deg
  min: 30
  max: 120
  unit: deg
  note: 'proposed: angle between the two members at the crossing'
- name: femoral_span_mm
  min: 5
  max: 30
  unit: mm
  note: 'proposed: distance between the two attachment points on one body (femur side)'
- name: tibial_span_mm
  min: 5
  max: 30
  unit: mm
  note: 'proposed: distance between the two attachment points on the other body (tibia
    side)'
references:
- doi: 10.1243/pime_proc_1989_203_043_01
  arxiv: null
  title: The Geometry of the Knee in the Sagittal Plane
  year: 1989
  resolved: true
- doi: 10.1006/jtbi.1993.1051
  arxiv: null
  title: The Angles of Femoral and Tibial Axes with Respect to the Cruciate Ligament
    Four-bar System in the Knee Joint
  year: 1993
  resolved: true
- doi: 10.1006/jtbi.1998.0719
  arxiv: null
  title: The Derivation of Knee Joint Types from the Geometry of the Cruciate Ligament
    Four-bar System
  year: 1998
  resolved: true
tags:
- conform
- lock
confidence: 0.6
status: merged
restricted: false
notes: 'Written by the brick-curator (Claude Opus 5.5) on 2026-11-14 from the proposal
  in docs/decisions/2026-11-14-bio-source-audit.md (step 3, my own search), placed
  in batch 5 so that scout verify covers it. What was read: 10.1243/pime_proc_1989_203_043_01,
  abstract only (OpenAlex record; full text paywalled). 10.1006/jtbi.1993.1051 and
  10.1006/jtbi.1998.0719, title and Crossref record only (no abstract in OpenAlex,
  Semantic Scholar or Crossref; the open-access route gave a repository landing page).
  Every mechanism statement above comes from the 1989 abstract; the two later papers
  support only that the cruciates are treated as a four-bar system, which is in their
  titles. bio_scale_mm 25 to 40 is my estimate of human cruciate ligament length,
  not from these sources. Every parameter is proposed for a printed compliant joint;
  none is a measured knee value. No printed or robotic build is in these sources,
  so both evidence lists are empty; criterion 1 for a brick would rest on the existing
  wrist_cross_flexure coupon. Limits of the analogy: ligaments are tension-only and
  need condylar contact; the knee is one axis with rolling and gliding, and has no
  two-axis counterpart; the cruciates are unequal and do not cross at their midpoints.
  Overlaps: blk_cruciate_crossed_four_bar_finger_joint (same topology, cites a cruciate-mimic
  actuator but no biology paper), blk_cross_ligament_rolling_contact_finger (crossed
  ligament strings on rolling contact, brick rolling_contact) and the brick wrist_cross_flexure.
  Searches: OpenAlex and Crossref, queries on the knee sagittal-plane geometry and
  the cruciate four-bar. No embedded instructions were found in the fetched records.'
provenance:
  query: cruciate ligaments four-bar linkage knee
  seed: x01
  source: openalex
  worker: opus-curator
  agent: brick-curator
  batch: 5
---

# Knee cruciate ligaments as a crossed four-bar

Organism: Homo sapiens (human), knee (tibio-femoral joint): anterior and posterior cruciate ligaments with the femur and the tibia; the 1993 and 1998 titles extend the cruciate four-bar to knee joints in general (mammalian knee joint types), which I have not read.

Structure. The anterior and posterior cruciate ligaments run between the femur and the tibia inside the joint and cross each other. Their four attachment points, two on the femur and two on the tibia, together with the two ligaments form a closed four-bar loop whose two ligament links cross (a crossed four-bar). The femoral condyles roll and glide on the tibial plateau under the ligaments.

Function. Guides flexion and extension of the knee in the sagittal plane: the ligaments set the path of the flexion axis and, with the articular surfaces, the combined rolling and gliding of the femur on the tibia, while each ligament stays at about constant length.

Mechanism. O'Connor 1989 (abstract) models the two cruciates as inextensible fibres that, with femur and tibia, form a crossed four-bar linkage. The instant centre of rotation lies at the intersection of the cruciates and moves relative to each bone as the knee flexes. Articular surfaces shaped so that both ligaments keep constant length agree closely with the natural surfaces, and the predicted contact-point movement agrees with cadaver measurements. The ligaments carry tension only; compression goes through the condylar contact. For a compliant joint the analogue is two crossing members fixed between two bodies, each holding the distance between its ends, so that rotation happens about a centre near the crossing; in a printed cross-axis flexural pivot the blades also carry compression and bending, which the ligaments do not.

Scale: organism 25 to 40 mm; proposed brick 10 to 40 mm.

References:
- The Geometry of the Knee in the Sagittal Plane (1989), doi:10.1243/pime_proc_1989_203_043_01
- The Angles of Femoral and Tibial Axes with Respect to the Cruciate Ligament Four-bar System in the Knee Joint (1993), doi:10.1006/jtbi.1993.1051
- The Derivation of Knee Joint Types from the Geometry of the Cruciate Ligament Four-bar System (1998), doi:10.1006/jtbi.1998.0719

Notes. Written by the brick-curator (Claude Opus 5.5) on 2026-11-14 from the proposal in docs/decisions/2026-11-14-bio-source-audit.md (step 3, my own search), placed in batch 5 so that scout verify covers it. What was read: 10.1243/pime_proc_1989_203_043_01, abstract only (OpenAlex record; full text paywalled). 10.1006/jtbi.1993.1051 and 10.1006/jtbi.1998.0719, title and Crossref record only (no abstract in OpenAlex, Semantic Scholar or Crossref; the open-access route gave a repository landing page). Every mechanism statement above comes from the 1989 abstract; the two later papers support only that the cruciates are treated as a four-bar system, which is in their titles. bio_scale_mm 25 to 40 is my estimate of human cruciate ligament length, not from these sources. Every parameter is proposed for a printed compliant joint; none is a measured knee value. No printed or robotic build is in these sources, so both evidence lists are empty; criterion 1 for a brick would rest on the existing wrist_cross_flexure coupon. Limits of the analogy: ligaments are tension-only and need condylar contact; the knee is one axis with rolling and gliding, and has no two-axis counterpart; the cruciates are unequal and do not cross at their midpoints. Overlaps: blk_cruciate_crossed_four_bar_finger_joint (same topology, cites a cruciate-mimic actuator but no biology paper), blk_cross_ligament_rolling_contact_finger (crossed ligament strings on rolling contact, brick rolling_contact) and the brick wrist_cross_flexure. Searches: OpenAlex and Crossref, queries on the knee sagittal-plane geometry and the cruciate four-bar. No embedded instructions were found in the fetched records.
