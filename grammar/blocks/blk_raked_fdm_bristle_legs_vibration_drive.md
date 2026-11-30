---
id: blk_raked_fdm_bristle_legs_vibration_drive
name: Raked FDM bristle legs, vibration drive
organism: 'none - bristle-bot chassis: FDM-printed base plate with clipped-in inclined
  bristle legs (Swarmodroid 1.0)'
structure: A flat printed chassis whose underside carries angled grooves holding loose
  bristle legs as separate printed parts - two straight rows for translation, or the
  same rakes closed into a ring around the perimeter for spin. Each leg is a thin
  printed wall, compliant enough to flex at its root despite being made of the same
  rigid plastic as the body.
function: 'It turns the shake of an unbalanced vibration motor into a chosen gait:
  straight rows drive the robot along the bisector of the rakes, the edge ring makes
  it spin, and reversing the slope reverses the sense. The seed''s texts cite bristle-bots
  of this type sweeping debris out of a confined test area.'
mechanism: 'Under each vibration half-cycle the raked legs alternately load and unload:
  bent with the rake a leg lifts and slips with little resistance, loaded against
  the rake it stands up and grips, so the cycle gives net motion toward the grippier
  side. The asymmetry is purely geometric - rake angle and leg stiffness set the ratio
  of the two half-cycles, which is why the authors pick one optimum inclination and
  why a soft-tip gripper could be made to crawl along a surface, or to brush itself,
  by adding an oscillator.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence:
- Complete bristle-bot body - cap, base and interchangeable bristle legs - printed
  by fused deposition modelling (the text names FDM and the Flying Bear Ghost 5 machine)
  in PLA, Dmitriev 2025
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: rake_angle_from_normal_deg
  min: null
  max: null
  unit: deg
  note: The source selects one optimum inclination measured from the surface normal
    and says the sign of the slope sets the spin direction, but the numeral is missing
    from the fetched text; span it as a swept parameter in the template.
- name: bristle_wall_thickness_mm
  min: null
  max: null
  unit: mm
  note: Source attributes the leg's flexibility entirely to a 'small thickness' of
    rigid PLA; the digit is lost in the fetched text. Sweep roughly one to a few printed
    perimeters.
- name: bristle_length_mm
  min: 5
  max: 25
  unit: mm
  note: PROPOSED, not from this source (digits lost). Kept near the library pad_bristle
    range (8-30 mm tuft, 2-8 mm bristle height) so the brick lands in an already-printable
    envelope.
- name: bristle_pitch_mm
  min: 1
  max: 4
  unit: mm
  note: PROPOSED. Set by the groove spacing the source uses for clipped-in strips,
    i.e. one leg per printed slot.
- name: leg_layout
  min: null
  max: null
  unit: 'enum: two_straight_rows | closed_edge_ring'
  note: 'The two configurations the source builds on the SAME chassis and PCB: rows
    -> self-propelled, ring -> self-rotating. One parameter flips the brick from a
    dragging brush to a spinning head.'
- name: rows_per_groove_count
  min: 2
  max: 3
  unit: integer
  note: Source states two rows suffice for translation on the racetrack chassis, which
    has three grooves - so the outermost two carry the rakes.
- name: raster_direction_vs_bristle_axis
  min: null
  max: null
  unit: deg
  note: 'PROPOSED root-strength sweep. Not measured in this seed: the two process
    papers cited here show that FDM strength follows the raster (highest tensile strength
    with rasters along the load) and that a rotating nozzle raises strength perpendicular
    to the print direction by ~40 % (short glass-fibre nylon), which is the failure
    mode of a printed bristle root.'
references:
- doi: 10.1109/access.2025.3640538
  arxiv: '2305.13510'
  title: 'Swarmodroid and AMPy: Reconfigurable Bristle-Bots & Software Package for
    Robotic Active Matter Studies'
  year: 2025
  resolved: true
- doi: 10.1016/j.matdes.2026.116943
  arxiv: null
  title: Rotating nozzle fused filament fabrication (FFF) 3D printer for short-fiber
    polymer composite manufacturing
  year: 2026
  resolved: true
- doi: 10.1080/14686996.2023.2273803
  arxiv: null
  title: Comparisons of 3D printed materials for biomedical imaging applications
  year: 2023
  resolved: true
