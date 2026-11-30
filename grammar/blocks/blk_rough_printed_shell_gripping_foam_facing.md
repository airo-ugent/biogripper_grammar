---
id: blk_rough_printed_shell_gripping_foam_facing
name: Rough printed shell gripping foam facing
organism: Homo sapiens (soft tissue of a transtibial residual limb inside its liner
  and socket; Xie et al. 2021 measures the materials, not anatomy)
structure: 'A thin compliant sleeve pressed circumferentially onto a hard wall: open-cell
  foam liner plates 5.0-5.5 mm thick, or a two-layer sleeve of 2.6 mm silicone rubber
  bonded to a 1.4 mm woven fabric face, sliding on a socket wall whose roughness is
  10.0 um when hand-made and 13.3-15.3 um when laser-sintered or filament-printed,
  sampled here as a 20 mm-diameter hemisphere against a 42 x 30 mm liner plate.'
function: Holds the liner on the socket and the whole prosthesis on the limb through
  dry static friction plus pre-tension alone - no adhesive, no suction - so body weight
  is carried in shear at the interface and the device does not shed during the swing
  phase.
mechanism: 'Hard asperities (layer steps, exposed reinforcement fibre) embed into
  the soft facing, so real contact area and the viscoelastic loss of that facing set
  the shear resistance; the friction-displacement loops are parallelograms, i.e. steady
  sliding with hysteresis loss, and coefficient of friction, dissipated energy per
  cycle and the infrared-measured interface temperature rise all move together. Counterintuitively
  the woven fabric face was the roughest surface tested (53.3 um) yet slipped most
  easily, because its fibres bend rather than embed, so roughness alone does not rank
  grip: compliance and loss do. Raising the load from 0.8 N to 8.0 N raised the coefficient
  slightly, and sliding roughened the foam facing (most after the carbon-fibre-reinforced
  nylon wall), so grip runs in and grows with use.'
bio_scale_mm:
- 20.0
- 42.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- 'Friction-tested FFF TPU gripping shells with a layer-stepped face (discs 40 mm
  x 10 mm, 0.2 mm layers, two perimeters, four Archimedean solid top/bottom layers,
  Creality K1C): SMARTFIL FLEX 98A and foamed FILAFLEX FOAMY 70A, Brăileanu 2025'
other_print_evidence:
- 'SLS-printed socket walls, 20 mm-diameter hemispheres: FS 3300PA nylon, FS 3400GF
  glass-fibre-reinforced nylon and FS 3400CF carbon-fibre-reinforced nylon on a Farsoon
  HT403P, Xie 2021 (roughness 13.3-15.3 um, all above the 10.0 um hand-made acrylic
  wall)'
actuation:
- passive
- host_jaw
parameters:
- name: wall (socket) surface roughness
  min: 10.0
  max: 15.3
  unit: um
  note: 'Xie 2021: hand-made acrylic 10.0 um gave the lowest friction; SLS nylon 13.5,
    carbon-fibre nylon 13.3, glass-fibre nylon 15.3; differences among the three printed
    walls not significant (P > 0.05)'
- name: facing surface roughness
  min: 17.0
  max: 53.3
  unit: um
  note: 'Xie 2021: foam liners 17.0 and 19.3 um gripped; napped fabric 53.3 um slid
    most easily - do not size grip from roughness alone'
- name: compliant facing thickness
  min: 1.4
  max: 5.5
  unit: mm
  note: 'Xie 2021: fabric 1.4, silicone 2.6, foam liners 5.0 and 5.5 mm'
- name: contact pressure
  min: 41
  max: 89
  unit: kPa
  note: 'Xie 2021: 0.8 N and 8.0 N on a 20 mm ball; coefficient rose slightly with
    load'
- name: reciprocating stroke
  min: 5
  max: 5
  unit: mm (one-way)
  note: 'Xie 2021: +/-5 mm at 0.5 Hz for 150 cycles, standing in for a 5 min walking
    spell; a wiping stroke for a gripper pad'
- name: test patch size
  min: 30
  max: 42
  unit: mm
  note: 'Xie 2021: liner cut to 42 x 30 mm and glued flat to steel'
- name: FFF layer height of the gripping face
  min: 0.2
  max: 0.2
  unit: mm
  note: 'Brăileanu 2025: the 0.2 mm step pattern is the printable stand-in for the
    rough wall'
- name: infill density of the sleeve body
  min: 10
  max: 100
  unit: '%'
  note: 'Brăileanu 2025: gyroid; with a solid TPU the coefficient fell from 1.174
    to 0.371 across this span, so grading infill trades grip against weight and conformability'
references:
- doi: 10.37190/abb-01751-2020-04
  arxiv: null
  title: Study on friction behavior at the interface between prosthetic socket and
    liner
  year: 2021
  resolved: true
- doi: 10.3390/polym17192716
  arxiv: null
  title: 'Structure-Property-Performance Relationships in Thermoplastic Polyurethane:
    Influence of Infill Density and Surface Texture'
  year: 2025
  resolved: true
