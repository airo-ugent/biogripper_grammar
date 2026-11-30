---
id: blk_single_rotator_riding_the_lateral_flange
name: Single rotator riding the lateral flange
organism: Alouatta villosa (black howler), the animal of German's cross-section; dissections
  across prehensile-tailed platyrrhines
structure: German's dissections make M. caudalis lateralis the only muscle able to
  rotate the tail, and her cross-section of an Alouatta vertebra shows the extent
  over which it can be displaced dorsally and ventrally against the bone. The figure
  caption labels that muscle flexor caudae lateralis, a name the body text does not
  use.
function: One muscle-tendon unit turns the tail while its line of action shifts up
  and down the flank of the vertebra, so the same unit also assists lateral bending
  depending on where it sits.
mechanism: Roll torque depends on where the tendon bears on the lateral process, so
  moving its contact dorsally or ventrally changes the moment arm about the tail axis,
  and the bony flare is what stops the tendon sliding off under load. A printed link
  with a lateral flange carrying a groove or ramp along its edge lets one cable select
  twist or side-bend according to where it leaves the previous link, which buys a
  roll degree of freedom without a second actuator. German gives the geometry for
  one animal in one plane, from a dissection, and reports no angles, forces or ranges
  of motion.
bio_scale_mm:
- 4.0
- 40.0
print_scale_mm:
- 12.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: dorsoventral_ride_travel_fraction
  min: 0.0
  max: 1.0
  unit: ratio
  note: fraction of the flange edge the tendon can migrate over, dorsal face to ventral
    face; the source shows the extent in a figure without numbers, so the range is
    the full travel
- name: process_flare_edge_radius_mm
  min: 2
  max: 8
  unit: mm
  note: proposed; the rounded edge a 1 to 3 mm cord rides on
- name: ride_angle_from_axis_deg
  min: 0
  max: 120
  unit: deg
  note: proposed; sets how one tension splits between roll moment and lateral-bend
    moment
- name: flare_span_over_waist
  min: 1.2
  max: 2.5
  unit: ratio
  note: proposed; the source's lever statement is that proximal width reflects lateral
    development of the process
- name: link_length_mm
  min: 12
  max: 45
  unit: mm
  note: proposed
- name: tendon_anchor_bore_diameter_mm
  min: 1.6
  max: 4.0
  unit: mm
  note: proposed for cord or a printed eyelet
references:
- doi: 10.1002/ajpa.1330580414
  arxiv: null
  title: The Functional Morphology of Caudal Vertebrae in New World Monkeys
  year: 1982
  resolved: true
tags:
- grasp
- wrap
- reach
- conform
confidence: 0.55
status: parked
restricted: false
notes: 'Thin support: one dissection sentence plus one figure caption, and the caption''s
  muscle name disagrees with the body text, so the anatomy should be re-checked against
  Dor 1937 or Lemelin 1995 before promotion. The mode-selection reading (one cable,
  roll versus side-bend chosen by contact position on the flange) is mine; German
  only reports the extent of dorsal and ventral displacement. OVERLAP: heavy with
  the previous card and with batch-01 blk_flared_vertebral_wings_for_axial_twist,
  and it is the single-actuator cousin of blk_bifurcated_tendon_wrap_cascade and the
  `route` brick, so I expect the curator to fold it into the winged-segment family.
  bio_scale_mm [4, 40] is my estimate for one vertebra with its processes, not a source
  measurement; print_scale_mm [12, 60] = one to three flanged links, the smallest
  brick that shows cable travel along an edge. No print evidence in any source I read.'
provenance:
  query: The functional morphology of caudal vertebrae in New World monkeys
  seed: h01
  source: human
  worker: h01
  batch: 2
---

# Single rotator riding the lateral flange

Organism: Alouatta villosa (black howler), the animal of German's cross-section; dissections across prehensile-tailed platyrrhines.

Structure. German's dissections make M. caudalis lateralis the only muscle able to rotate the tail, and her cross-section of an Alouatta vertebra shows the extent over which it can be displaced dorsally and ventrally against the bone. The figure caption labels that muscle flexor caudae lateralis, a name the body text does not use.

Function. One muscle-tendon unit turns the tail while its line of action shifts up and down the flank of the vertebra, so the same unit also assists lateral bending depending on where it sits.

Mechanism. Roll torque depends on where the tendon bears on the lateral process, so moving its contact dorsally or ventrally changes the moment arm about the tail axis, and the bony flare is what stops the tendon sliding off under load. A printed link with a lateral flange carrying a groove or ramp along its edge lets one cable select twist or side-bend according to where it leaves the previous link, which buys a roll degree of freedom without a second actuator. German gives the geometry for one animal in one plane, from a dissection, and reports no angles, forces or ranges of motion.

Scale: organism 4 to 40 mm; proposed brick 12 to 60 mm.

References:
- The Functional Morphology of Caudal Vertebrae in New World Monkeys (1982), doi:10.1002/ajpa.1330580414

Notes. Thin support: one dissection sentence plus one figure caption, and the caption's muscle name disagrees with the body text, so the anatomy should be re-checked against Dor 1937 or Lemelin 1995 before promotion. The mode-selection reading (one cable, roll versus side-bend chosen by contact position on the flange) is mine; German only reports the extent of dorsal and ventral displacement. OVERLAP: heavy with the previous card and with batch-01 blk_flared_vertebral_wings_for_axial_twist, and it is the single-actuator cousin of blk_bifurcated_tendon_wrap_cascade and the `route` brick, so I expect the curator to fold it into the winged-segment family. bio_scale_mm [4, 40] is my estimate for one vertebra with its processes, not a source measurement; print_scale_mm [12, 60] = one to three flanged links, the smallest brick that shows cable travel along an edge. No print evidence in any source I read.
