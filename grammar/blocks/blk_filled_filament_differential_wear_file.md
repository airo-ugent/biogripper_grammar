---
id: blk_filled_filament_differential_wear_file
name: Filled-filament differential-wear file
organism: Mammalia hypsodont molar (enamel ridges in dentine) and Patellogastropoda
  limpet radular tooth; no organism appears in the printed sources
structure: A contact face in which a hard dispersed phase (metal, ceramic or fibre
  loaded filament, or a stiff shell co-extruded over a soft core) stands in a softer
  wearing matrix, so the profile is maintained rather than machined.
function: Lets a scraping or wiping fingertip keep micro-relief and cutting bite through
  long abrasive service against dirty, coated or crusted surfaces, instead of polishing
  smooth and losing grip the way a monolithic elastomer does.
mechanism: The matrix recedes faster than the hard phase under abrasion, so the asperities
  stay proud and the relief is self-renewing; those proud particles plough and interlock
  with the counterface, adding deformation friction to adhesion. Wear rate, and therefore
  the asperity height reached, is set by filler loading, filler type, print orientation
  and infill, all of which the FFF composite literature treats as design variables.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence:
- PLA/Cu composite filament specimens printed by fused filament extrusion, wear behaviour
  analysed parametrically by response surface method, Balamurugan 2022
- PLA filaments loaded with silicon nitride particles at 97:03, 95:05 and 93:07 weight
  percent printed by fused filament fabrication, optimised to 0.17 mm layer height
  and 100 percent infill, compressive strength 71.57 MPa, impact 2.63 kJ/m2, John
  2025
- Nylon blended with Kevlar, fibreglass and high-speed high-temperature fibreglass
  printed by dual-extrusion fused filament fabrication, cited for wear resistance
  and low friction coefficient, with fibre angle, infill pattern and reinforcement
  type as factors, Kaushik 2023
- Wood-fibre-filled PLA printed by fused filament fabrication, with SEM layer roughness,
  porosity and pore size tracked over repeated reprocessing, Chien 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hard-filler loading
  min: 3
  max: 7
  unit: wt%
  note: Si3N4 range bracketed by John 2025 (97:03 to 93:07)
- name: layer height
  min: 0.1
  max: 0.4
  unit: mm
  note: 0.17 mm optimum in John 2025, identified as the dominant factor (41.7 percent
    of variance)
- name: infill density
  min: 50
  max: 100
  unit: '%'
  note: 100 percent optimum for mechanical properties, John 2025
- name: reinforcement fibre angle
  min: 49.3
  max: 64.5
  unit: deg
  note: the two optima reported by Kaushik 2023 (64.5 deg for strength and finish,
    49.26 deg for the multi-response balance)
- name: infill pattern
  min: null
  max: null
  unit: choice
  note: triangular and rectangular compared by Kaushik 2023 with different roughness
    and strength outcomes
- name: exposed asperity relief after run-in
  min: null
  max: null
  unit: um
  note: the parameter that actually carries grip; no source in this hit set reports
    it
- name: reprocessing passes of filler-loaded filament
  min: 0
  max: 1
  unit: cycles
  note: Chien 2024 finds wood-PLA prints accept only one reprocess before layers become
    rough and discontinuous
- name: nozzle wear allowance
  min: null
  max: null
  unit: um
  note: metal and ceramic loaded filaments abrade standard nozzles, which drifts feature
    size; not quantified in these sources
references:
- doi: 10.1007/s40964-022-00270-1
  arxiv: null
  title: Wear parametric analysis on PLA/Cu filament samples printed using fused filament
    extrusion by response surface method
  year: 2022
  resolved: true
- doi: 10.12336/bmt.25.00014
  arxiv: null
  title: Optimization and biocompatibility analyses of fused filament fabrication-printed
    polylactic acid-silicon nitride scaffolds with enhanced mechanical properties
  year: 2025
  resolved: true
- doi: 10.4271/05-17-01-0001
  arxiv: null
  title: 'Optimization of Dual Extrusion Fused Filament Fabrication Process Parameters
    for 3D Printed Nylon-Reinforced Composites: Pathway to Mobile and Transportation
    Revolution'
  year: 2023
  resolved: true
- doi: 10.3390/polym16213002
  arxiv: null
  title: 'Closed-Loop Recycling of 3D-Printed Wood–PLA Composite Parts: Effects on
    Mechanical and Structural Properties via Fused Filament Fabrication'
  year: 2024
  resolved: true
