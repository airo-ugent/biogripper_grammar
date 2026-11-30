---
id: blk_vacuum_layer_jamming_sheath_with_per
name: Vacuum layer-jamming sheath with per-segment control
organism: No organism named by these sources (engineered laminate jamming); our library
  already grounds the same lamellar physics in Dasypus osteoderms and Octopus body-wall
  lamellae
structure: An airtight tubular sheath enclosing a stack of thin overlapping strips,
  wound around the bending spine of a continuum arm one sheath per module. Identical
  modules butt together through a purpose-made connector, and each sheath has its
  own pressure line.
function: 'A segment bends almost for free while it is being shaped, then holds that
  shape and carries load once it is in place. For a cleaning finger this is the lock
  step: conform to a concave surface, then become rigid enough to press or scrape
  against it.'
mechanism: 'Evacuating the sheath lets atmospheric pressure clamp the strips together,
  so interlayer friction resists the relative sliding that bending requires; stiffness
  tracks the applied negative pressure and, past a critical level, the segment shape-locks
  and stops conforming. Fan et al. treat pressure as a second control input independent
  of tendon tension, so configuration and closed-loop stiffness can be regulated separately.
  Walker et al. show the payoff of doing it per section: independent section stiffness
  holds posture under up to 1 kg at the tip, and routing the tendons inside the body
  instead of outside cuts proximal deviations by at least 70.11 percent when a distal
  section is worked.'
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Segment spine, inter-module connector, tendon spool and base dock fabricated in
  lab; the thesis acknowledges a 3D printer and a laser cutter but its excerpt ends
  before chapter 2, so which parts, which process and which material are unstated
  (Ouyang 2019, arXiv 1912.04473)
actuation:
- tendon
- vacuum
- servo
parameters:
- name: layer (flap) count n
  min: null
  max: null
  unit: '-'
  note: the parameter to sweep first; Fan et al. 2023 remark that the vacuum-on/vacuum-off
    elastic-modulus ratio is a function of the number of layers, but the exponent
    sits in equation text stripped from the excerpt
- name: negative pressure in sheath
  min: null
  max: null
  unit: kPa
  note: used by both LJ papers as a continuously adjustable input and the variable
    stiffness is plotted against; numeric range beyond the excerpt
- name: stiffness ratio jammed/unjammed
  min: null
  max: null
  unit: x
  note: the thesis measures stiffness ratio versus vacuum pressure for one segment
    and for the 2-segment arm (its figures 4-11 and 4-15); the values themselves are
    past the excerpt
- name: module length
  min: 40
  max: 120
  unit: mm
  note: my estimate for one printable jammed segment; the sources do not dimension
    it
- name: number of stackable segments
  min: 2
  max: 3
  unit: '-'
  note: thesis prototype built as 2 modules with a designed-in connector, architecture
    drawn for 3; Walker et al. 2024 is modular with per-section stiffness likewise
- name: tip payload held while jammed
  min: 1
  max: 1
  unit: kg
  note: Walker et al. 2024, relative to the flexible state
- name: proximal deviation reduction from internal tendon routing
  min: 70
  max: 70
  unit: '%'
  note: Walker et al. 2024 report at least 70.11 percent; a routing rule for the brick,
    not a jamming parameter
- name: flap overlap length
  min: null
  max: null
  unit: mm
  note: not in the excerpts; sets both bendable range and jamming interfaces per unit
    length, so it is the second sweep after n
references:
- doi: null
  arxiv: '1912.04473'
  title: Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer
    Jamming
  year: 2019
  resolved: true
- doi: null
  arxiv: '2309.04154'
  title: Modeling, control, and stiffness regulation of layer jamming-based continuum
    robots
  year: 2023
  resolved: true
