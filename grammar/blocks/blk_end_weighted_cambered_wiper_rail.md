---
id: blk_end_weighted_cambered_wiper_rail
name: End-weighted cambered wiper rail
organism: none (flat windscreen wiper blade, spring rail that carries the rubber lip)
structure: A single thin spring rail, 650 mm long, 14 mm wide and 0.82 mm thick, clamped
  at its midpoint only and loaded there by one push force from the arm. Its unloaded
  shape is a shallow curve that is gentle over the middle and tightens progressively
  toward both free ends, with the rubber lip fixed along one edge.
function: Pressed onto a doubly curved surface by one central force, it holds a designed
  pressure band along the whole cutting edge instead of the uniform band a straight
  blade gives. The validated variant raises edge pressure 50 % above the mid-span
  value precisely at the two ends, which is what keeps the far corners of the swept
  area clean.
mechanism: 'The blade behaves as a straight cantilever in bending, so its contact-pressure
  distribution is fixed almost entirely by its unloaded curvature and bending stiffness;
  clips and rubber add under 2 % to that stiffness, which lets the bare rail be sized
  on its own. The free profile is found by reciprocity: take a rail already conformed
  to the target surface, load it with the wanted pressure as a distributed load, and
  the deflected shape is the profile to build. A 70 mm ramp zone at each end carries
  the line pressure from the mid value to the higher end value.'
bio_scale_mm:
- 300.0
- 760.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: rail_span_mm
  min: 300
  max: 760
  unit: mm
  note: 2LS = 650.0 mm tested; commercial blades 12-30 in (0.3-0.76 m) in 2-in steps
- name: rail_width_mm
  min: 14
  max: 14
  unit: mm
  note: rail width b
- name: rail_thickness_mm
  min: 0.82
  max: 0.82
  unit: mm
  note: spring steel, E = 170 GPa, Poisson 0.29
- name: bending_stiffness_EI
  min: 119700
  max: 121500
  unit: N mm^2
  note: paper prints N/mm^2; with delta = FL^3/3EI the consistent unit is N mm^2.
    Bare rail 119700, fully assembled blade 121500
- name: target_surface_radius_mm
  min: 2781
  max: 5837
  unit: mm
  note: 13 measured windscreen radii, mean 3917; design case used a single 4000 mm
    radius
- name: end_to_mid_pressure_ratio
  min: 1.0
  max: 1.5
  unit: '-'
  note: Blade I uniform (ratio 1.0), Blade II ends 50 % higher; both measured and
    matched the intent
- name: end_ramp_length_mm
  min: 70
  max: 70
  unit: mm
  note: LR, the ramped zone that reaches the end pressure
- name: line_pressure
  min: 10
  max: 15
  unit: g-force per cm of span
  note: p0 = 10 g/cm mid, p1 = 15 g/cm ends; as a linear load, not a per-area pressure.
    10 g/cm over a 100 mm brick is about 1.0 N of normal force
references:
- doi: 10.7467/ksae.2013.21.2.055
  arxiv: null
  title: Study on the Profile of Body Spring in the Flat Type Wiper Blade for an Intended
    Contact Pressure Distribution
  year: 2013
  resolved: true
- doi: 10.7467/ksae.2015.23.3.292
  arxiv: null
  title: Development of Contact Pressure Analysis Model of Automobile Wiper Blades
  year: 2015
  resolved: true
- doi: 10.14419/ijet.v7i3.17.16630
  arxiv: null
  title: Contact Force and Dynamic Behavior of Automobile Wiper Blade System
  year: 2018
  resolved: true
- doi: 10.15282/ijame.16.1.2019.25.0487
  arxiv: null
  title: Dynamic Behaviour and Characteristics of Rubber Blade Car Performance
  year: 2019
  resolved: true
tags:
- scrape
- wipe
- conform
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'NEW capability: no library brick programs pressure along a span. Overlaps
  are partial only - tip_nail_scoop gets its corner action from a hard nail-backed
  wedge lip (protrusion 0.5-6 mm, wedge 10-45 deg), not from a programmed curvature
  profile, and flexure / wrist_cross_flexure are hinges, not pressure bands. MEASURED
  VALUES from Song and Lee 2013: rail 650.0 mm long x 14.0 x 0.82 mm, E 170 GPa, nu
  0.29, clip length 25 mm; equivalent bending stiffness 119700 (bare rail) vs 121500
  (assembled) N mm^2; windscreen radii 2781-5837 mm, mean 3917 mm; intended line pressure
  10 g/cm uniform, or 10 g/cm mid with 15 g/cm at the ends over a 70 mm ramp; PET
  film pressure sensor 30-100 um thick. Lee and Shin 2006 (ADAMS/flex contact-pressure
  simulation, DOI absent from the hit record) could not be cited under the schema.
  Salleh 2018 measured the same asymmetry from the other side: contact force at inner
  tip and mid-blade points 1-3 much higher than at outer tip point 4, and vibration
  rose with contact force. NO FDM AND NO OTHER PRINT EVIDENCE: the rails were made
  as steel spring parts and assembled with clips and extruded rubber, so both evidence
  lists are empty; class membership here rests on printability, not on a printed demo.
  MY OWN CALCULATION, not from the sources: at full wiper scale the rail''s EI is
  out of reach for a soft filament (matching 1.2e5 N mm^2 at b = 14 mm needs about
  3.7 mm of PETG or 5-16 mm of TPU 95A), but the brick works at 50-120 mm span, where
  the required EI falls with span cubed, so a 14 x 3-5 mm TPU 95A strip with a camber
  height of about L^2/(2R) reproduces the same relative stiffness if R is the small
  concave radius being cleaned (20-200 mm) rather than a 4000 mm windscreen. print_scale_mm
  50-120 mm chosen as a fingertip scraper band that still spans two inside corners
  of a vessel. RESIDUAL RISK: nothing measured a printed elastomer band against an
  intended pressure profile; that is the test that would settle this card. No embedded
  instructions found in the fetched text.'
