---
id: blk_cam_profile_programmed_variable_friction
name: Cam-profile programmed variable friction
organism: 'None in the source (a passive structural-damping device). Closest biological
  model: the body loop of a constricting snake (Boidae), where wrap geometry sets
  normal load and hence available friction; held as blk_constrictor_loop_against_high_friction.'
structure: A printed cam with a pre-defined surface profile pressed onto a conventional
  sliding-plate friction stack, so the profile rather than a controller fixes the
  normal force at every position of travel.
function: 'A constrictor gains grip by choosing where its loops tighten and press
  the branch. The brick gains a friction or grip force that is a designed function
  of displacement: high where the stroke must bite, low where it must slide, with
  no power and no sensing.'
mechanism: Cam rotation converts displacement into a programmed normal load on the
  sliding plates, and because friction scales with that load the damping force follows
  the cam profile shape. Downey et al. 2019 built the friction model, validated it
  on several cam profiles under harmonic and non-stationary motion, and reported a
  high level of agreement between experiment and model.
bio_scale_mm:
- 25.0
- 90.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- cam with a pre-defined surface profile inside a variable friction device, 3D printed
  - process and material not stated in the abstract, Downey et al. 2019
actuation:
- passive
- host_jaw
- other
parameters:
- name: cam_profile_amplitude
  min: null
  max: null
  unit: mm
  note: radial modulation per unit of travel, i.e. grip gain versus displacement;
    the abstract names no dimensions
- name: cam_base_radius
  min: 10
  max: 40
  unit: mm
  note: my proposal for a stack that fits inside a finger link; not from the source
- name: interface_normal_load
  min: 5
  max: 100
  unit: N
  note: load band the paper's sliding plates are not sized to; taken from the scratch
    loads used on printed gripping inserts by Paduraru et al. 2026 as a gripper-scale
    equivalent
- name: print_layer_thickness
  min: 0.1
  max: 0.3
  unit: mm
  note: profile fidelity is what carries the programme, so the cam should be printed
    with the layers perpendicular to the loaded face (see Ficzere 2024 anisotropy)
- name: friction_pair_area
  min: 100
  max: 1000
  unit: mm2
  note: proposal; the device is a civil-scale slider, so the printed brick version
    needs re-sizing
references:
- doi: 10.1016/j.engstruct.2019.03.032
  arxiv: null
  title: Cam-based passive variable friction device for structural control
  year: 2019
  resolved: true
tags:
- lock
- stiffen
- grasp
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Class requires FDM evidence and this card has none: the abstract says only
  ''3D printing technology'' for the cam, with no process or filament named, so it
  sits in other_print_evidence and a template author must not claim FDM proof from
  it. Value is that it is the only displacement-programmed, power-free friction switch
  in the seed - the counterpart to blk_variable_friction_pinch_and_slide_thumb and
  blk_load_switched_roller_and_pad_friction (both engineered variable-friction fingertips
  already held, both actuated); also adjacent to blk_latch_slip_threshold_from_friction.
  Doubt: at gripper scale the cam has to generate tens of newtons of extra clamp from
  finger motion alone, so spring preload and wear of a printed cam face are the open
  questions; bio_scale_mm and print_scale_mm are both my estimates for the snake-coil
  analogue and a printable cam-plus-slider stack, not source figures.'
provenance:
  query: variable friction fingertip 3D printed
  seed: g015
  source: s2
  worker: g015
  batch: 3
---

# Cam-profile programmed variable friction

Organism: None in the source (a passive structural-damping device). Closest biological model: the body loop of a constricting snake (Boidae), where wrap geometry sets normal load and hence available friction; held as blk_constrictor_loop_against_high_friction..

Structure. A printed cam with a pre-defined surface profile pressed onto a conventional sliding-plate friction stack, so the profile rather than a controller fixes the normal force at every position of travel.

Function. A constrictor gains grip by choosing where its loops tighten and press the branch. The brick gains a friction or grip force that is a designed function of displacement: high where the stroke must bite, low where it must slide, with no power and no sensing.

Mechanism. Cam rotation converts displacement into a programmed normal load on the sliding plates, and because friction scales with that load the damping force follows the cam profile shape. Downey et al. 2019 built the friction model, validated it on several cam profiles under harmonic and non-stationary motion, and reported a high level of agreement between experiment and model.

Scale: organism 25 to 90 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- cam with a pre-defined surface profile inside a variable friction device, 3D printed - process and material not stated in the abstract, Downey et al. 2019

References:
- Cam-based passive variable friction device for structural control (2019), doi:10.1016/j.engstruct.2019.03.032

Notes. Class requires FDM evidence and this card has none: the abstract says only '3D printing technology' for the cam, with no process or filament named, so it sits in other_print_evidence and a template author must not claim FDM proof from it. Value is that it is the only displacement-programmed, power-free friction switch in the seed - the counterpart to blk_variable_friction_pinch_and_slide_thumb and blk_load_switched_roller_and_pad_friction (both engineered variable-friction fingertips already held, both actuated); also adjacent to blk_latch_slip_threshold_from_friction. Doubt: at gripper scale the cam has to generate tens of newtons of extra clamp from finger motion alone, so spring preload and wear of a printed cam face are the open questions; bio_scale_mm and print_scale_mm are both my estimates for the snake-coil analogue and a printable cam-plus-slider stack, not source figures.