tags:
- scrape
- clean
- wipe
- brush
- grasp
confidence: 0.65
status: rejected
restricted: false
notes: 'Overlap: nearest existing bricks are blk_advancing_radular_tooth_row_ribbon
  (advancing fresh teeth rather than a self-wearing composite) and the pad_plain family
  entries blk_printed_foam_tpu_pad_with_taped_friction and blk_infill_graded_tpu_friction_face,
  where grip is added by tape or by infill grading; this brick gets its relief intrinsic
  to the filament, which is the point for a consumable scraping tip. Doubts: no source
  in this hit set measures friction coefficient against a surface, only wear, roughness
  and strength, so the self-sharpening claim is a mechanical argument imported from
  the biology, not a printed result. The organism, the enamel-dentine wear analogy
  and bio_scale_mm [10,30] (molar crown to tooth-row segment) are general knowledge;
  nothing here reports them. PLA/Cu and PLA/Si3N4 are scaffold and tribology specimens,
  not gripper parts, so print_scale_mm [15,60] is my proposal for a scraper blade
  or fingertip insert. Chien 2024 also flags a reliability issue worth carrying into
  a template: recycled filled filament gives inconsistent layer heights, so a friction
  brick''s texture depends on filament history.'
provenance:
  query: fused filament printed micropillar friction surface
  seed: g010
  source: s2
  worker: g010
  batch: 3
---

# Filled-filament differential-wear file

Organism: Mammalia hypsodont molar (enamel ridges in dentine) and Patellogastropoda limpet radular tooth; no organism appears in the printed sources.

Structure. A contact face in which a hard dispersed phase (metal, ceramic or fibre loaded filament, or a stiff shell co-extruded over a soft core) stands in a softer wearing matrix, so the profile is maintained rather than machined.

Function. Lets a scraping or wiping fingertip keep micro-relief and cutting bite through long abrasive service against dirty, coated or crusted surfaces, instead of polishing smooth and losing grip the way a monolithic elastomer does.

Mechanism. The matrix recedes faster than the hard phase under abrasion, so the asperities stay proud and the relief is self-renewing; those proud particles plough and interlock with the counterface, adding deformation friction to adhesion. Wear rate, and therefore the asperity height reached, is set by filler loading, filler type, print orientation and infill, all of which the FFF composite literature treats as design variables.

Scale: organism 10 to 30 mm; proposed brick 15 to 60 mm.

FDM evidence:
- PLA/Cu composite filament specimens printed by fused filament extrusion, wear behaviour analysed parametrically by response surface method, Balamurugan 2022
- PLA filaments loaded with silicon nitride particles at 97:03, 95:05 and 93:07 weight percent printed by fused filament fabrication, optimised to 0.17 mm layer height and 100 percent infill, compressive strength 71.57 MPa, impact 2.63 kJ/m2, John 2025
- Nylon blended with Kevlar, fibreglass and high-speed high-temperature fibreglass printed by dual-extrusion fused filament fabrication, cited for wear resistance and low friction coefficient, with fibre angle, infill pattern and reinforcement type as factors, Kaushik 2023
- Wood-fibre-filled PLA printed by fused filament fabrication, with SEM layer roughness, porosity and pore size tracked over repeated reprocessing, Chien 2024

References:
- Wear parametric analysis on PLA/Cu filament samples printed using fused filament extrusion by response surface method (2022), doi:10.1007/s40964-022-00270-1
- Optimization and biocompatibility analyses of fused filament fabrication-printed polylactic acid-silicon nitride scaffolds with enhanced mechanical properties (2025), doi:10.12336/bmt.25.00014
- Optimization of Dual Extrusion Fused Filament Fabrication Process Parameters for 3D Printed Nylon-Reinforced Composites: Pathway to Mobile and Transportation Revolution (2023), doi:10.4271/05-17-01-0001
- Closed-Loop Recycling of 3D-Printed Wood–PLA Composite Parts: Effects on Mechanical and Structural Properties via Fused Filament Fabrication (2024), doi:10.3390/polym16213002

Notes. Overlap: nearest existing bricks are blk_advancing_radular_tooth_row_ribbon (advancing fresh teeth rather than a self-wearing composite) and the pad_plain family entries blk_printed_foam_tpu_pad_with_taped_friction and blk_infill_graded_tpu_friction_face, where grip is added by tape or by infill grading; this brick gets its relief intrinsic to the filament, which is the point for a consumable scraping tip. Doubts: no source in this hit set measures friction coefficient against a surface, only wear, roughness and strength, so the self-sharpening claim is a mechanical argument imported from the biology, not a printed result. The organism, the enamel-dentine wear analogy and bio_scale_mm [10,30] (molar crown to tooth-row segment) are general knowledge; nothing here reports them. PLA/Cu and PLA/Si3N4 are scaffold and tribology specimens, not gripper parts, so print_scale_mm [15,60] is my proposal for a scraper blade or fingertip insert. Chien 2024 also flags a reliability issue worth carrying into a template: recycled filled filament gives inconsistent layer heights, so a friction brick's texture depends on filament history.
