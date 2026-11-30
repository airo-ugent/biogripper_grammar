---
id: blk_pre_wet_metering_gap_ahead_of_squeegee
name: Pre-wet metering gap ahead of squeegee
organism: none; fluid feed (mist nozzle or top pulse water spray) of a window-cleaning
  robot cleaning module
structure: A nozzle or slot fixed at a set standoff ahead of the wiping element, with
  a metering gap between the printed supply duct and the surface, so liquid is laid
  down as a band no wider than the blade that follows. The supply side is an onboard
  tank, a compact pump and nozzles, with a filter and a second chamber for reuse.
function: Wets and loosens dried grime immediately before the brush or squeegee arrives,
  cutting water use and leaving a film narrow enough to strip in the same pass. Chen
  2025 builds it as a dual-mode module, pulse spray on top of the travel path and
  cleaning modules underneath, run by a multi-sensor controller.
mechanism: A pump pulses liquid through the nozzle ahead of the contact element, so
  the wetted band is set by the nozzle pattern and the trailing blade covers it with
  a small overlap. Because application and stripping happen one stroke apart, detergent
  is not allowed to dry into streaks, and the recovery stage returns most of the liquid
  for reuse.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: nozzle-to-lip standoff
  min: 5
  max: 20
  unit: mm
  note: proposed; source says only top pulse water spray above the cleaning modules
- name: metering gap
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed; FDM slot resolution limits the lower end
- name: printed supply duct bore
  min: 2
  max: 4
  unit: mm
  note: proposed; larger than the smallest reliably sealed bridged duct
- name: wetted band width
  min: 40
  max: 90
  unit: mm
  note: proposed to match the trailing blade plus overlap
- name: pass overlap
  min: 0.1
  max: 0.3
  unit: fraction of band width
  note: proposed; spiral-path coverage is the reported optimum (Chen 2025)
- name: spray pulse duty
  min: null
  max: null
  unit: percent
  note: not reported - the source names pulse spray but gives no rate, pressure or
    droplet size
references:
- doi: 10.1088/1742-6596/3133/1/012004
  arxiv: null
  title: Design and simulation of wheel-foot hybrid magnetic window cleaning robot
    based on SolidWorks and Webots
  year: 2025
  resolved: true
- doi: 10.22214/ijraset.2025.71887
  arxiv: null
  title: Autonomous Dual-Sided Magnetic Window Cleaning Robot for Skyscraper Maintenance
    Applications
  year: 2025
  resolved: true
tags:
- wipe
- clean
- reach
confidence: 0.4
status: verified
restricted: false
notes: 'No measured values are available for this mechanism: Chen 2025 is a SolidWorks
  and Webots design-and-simulation study whose only reported comparison is that a
  spiral path beats four round-trip paths by cutting ineffective moving time (no time
  or area figures in the abstract); the IJRASET text reports a mist nozzle before
  rotating microfiber rollers, a suction squeegee or second roller after, and a filter-and-second-chamber
  partial reuse loop, with no flow rate, tank volume, nozzle size or coverage fraction.
  The brick content is a tip that carries its own cleaning fluid through a printed
  duct and meters it at the contact line, which is also how the library wants tips
  that carry cleaning media; leak-free FDM ducts with a 0.3 mm slot are the unproven
  part, hence 0.4. No FDM or other print evidence in this seed, so the class gate
  is not satisfied. Overlap: pad_bristle (media-carrying tip that would host the duct)
  and tip_nail_scoop (the slanted lip that follows); pad_plain and pad_core unaffected.
  Screened-out neighbours of the same theme: the biped wall-cleaning systems of Zhang
  2025 (10.1002/aisy.202400745) and Zhang 2024 (10.1109/robio64047.2024.10907466)
  clean multi-isolated bays on exoskeleton-structured windows by loco-manipulation
  and DQN path planning, not by tip geometry; that matters here because the class''s
  inside-corner wedge tip gets no support from any hit in this seed - the only corner
  constraint reported is a path-planning one, and no source gives a bay width, frame
  depth or corner radius a wedge tip could be sized against.'
provenance:
  query: window cleaning robot squeegee
  seed: k006
  source: s2
  worker: k006
  batch: 4
---

# Pre-wet metering gap ahead of squeegee

Organism: none; fluid feed (mist nozzle or top pulse water spray) of a window-cleaning robot cleaning module.

Structure. A nozzle or slot fixed at a set standoff ahead of the wiping element, with a metering gap between the printed supply duct and the surface, so liquid is laid down as a band no wider than the blade that follows. The supply side is an onboard tank, a compact pump and nozzles, with a filter and a second chamber for reuse.

Function. Wets and loosens dried grime immediately before the brush or squeegee arrives, cutting water use and leaving a film narrow enough to strip in the same pass. Chen 2025 builds it as a dual-mode module, pulse spray on top of the travel path and cleaning modules underneath, run by a multi-sensor controller.

Mechanism. A pump pulses liquid through the nozzle ahead of the contact element, so the wetted band is set by the nozzle pattern and the trailing blade covers it with a small overlap. Because application and stripping happen one stroke apart, detergent is not allowed to dry into streaks, and the recovery stage returns most of the liquid for reuse.

Scale: organism 0 to 0 mm; proposed brick 30 to 70 mm.

References:
- Design and simulation of wheel-foot hybrid magnetic window cleaning robot based on SolidWorks and Webots (2025), doi:10.1088/1742-6596/3133/1/012004
- Autonomous Dual-Sided Magnetic Window Cleaning Robot for Skyscraper Maintenance Applications (2025), doi:10.22214/ijraset.2025.71887

Notes. No measured values are available for this mechanism: Chen 2025 is a SolidWorks and Webots design-and-simulation study whose only reported comparison is that a spiral path beats four round-trip paths by cutting ineffective moving time (no time or area figures in the abstract); the IJRASET text reports a mist nozzle before rotating microfiber rollers, a suction squeegee or second roller after, and a filter-and-second-chamber partial reuse loop, with no flow rate, tank volume, nozzle size or coverage fraction. The brick content is a tip that carries its own cleaning fluid through a printed duct and meters it at the contact line, which is also how the library wants tips that carry cleaning media; leak-free FDM ducts with a 0.3 mm slot are the unproven part, hence 0.4. No FDM or other print evidence in this seed, so the class gate is not satisfied. Overlap: pad_bristle (media-carrying tip that would host the duct) and tip_nail_scoop (the slanted lip that follows); pad_plain and pad_core unaffected. Screened-out neighbours of the same theme: the biped wall-cleaning systems of Zhang 2025 (10.1002/aisy.202400745) and Zhang 2024 (10.1109/robio64047.2024.10907466) clean multi-isolated bays on exoskeleton-structured windows by loco-manipulation and DQN path planning, not by tip geometry; that matters here because the class's inside-corner wedge tip gets no support from any hit in this seed - the only corner constraint reported is a path-planning one, and no source gives a bay width, frame depth or corner radius a wedge tip could be sized against.
