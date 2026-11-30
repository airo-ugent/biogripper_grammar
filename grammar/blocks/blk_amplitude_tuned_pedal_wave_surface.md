---
id: blk_amplitude_tuned_pedal_wave_surface
name: Amplitude-tuned pedal-wave surface collection
organism: Pomacea canaliculata (golden apple snail), ventral foot run over the water
  surface
structure: The animal rides its broad foot against the underside of the air-water
  interface and drives pedal waves across the wetted sole, so floating granular food
  such as duckweed, and pieces of carrion, collect on the footprint and are walked
  inward to the mouth.
function: 'It lets the snail take up particles of very different sizes at a nearly
  constant mass-uptake rate, which the authors link to its high feeding rate and success
  as an invader. Translated to a gripper: a wiping face that walks debris off the
  pad toward one edge instead of smearing it around.'
mechanism: 'Laser-sensor topography of the foot (Huang 2022) shows the pedal wavelength
  stays essentially constant as the carried particles get bigger, while the wave amplitude
  increases - the ridge grows taller than the load rather than the pattern changing.
  Their hydrodynamic model explains why: a larger amplitude shortens the time needed
  to carry a particle across the footprint, so uptake rate holds even though bigger
  particles are harder to move. The template rule is therefore fixed pitch, variable
  height - one printed groove array can clear a 2 mm crumb and a 10 mm flake if the
  wave amplitude is the dialled parameter.'
bio_scale_mm:
- 20.0
- 50.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- pneumatic
- servo
parameters:
- name: wave pitch (held constant)
  min: 8
  max: 20
  unit: mm
  note: Huang 2022 holds wavelength near-constant across particle sizes; the absolute
    biological wavelength is not given, so the range is the printable fingertip version
    (scout estimate)
- name: wave amplitude (the tuned variable)
  min: 0.5
  max: 5
  unit: mm
  note: rises with particle size in Huang 2022; must stand taller than the largest
    particle carried
- name: particle size cleared
  min: 1
  max: 10
  unit: mm
  note: granular duckweed to carrion fragments; the abstract gives no sizes (scout
    estimate)
- name: wave periods per pad
  min: 2
  max: 6
  unit: '-'
  note: scout estimate for a 40-80 mm pad at the pitch above
- name: wetted film depth carried on the face
  min: 0.05
  max: 1
  unit: mm
  note: the foot works through a wetted interface; sizing is mine, from Liu 2026's
    thin-film range
references:
- doi: 10.1039/d2sm01113a
  arxiv: null
  title: Collecting differently sized particles on water surface by maneuvering pedal
    waves on the foot of the water snail Pomacea canaliculata.
  year: 2022
  resolved: true
tags:
- clean
- wipe
- capture
- conform
- brush
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps the debris-transport family blk_branching_food_groove_debris_channels,
  blk_duck_tongue_median_groove_debris_channel and blk_pumping_lateral_grooved_bat_tongue:
  those are static grooves that passively shed debris, this card adds the measured
  control law (fixed wavelength, amplitude scales with load) that makes the same geometry
  clear a size range. bio_scale_mm [20, 50] is my estimate of a Pomacea footprint
  - the abstract names no dimensions. No printed version exists in the source, so
  both evidence lists are empty and confidence is moderate: the constant-pitch/variable-height
  rule needs an actively shaped wave (segmented fluidic ribs or a phased tendon spine),
  which is more demanding than the passive groove it competes with in the library.'
provenance:
  query: snail foot adhesive locomotion pedal waves
  seed: b038
  source: s2
  worker: b038
  batch: 3
---

# Amplitude-tuned pedal-wave surface collection

Organism: Pomacea canaliculata (golden apple snail), ventral foot run over the water surface.

Structure. The animal rides its broad foot against the underside of the air-water interface and drives pedal waves across the wetted sole, so floating granular food such as duckweed, and pieces of carrion, collect on the footprint and are walked inward to the mouth.

Function. It lets the snail take up particles of very different sizes at a nearly constant mass-uptake rate, which the authors link to its high feeding rate and success as an invader. Translated to a gripper: a wiping face that walks debris off the pad toward one edge instead of smearing it around.

Mechanism. Laser-sensor topography of the foot (Huang 2022) shows the pedal wavelength stays essentially constant as the carried particles get bigger, while the wave amplitude increases - the ridge grows taller than the load rather than the pattern changing. Their hydrodynamic model explains why: a larger amplitude shortens the time needed to carry a particle across the footprint, so uptake rate holds even though bigger particles are harder to move. The template rule is therefore fixed pitch, variable height - one printed groove array can clear a 2 mm crumb and a 10 mm flake if the wave amplitude is the dialled parameter.

Scale: organism 20 to 50 mm; proposed brick 40 to 80 mm.

References:
- Collecting differently sized particles on water surface by maneuvering pedal waves on the foot of the water snail Pomacea canaliculata. (2022), doi:10.1039/d2sm01113a

Notes. Overlaps the debris-transport family blk_branching_food_groove_debris_channels, blk_duck_tongue_median_groove_debris_channel and blk_pumping_lateral_grooved_bat_tongue: those are static grooves that passively shed debris, this card adds the measured control law (fixed wavelength, amplitude scales with load) that makes the same geometry clear a size range. bio_scale_mm [20, 50] is my estimate of a Pomacea footprint - the abstract names no dimensions. No printed version exists in the source, so both evidence lists are empty and confidence is moderate: the constant-pitch/variable-height rule needs an actively shaped wave (segmented fluidic ribs or a phased tendon spine), which is more demanding than the passive groove it competes with in the library.