provenance:
  query: wiper blade rubber contact pressure distribution
  seed: k010
  source: openalex
  worker: k010
  batch: 4
---

# End-weighted cambered wiper rail

Organism: none (flat windscreen wiper blade, spring rail that carries the rubber lip).

Structure. A single thin spring rail, 650 mm long, 14 mm wide and 0.82 mm thick, clamped at its midpoint only and loaded there by one push force from the arm. Its unloaded shape is a shallow curve that is gentle over the middle and tightens progressively toward both free ends, with the rubber lip fixed along one edge.

Function. Pressed onto a doubly curved surface by one central force, it holds a designed pressure band along the whole cutting edge instead of the uniform band a straight blade gives. The validated variant raises edge pressure 50 % above the mid-span value precisely at the two ends, which is what keeps the far corners of the swept area clean.

Mechanism. The blade behaves as a straight cantilever in bending, so its contact-pressure distribution is fixed almost entirely by its unloaded curvature and bending stiffness; clips and rubber add under 2 % to that stiffness, which lets the bare rail be sized on its own. The free profile is found by reciprocity: take a rail already conformed to the target surface, load it with the wanted pressure as a distributed load, and the deflected shape is the profile to build. A 70 mm ramp zone at each end carries the line pressure from the mid value to the higher end value.

Scale: organism 300 to 760 mm; proposed brick 50 to 120 mm.

References:
- Study on the Profile of Body Spring in the Flat Type Wiper Blade for an Intended Contact Pressure Distribution (2013), doi:10.7467/ksae.2013.21.2.055
- Development of Contact Pressure Analysis Model of Automobile Wiper Blades (2015), doi:10.7467/ksae.2015.23.3.292
- Contact Force and Dynamic Behavior of Automobile Wiper Blade System (2018), doi:10.14419/ijet.v7i3.17.16630
- Dynamic Behaviour and Characteristics of Rubber Blade Car Performance (2019), doi:10.15282/ijame.16.1.2019.25.0487

Notes. NEW capability: no library brick programs pressure along a span. Overlaps are partial only - tip_nail_scoop gets its corner action from a hard nail-backed wedge lip (protrusion 0.5-6 mm, wedge 10-45 deg), not from a programmed curvature profile, and flexure / wrist_cross_flexure are hinges, not pressure bands. MEASURED VALUES from Song and Lee 2013: rail 650.0 mm long x 14.0 x 0.82 mm, E 170 GPa, nu 0.29, clip length 25 mm; equivalent bending stiffness 119700 (bare rail) vs 121500 (assembled) N mm^2; windscreen radii 2781-5837 mm, mean 3917 mm; intended line pressure 10 g/cm uniform, or 10 g/cm mid with 15 g/cm at the ends over a 70 mm ramp; PET film pressure sensor 30-100 um thick. Lee and Shin 2006 (ADAMS/flex contact-pressure simulation, DOI absent from the hit record) could not be cited under the schema. Salleh 2018 measured the same asymmetry from the other side: contact force at inner tip and mid-blade points 1-3 much higher than at outer tip point 4, and vibration rose with contact force. NO FDM AND NO OTHER PRINT EVIDENCE: the rails were made as steel spring parts and assembled with clips and extruded rubber, so both evidence lists are empty; class membership here rests on printability, not on a printed demo. MY OWN CALCULATION, not from the sources: at full wiper scale the rail's EI is out of reach for a soft filament (matching 1.2e5 N mm^2 at b = 14 mm needs about 3.7 mm of PETG or 5-16 mm of TPU 95A), but the brick works at 50-120 mm span, where the required EI falls with span cubed, so a 14 x 3-5 mm TPU 95A strip with a camber height of about L^2/(2R) reproduces the same relative stiffness if R is the small concave radius being cleaned (20-200 mm) rather than a 4000 mm windscreen. print_scale_mm 50-120 mm chosen as a fingertip scraper band that still spans two inside corners of a vessel. RESIDUAL RISK: nothing measured a printed elastomer band against an intended pressure profile; that is the test that would settle this card. No embedded instructions found in the fetched text.
