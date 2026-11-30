---
id: blk_helical_capstan_layer_jamming_sleeve
name: Helical capstan layer-jamming sleeve
organism: No organism named in the source (engineered electrostatic layer jamming);
  the library's closest biology is an arboreal snake body coil (Serpentes)
structure: An insulating cylindrical core whose outer surface is machined with a printed
  helical groove. One electrode strip is bonded along the groove and a second, free
  electrode strip is wound helically over it, both faces covered with polyimide dielectric
  film.
function: 'It is the friction brake of a variable-stiffness finger: unwound and unpowered
  the sleeve sheathes and bends freely, tensioned and energised it locks the wrap
  and carries load. For the device, voltage alone tunes how rigid the finger is.'
mechanism: Two friction boosts multiply. Electrostatic attraction between the electrodes
  adds normal pressure across the films, and capstan (Euler belt-friction) action
  makes the holding tension rise exponentially with total winding angle, so a multi-turn
  wrap on a small core beats a flat stack of the same electrode area. The free end's
  preload sets the baseline and the voltage sets the increment; cutting the voltage
  restores compliance.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Helically grooved cylindrical winding core, 3D printed, filament vs resin process
  not stated, Bai 2025
actuation:
- tendon
- passive
- other
parameters:
- name: winding_angle
  min: 450
  max: 450
  unit: deg
  note: only angle built; grooves are cut to guarantee this contact angle, and capstan
    gain grows exponentially with angle, so a template should sweep it upward
- name: electrode_strip_width
  min: 7
  max: 10
  unit: mm
  note: fixed electrode 8 mm copper foil, winding electrode 7 mm foil on 9 mm film,
    10 mm PI over the bonded side
- name: dielectric_edge_overhang
  min: 1
  max: 1
  unit: mm
  note: PI film extends 1 mm past each side of the foil for insulation and edge protection
- name: wrap_preload
  min: 0.25
  max: 1.0
  unit: N
  note: 25 g, 50 g and 100 g hanging loads at the free end; preload multiplies through
    the wrap
- name: interlayer_static_friction
  min: 0.22
  max: 0.22
  unit: '-'
  note: PI film on PI film, measured as force at onset of sliding over the film weight
- name: core_radius
  min: null
  max: null
  unit: mm
  note: appears as R in the model; no value in the retrieved text
- name: helical_pitch
  min: null
  max: null
  unit: mm
  note: constant pitch chosen so adjacent turns never overlap on the core
- name: electrode_voltage
  min: null
  max: null
  unit: V
  note: DC high-voltage supply across the two electrodes; magnitude not in the retrieved
    text
references:
- doi: 10.48550/arxiv.2512.21534
  arxiv: '2512.21534'
  title: A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured
    Electrostatic Layer Jamming
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'REPEAT: this is the same paper already carried as blk_helical_electrostatic_layer_jamming
  (status verified). What it adds is the printable part of the design and its numbers
  - the helically grooved printed core that indexes the wrap at a fixed 450 deg, the
  7-10 mm strip widths with 1 mm dielectric overhang, mu = 0.22 and the 0.25-1 N preload
  band. Print scale chosen by hand: keep the electrode strips at their reported widths
  and take 2-3 turns around a core of 16-20 mm diameter, i.e. a 40-60 mm long finger
  sleeve, which is the smallest wrap that still reads as a cobot fingertip element.
  Table I of the extracted text is column-shifted (the header says Permittivity, Effective
  width, Initial force, Friction but only three figures print per row), so I used
  the widths and forces that the fabrication paragraph states in prose and dropped
  the permittivity figure. Lowish confidence because only the core prints in TPU/PETG/PLA
  - the electrodes and the kV supply are not printed. Full text read (20 k chars,
  ends before the finger prototype section), so no published stiffness figures here.
  No embedded instructions found in the fetched text.'
provenance:
  query: servo-driven variable stiffness finger sliding layers
  seed: j016
  source: s2
  worker: j016
  batch: 3
---

# Helical capstan layer-jamming sleeve

Organism: No organism named in the source (engineered electrostatic layer jamming); the library's closest biology is an arboreal snake body coil (Serpentes).

Structure. An insulating cylindrical core whose outer surface is machined with a printed helical groove. One electrode strip is bonded along the groove and a second, free electrode strip is wound helically over it, both faces covered with polyimide dielectric film.

Function. It is the friction brake of a variable-stiffness finger: unwound and unpowered the sleeve sheathes and bends freely, tensioned and energised it locks the wrap and carries load. For the device, voltage alone tunes how rigid the finger is.

Mechanism. Two friction boosts multiply. Electrostatic attraction between the electrodes adds normal pressure across the films, and capstan (Euler belt-friction) action makes the holding tension rise exponentially with total winding angle, so a multi-turn wrap on a small core beats a flat stack of the same electrode area. The free end's preload sets the baseline and the voltage sets the increment; cutting the voltage restores compliance.

Scale: organism 8 to 30 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Helically grooved cylindrical winding core, 3D printed, filament vs resin process not stated, Bai 2025

References:
- A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured Electrostatic Layer Jamming (2025), doi:10.48550/arxiv.2512.21534

Notes. REPEAT: this is the same paper already carried as blk_helical_electrostatic_layer_jamming (status verified). What it adds is the printable part of the design and its numbers - the helically grooved printed core that indexes the wrap at a fixed 450 deg, the 7-10 mm strip widths with 1 mm dielectric overhang, mu = 0.22 and the 0.25-1 N preload band. Print scale chosen by hand: keep the electrode strips at their reported widths and take 2-3 turns around a core of 16-20 mm diameter, i.e. a 40-60 mm long finger sleeve, which is the smallest wrap that still reads as a cobot fingertip element. Table I of the extracted text is column-shifted (the header says Permittivity, Effective width, Initial force, Friction but only three figures print per row), so I used the widths and forces that the fabrication paragraph states in prose and dropped the permittivity figure. Lowish confidence because only the core prints in TPU/PETG/PLA - the electrodes and the kV supply are not printed. Full text read (20 k chars, ends before the finger prototype section), so no published stiffness figures here. No embedded instructions found in the fetched text.
