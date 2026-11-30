---
id: blk_zig_zag_chamber_partition_wall
name: Zig-zag chamber partition wall
organism: None reported (finger-body geometry of a monolithic FDM pneumatic actuator;
  the source compares it only to conventional PneuNet actuators, not to an animal)
structure: Instead of straight chambers, the walls separating neighbouring air chambers
  are laid out as a zig-zag line in plan view, and the underside of the finger is
  a solid layer that resists stretching along its length. The whole finger is a single
  printed TPU part with no bonded layers.
function: It lets the finger bend when pressurised without its internal walls ever
  touching. The source states that this removes the energy lost when adjacent chamber
  walls come into contact in a conventional PneuNet, while the base layer keeps the
  finger from simply lengthening, so the input pressure is spent on curvature.
mechanism: As the chambers inflate, the zig-zag wall displaces within its own plane
  instead of being pulled apart into a gap, so chamber expansion is absorbed by wall
  geometry. The inextensible floor against an extensible top wall gives the asymmetry
  that produces bending. Because nothing inside ever sticks and releases, the pressure-to-bend-angle
  and pressure-to-tip-force response stays repeatable - the paper's FE model, run
  with a hyperelastic fit to the TPU's own stress-strain data, matched the measured
  bending angle and tip force.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Monolithic zig-zag-chamber pneumatic finger with strain-limiting base layer and
  integrated front-face metamaterial, NinjaFlex TPU on a FlashForge Inventor FDM printer,
  printed along the finger width with supports disabled, Tawk, Mutlu and Alici 2022
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: layer_height_mm
  min: 0.1
  max: 0.1
  unit: mm
  note: airtight-wall setting; wall thickness itself is one 0.4 mm bead, as stated
- name: printing_speed_mm_s
  min: 8
  max: 10
  unit: mm/s
  note: outline 8, solid infill 8, default 10 - deliberately slow, because airtightness
    rather than shape is the binding constraint
- name: nozzle_temperature_degC
  min: 240
  max: 240
  unit: degC
  note: stated for NinjaFlex, with bed 32 degC and fan 50%
- name: extrusion_multiplier
  min: 1.15
  max: 1.15
  unit: null
  note: stated over-extrusion factor used to weld the beads gas-tight; a brick that
    must hold pressure needs the same deliberate over-extrusion
- name: infill_perimeter_overlap_pct
  min: 30
  max: 30
  unit: '%'
  note: stated; the seam between infill and wall is where a printed chamber leaks
- name: print_direction
  min: null
  max: null
  unit: null
  note: finger printed along its width so no support material is needed and no support
    scar ever opens inside an air duct
- name: strain_limit_layer_thickness_mm
  min: null
  max: null
  unit: mm
  note: the source defines the bottom layer as the strain-limiting layer but its thickness
    is in Figure 2 (numerals lost in extraction). For our prints the analogue is a
    thin dense TPU floor; Zhao and Wang 2023 use a paper or nylon sheet inside cast
    silicone instead
- name: chambers_per_finger
  min: null
  max: null
  unit: null
  note: not reported in the fetched text; propose 4-6 chambers over a 100 mm finger
    and tune bend angle against pressure
references:
- doi: 10.3389/frobt.2021.799230
  arxiv: null
  title: A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal
    Grasping
  year: 2022
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.8
status: verified
restricted: false
notes: 'Same printed finger as my previous card, split deliberately: that one is the
  passive contact face, this one the active body, which is exactly how a brick template
  should vary them (swap liners, keep the body, or vice versa). OVERLAP: blk_monolithic_compliant_jointed_soft_finger
  and blk_cable_underactuated_soft_bending_finger are the nearest library members;
  none of the brick names encodes an FDM airtightness recipe, and that recipe (speeds,
  temperatures, extrusion multiplier, 10 top/bottom layers, supports off, print along
  the width) is this card''s main payload, plus the design rule ''let the partition
  geometry absorb chamber expansion so internal walls never touch''. Material caveat
  that caps confidence: only TPU was printed and tested here. The identical zig-zag
  pattern in PETG or PLA prints fine but will not hold pressure, so in those materials
  this brick''s value is as a compliance and lightening pattern, not as a chamber.
  Figure-bound numbers (finger length, width and height, operating pressures, bend
  angles, tip forces) were not in the 20k-character text, so none are copied. Source
  path and embedded-instruction note as in my first card (hits/v029/01.txt).'
provenance:
  query: 3D printed gripper collaborative robot open hardware
  seed: v036
  source: crossref
  worker: v036
  batch: 2
---

# Zig-zag chamber partition wall

Organism: None reported (finger-body geometry of a monolithic FDM pneumatic actuator; the source compares it only to conventional PneuNet actuators, not to an animal).

Structure. Instead of straight chambers, the walls separating neighbouring air chambers are laid out as a zig-zag line in plan view, and the underside of the finger is a solid layer that resists stretching along its length. The whole finger is a single printed TPU part with no bonded layers.

Function. It lets the finger bend when pressurised without its internal walls ever touching. The source states that this removes the energy lost when adjacent chamber walls come into contact in a conventional PneuNet, while the base layer keeps the finger from simply lengthening, so the input pressure is spent on curvature.

Mechanism. As the chambers inflate, the zig-zag wall displaces within its own plane instead of being pulled apart into a gap, so chamber expansion is absorbed by wall geometry. The inextensible floor against an extensible top wall gives the asymmetry that produces bending. Because nothing inside ever sticks and releases, the pressure-to-bend-angle and pressure-to-tip-force response stays repeatable - the paper's FE model, run with a hyperelastic fit to the TPU's own stress-strain data, matched the measured bending angle and tip force.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Monolithic zig-zag-chamber pneumatic finger with strain-limiting base layer and integrated front-face metamaterial, NinjaFlex TPU on a FlashForge Inventor FDM printer, printed along the finger width with supports disabled, Tawk, Mutlu and Alici 2022

References:
- A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal Grasping (2022), doi:10.3389/frobt.2021.799230

Notes. Same printed finger as my previous card, split deliberately: that one is the passive contact face, this one the active body, which is exactly how a brick template should vary them (swap liners, keep the body, or vice versa). OVERLAP: blk_monolithic_compliant_jointed_soft_finger and blk_cable_underactuated_soft_bending_finger are the nearest library members; none of the brick names encodes an FDM airtightness recipe, and that recipe (speeds, temperatures, extrusion multiplier, 10 top/bottom layers, supports off, print along the width) is this card's main payload, plus the design rule 'let the partition geometry absorb chamber expansion so internal walls never touch'. Material caveat that caps confidence: only TPU was printed and tested here. The identical zig-zag pattern in PETG or PLA prints fine but will not hold pressure, so in those materials this brick's value is as a compliance and lightening pattern, not as a chamber. Figure-bound numbers (finger length, width and height, operating pressures, bend angles, tip forces) were not in the 20k-character text, so none are copied. Source path and embedded-instruction note as in my first card (hits/v029/01.txt).