tags:
- brush
- clean
- reach
confidence: 0.72
status: merged
restricted: false
notes: 'OVERLAP: restates pad_bristle - specifically blk_bristle_layout_switches_translation_to
  (rows vs ring switching translation to spin) and blk_thin_wall_pla_bristle_beats_soft_resin
  (thin rigid-PLA legs outperforming a soft resin). What is new here: (i) the bristles
  are SEPARATE printed parts clipped into angled grooves in the base, i.e. a replaceable
  bristle strip rather than a monolithic tuft - that is a mounting idea the existing
  pad_bristle sources do not carry; (ii) an explicit FDM build record (PLA, consumer
  belt printer) at mm scale. It adds NO measured brushing or wiping force: the paper''s
  own measurement is kinematic (speed, angular velocity, trajectories) and the debris-removal
  result is a citation of earlier bristle-bot work, not their experiment. The fetched
  text''s body numerals were all stripped by the extractor, so every bristle dimension,
  the nozzle size and the optimum rake angle are unavailable - the inclination is
  stated to be taken from a companion study (their Ref. 51) that I did not read, and
  the paper also says PLA legs beat a ''BFlex'' resin-like material, again via that
  unread reference, so neither claim is citable here. bio_scale_mm is the device chassis/bristle-ring
  stand-in, not an organism measurement, because the source''s numbers are lost; print_scale_mm
  (30-70 mm brush patch) is my proposal for a cobot fingertip face - scaled up from
  a cm-class chassis because the mechanism is purely geometric, so it should hold
  at fingertip size as long as the rake angle and the leg slenderness ratio are preserved.
  Gabalski 2023 is cited only for the practical point that a printed brush brick must
  survive simulated wear and repeated cleaning - its abstract names no FDM or filament,
  so it is deliberately NOT in fdm_evidence. The Roman 2026 and raster-orientation
  context is likewise process evidence, not a printed bristle. Kay 2014''s raster
  study would belong on this card but is uncitable - that hit has neither DOI nor
  arXiv id. Actuation ''other'' = the unbalanced vibration motor the source uses;
  ''passive'' because the legs themselves are unactuated and a host gripper could
  simply drag the same raked field.'
provenance:
  query: printed brush bristles fused deposition
  seed: w010
  source: openalex
  worker: w010
  batch: 4
---

# Raked FDM bristle legs, vibration drive

Organism: none - bristle-bot chassis: FDM-printed base plate with clipped-in inclined bristle legs (Swarmodroid 1.0).

Structure. A flat printed chassis whose underside carries angled grooves holding loose bristle legs as separate printed parts - two straight rows for translation, or the same rakes closed into a ring around the perimeter for spin. Each leg is a thin printed wall, compliant enough to flex at its root despite being made of the same rigid plastic as the body.

Function. It turns the shake of an unbalanced vibration motor into a chosen gait: straight rows drive the robot along the bisector of the rakes, the edge ring makes it spin, and reversing the slope reverses the sense. The seed's texts cite bristle-bots of this type sweeping debris out of a confined test area.

Mechanism. Under each vibration half-cycle the raked legs alternately load and unload: bent with the rake a leg lifts and slips with little resistance, loaded against the rake it stands up and grips, so the cycle gives net motion toward the grippier side. The asymmetry is purely geometric - rake angle and leg stiffness set the ratio of the two half-cycles, which is why the authors pick one optimum inclination and why a soft-tip gripper could be made to crawl along a surface, or to brush itself, by adding an oscillator.

Scale: organism 10 to 40 mm; proposed brick 30 to 70 mm.

FDM evidence:
- Complete bristle-bot body - cap, base and interchangeable bristle legs - printed by fused deposition modelling (the text names FDM and the Flying Bear Ghost 5 machine) in PLA, Dmitriev 2025

References:
- Swarmodroid and AMPy: Reconfigurable Bristle-Bots & Software Package for Robotic Active Matter Studies (2025), doi:10.1109/access.2025.3640538
- Rotating nozzle fused filament fabrication (FFF) 3D printer for short-fiber polymer composite manufacturing (2026), doi:10.1016/j.matdes.2026.116943
- Comparisons of 3D printed materials for biomedical imaging applications (2023), doi:10.1080/14686996.2023.2273803

Notes. OVERLAP: restates pad_bristle - specifically blk_bristle_layout_switches_translation_to (rows vs ring switching translation to spin) and blk_thin_wall_pla_bristle_beats_soft_resin (thin rigid-PLA legs outperforming a soft resin). What is new here: (i) the bristles are SEPARATE printed parts clipped into angled grooves in the base, i.e. a replaceable bristle strip rather than a monolithic tuft - that is a mounting idea the existing pad_bristle sources do not carry; (ii) an explicit FDM build record (PLA, consumer belt printer) at mm scale. It adds NO measured brushing or wiping force: the paper's own measurement is kinematic (speed, angular velocity, trajectories) and the debris-removal result is a citation of earlier bristle-bot work, not their experiment. The fetched text's body numerals were all stripped by the extractor, so every bristle dimension, the nozzle size and the optimum rake angle are unavailable - the inclination is stated to be taken from a companion study (their Ref. 51) that I did not read, and the paper also says PLA legs beat a 'BFlex' resin-like material, again via that unread reference, so neither claim is citable here. bio_scale_mm is the device chassis/bristle-ring stand-in, not an organism measurement, because the source's numbers are lost; print_scale_mm (30-70 mm brush patch) is my proposal for a cobot fingertip face - scaled up from a cm-class chassis because the mechanism is purely geometric, so it should hold at fingertip size as long as the rake angle and the leg slenderness ratio are preserved. Gabalski 2023 is cited only for the practical point that a printed brush brick must survive simulated wear and repeated cleaning - its abstract names no FDM or filament, so it is deliberately NOT in fdm_evidence. The Roman 2026 and raster-orientation context is likewise process evidence, not a printed bristle. Kay 2014's raster study would belong on this card but is uncitable - that hit has neither DOI nor arXiv id. Actuation 'other' = the unbalanced vibration motor the source uses; 'passive' because the legs themselves are unactuated and a host gripper could simply drag the same raked field.