tags:
- adhere
- conform
- wipe
- grasp
confidence: 0.65
status: parked
restricted: false
notes: 'New reference for the library: 10.37190/abb-01751-2020-04 is not cited by
  any existing card (checked against bricks.json), and no existing brick carries roughness
  or contact-pressure numbers for a printed face gripping a soft sleeve. Nearest overlaps,
  all different in kind: blk_printed_open_grid_pad_on_porous_fabric (printed pad pressed
  on woven polyester and napped flannel, but no friction data), blk_printed_foam_tpu_pad_with_taped_friction
  (friction skin carried on tape, i.e. adhesive-backed rather than dry-friction retained),
  blk_slip_on_soft_fingertip_sleeve (a retained sleeve whose retention is elastic,
  not interfacial friction), blk_human_palmar_pad_with_foam_core. Caveats: Xie 2021
  plots its coefficients of friction only in figures, so this card deliberately carries
  no numeric COF - it keeps roughness, thickness, pressure and stroke, which are tabulated.
  The FDM entry is a printability claim only (Brăileanu''s TPU faces were rubbed against
  a steel ball, never against cloth or foam); the cloth/foam friction data themselves
  come from SLS nylon, so a printed-TPU version of this pairing is untested and is
  the experiment to run. bio_scale_mm is not an organism measurement: the paper dimensions
  its 20 mm ball and 42 x 30 mm liner specimens, not a limb contact patch, and those
  specimen sizes are what the range reports. print_scale_mm [20, 60] was chosen from
  those same specimens mapped onto a fingertip or palm sleeve that a cobot pad core
  could wear. Running-in (grip rising as the facing roughens) is real in the data
  but only inferred for friction, not measured over time, so it is stated in mechanism
  and left out of parameters.'
provenance:
  query: foamed TPU friction coefficient fabric
  seed: g014
  source: s2
  worker: g014
  batch: 3
---

# Rough printed shell gripping foam facing

Organism: Homo sapiens (soft tissue of a transtibial residual limb inside its liner and socket; Xie et al. 2021 measures the materials, not anatomy).

Structure. A thin compliant sleeve pressed circumferentially onto a hard wall: open-cell foam liner plates 5.0-5.5 mm thick, or a two-layer sleeve of 2.6 mm silicone rubber bonded to a 1.4 mm woven fabric face, sliding on a socket wall whose roughness is 10.0 um when hand-made and 13.3-15.3 um when laser-sintered or filament-printed, sampled here as a 20 mm-diameter hemisphere against a 42 x 30 mm liner plate.

Function. Holds the liner on the socket and the whole prosthesis on the limb through dry static friction plus pre-tension alone - no adhesive, no suction - so body weight is carried in shear at the interface and the device does not shed during the swing phase.

Mechanism. Hard asperities (layer steps, exposed reinforcement fibre) embed into the soft facing, so real contact area and the viscoelastic loss of that facing set the shear resistance; the friction-displacement loops are parallelograms, i.e. steady sliding with hysteresis loss, and coefficient of friction, dissipated energy per cycle and the infrared-measured interface temperature rise all move together. Counterintuitively the woven fabric face was the roughest surface tested (53.3 um) yet slipped most easily, because its fibres bend rather than embed, so roughness alone does not rank grip: compliance and loss do. Raising the load from 0.8 N to 8.0 N raised the coefficient slightly, and sliding roughened the foam facing (most after the carbon-fibre-reinforced nylon wall), so grip runs in and grows with use.

Scale: organism 20 to 42 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Friction-tested FFF TPU gripping shells with a layer-stepped face (discs 40 mm x 10 mm, 0.2 mm layers, two perimeters, four Archimedean solid top/bottom layers, Creality K1C): SMARTFIL FLEX 98A and foamed FILAFLEX FOAMY 70A, Brăileanu 2025

Other print evidence (not FDM):
- SLS-printed socket walls, 20 mm-diameter hemispheres: FS 3300PA nylon, FS 3400GF glass-fibre-reinforced nylon and FS 3400CF carbon-fibre-reinforced nylon on a Farsoon HT403P, Xie 2021 (roughness 13.3-15.3 um, all above the 10.0 um hand-made acrylic wall)

References:
- Study on friction behavior at the interface between prosthetic socket and liner (2021), doi:10.37190/abb-01751-2020-04
- Structure-Property-Performance Relationships in Thermoplastic Polyurethane: Influence of Infill Density and Surface Texture (2025), doi:10.3390/polym17192716

Notes. New reference for the library: 10.37190/abb-01751-2020-04 is not cited by any existing card (checked against bricks.json), and no existing brick carries roughness or contact-pressure numbers for a printed face gripping a soft sleeve. Nearest overlaps, all different in kind: blk_printed_open_grid_pad_on_porous_fabric (printed pad pressed on woven polyester and napped flannel, but no friction data), blk_printed_foam_tpu_pad_with_taped_friction (friction skin carried on tape, i.e. adhesive-backed rather than dry-friction retained), blk_slip_on_soft_fingertip_sleeve (a retained sleeve whose retention is elastic, not interfacial friction), blk_human_palmar_pad_with_foam_core. Caveats: Xie 2021 plots its coefficients of friction only in figures, so this card deliberately carries no numeric COF - it keeps roughness, thickness, pressure and stroke, which are tabulated. The FDM entry is a printability claim only (Brăileanu's TPU faces were rubbed against a steel ball, never against cloth or foam); the cloth/foam friction data themselves come from SLS nylon, so a printed-TPU version of this pairing is untested and is the experiment to run. bio_scale_mm is not an organism measurement: the paper dimensions its 20 mm ball and 42 x 30 mm liner specimens, not a limb contact patch, and those specimen sizes are what the range reports. print_scale_mm [20, 60] was chosen from those same specimens mapped onto a fingertip or palm sleeve that a cobot pad core could wear. Running-in (grip rising as the facing roughens) is real in the data but only inferred for friction, not measured over time, so it is stated in mechanism and left out of parameters.