- doi: 10.1109/icra57147.2024.10611527
  arxiv: '2405.01925'
  title: A Modular, Tendon Driven Variable Stiffness Manipulator with Internal Routing
    for Improved Stability and Increased Payload Capacity
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Deliberate overlap: same physics as blk_overlapping_laminate_layer_jamming,
  blk_cross_layer_jamming_finger_body, blk_rotational_layer_jamming_printed_finger
  and blk_armadillo_osteoderm_layer_jamming, and the segment stacking overlaps blk_repeatable_stacked_continuum_module
  and blk_beaded_string. Kept only for what those cards do not have: (a) pressure
  as an input decoupled from tendon tension, so a finger can hold shape while its
  own stiffness changes; (b) a named shape-locking threshold above which conforming
  stops, which is a real limit on the conform phase; (c) hard load numbers (1 kg tip,
  70.11 percent) and the internal-routing rule. No FDM print statement reaches any
  excerpt I read, so fdm_evidence is empty by rule and the thesis parts are logged
  as unstated process. bio_scale_mm and print_scale_mm are my estimates: the sources
  are robots, not animals, and their excerpts carry no dimensions. Needs a vacuum
  source; the pump-free siblings (this batch''s positive-pressure card, and existing
  blk_helical_electrostatic_layer_jamming) are the cheaper first tests.'
provenance:
  query: variable stiffness continuum
  seed: j009
  source: arxiv
  worker: j009
  batch: 3
---

# Vacuum layer-jamming sheath with per-segment control

Organism: No organism named by these sources (engineered laminate jamming); our library already grounds the same lamellar physics in Dasypus osteoderms and Octopus body-wall lamellae.

Structure. An airtight tubular sheath enclosing a stack of thin overlapping strips, wound around the bending spine of a continuum arm one sheath per module. Identical modules butt together through a purpose-made connector, and each sheath has its own pressure line.

Function. A segment bends almost for free while it is being shaped, then holds that shape and carries load once it is in place. For a cleaning finger this is the lock step: conform to a concave surface, then become rigid enough to press or scrape against it.

Mechanism. Evacuating the sheath lets atmospheric pressure clamp the strips together, so interlayer friction resists the relative sliding that bending requires; stiffness tracks the applied negative pressure and, past a critical level, the segment shape-locks and stops conforming. Fan et al. treat pressure as a second control input independent of tendon tension, so configuration and closed-loop stiffness can be regulated separately. Walker et al. show the payoff of doing it per section: independent section stiffness holds posture under up to 1 kg at the tip, and routing the tendons inside the body instead of outside cuts proximal deviations by at least 70.11 percent when a distal section is worked.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Segment spine, inter-module connector, tendon spool and base dock fabricated in lab; the thesis acknowledges a 3D printer and a laser cutter but its excerpt ends before chapter 2, so which parts, which process and which material are unstated (Ouyang 2019, arXiv 1912.04473)

References:
- Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer Jamming (2019), arXiv:1912.04473
- Modeling, control, and stiffness regulation of layer jamming-based continuum robots (2023), arXiv:2309.04154
- A Modular, Tendon Driven Variable Stiffness Manipulator with Internal Routing for Improved Stability and Increased Payload Capacity (2024), doi:10.1109/icra57147.2024.10611527

Notes. Deliberate overlap: same physics as blk_overlapping_laminate_layer_jamming, blk_cross_layer_jamming_finger_body, blk_rotational_layer_jamming_printed_finger and blk_armadillo_osteoderm_layer_jamming, and the segment stacking overlaps blk_repeatable_stacked_continuum_module and blk_beaded_string. Kept only for what those cards do not have: (a) pressure as an input decoupled from tendon tension, so a finger can hold shape while its own stiffness changes; (b) a named shape-locking threshold above which conforming stops, which is a real limit on the conform phase; (c) hard load numbers (1 kg tip, 70.11 percent) and the internal-routing rule. No FDM print statement reaches any excerpt I read, so fdm_evidence is empty by rule and the thesis parts are logged as unstated process. bio_scale_mm and print_scale_mm are my estimates: the sources are robots, not animals, and their excerpts carry no dimensions. Needs a vacuum source; the pump-free siblings (this batch's positive-pressure card, and existing blk_helical_electrostatic_layer_jamming) are the cheaper first tests.
