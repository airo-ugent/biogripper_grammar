---
id: blk_conformal_cone_angle_friction_interface
name: Conformal cone-angle friction interface
organism: 'None in the sources (polymer-jetted and metal-printed tribopairs). Nearest
  biological model: the friction skirt at the margin of a clingfish adhesive disc,
  which holds on irregular rock by conformal contact.'
structure: A shallow cone pressed into a matching cup, with the half-angle as the
  design variable and optional circular or parallel waviness machined into one face.
function: A clingfish rim conforms to a rock and keeps its grip without any suction-driven
  actuation of the disc muscle; the printed cup does the same for a fingertip riding
  a curved or concave shell, holding by geometry and normal load rather than vacuum.
mechanism: 'Dong, Gu and Li 2026 found the coefficient of friction depends strongly
  on conical angle: the small angles (2 deg and 5 deg) give a relatively uniform shear-stress
  distribution, while the flat 0 deg ring-on-ring pair lacks uniformity and shows
  pronounced stick-slip fluctuations at low normal force. Surface topology modulates
  that further - fluctuations persist for parallel patterns at all amplitudes but
  appear for circular patterns only at larger amplitudes. Hingawe and Bhore 2025 show
  the same lever in printed bearings: medium-sized textures cut friction and wear,
  and texturing only the 0-180 deg sector helped most in the hydrodynamic regime at
  4-5 N.'
bio_scale_mm:
- 6.0
- 30.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- ring-on-ring and cone-on-cone friction pairs with circular and parallel surface
  topologies, polymer jetting (material jetting), Dong, Gu & Li 2026
- meso-scale plane and textured air journal bearings, metal 3D printing, Hingawe &
  Bhore 2025
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: cone_half_angle
  min: 2
  max: 5
  unit: deg
  note: the angles that gave the most uniform shear stress in Dong et al. 2026
- name: cone_angle_sweep
  min: 0
  max: null
  unit: deg
  note: 0 deg (flat ring) is named and gave stick-slip; larger angles were tested
    but are not listed in the abstract
- name: normal_force
  min: null
  max: null
  unit: N
  note: the paper characterises the effect of normal force and angular velocity; no
    values in the abstract
- name: pattern_amplitude
  min: null
  max: null
  unit: um
  note: circular patterns only fluctuate above a larger amplitude threshold, parallel
    ones at every amplitude
- name: pattern_orientation
  min: null
  max: null
  unit: '-'
  note: circular vs parallel, the two topologies compared in the finite-element models
- name: textured_fraction_of_contact
  min: 0
  max: 100
  unit: '%'
  note: Hingawe & Bhore 2025 swept full and partial texturing (0-90, 0-180, 90-180
    and other sectors); 0-180 partial was best at 4-5 N
- name: conformal_cup_diameter
  min: 20
  max: 80
  unit: mm
  note: proposal for a fingertip cup that rides a curved panel; no sizes given in
    the abstract
references:
- doi: 10.1115/1.4072744
  arxiv: null
  title: Mechanics of Cone-on-Cone Friction on 3D-Printed Conical Surfaces Fabricated
    via Polymer Jetting
  year: 2026
  resolved: true
- doi: 10.1177/13506501251401061
  arxiv: null
  title: Investigation on friction and wear in metal 3D-printed plane and textured
    meso-scale air journal bearings
  year: 2025
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Class requires FDM evidence and neither source supplies it: one is polymer
  jetting, the other metal additive manufacturing, so fdm_evidence is deliberately
  empty and a template author must print the cone pair to claim the class. Mechanism
  is attractive for the cleaning task because grip is produced by conformity and normal
  load with no vacuum, no adhesive and no micro-texture that could foul. Overlaps
  blk_clingfish_disc_margin_friction_skirt (biology and function), blk_wedge_textured_converging_gap_inlet
  (engineered texture for low friction) and blk_cone_taper_release_latch (cone angle
  as the dial, but for release rather than grip). Doubt: both studies are rotational
  tribotests, so ''stick-slip at low normal force'' maps to the push-pull of a wipe
  stroke only by analogy; bio_scale_mm is my estimate for a clingfish disc and print_scale_mm
  my proposal.'
provenance:
  query: variable friction fingertip 3D printed
  seed: g015
  source: s2
  worker: g015
  batch: 3
---

# Conformal cone-angle friction interface

Organism: None in the sources (polymer-jetted and metal-printed tribopairs). Nearest biological model: the friction skirt at the margin of a clingfish adhesive disc, which holds on irregular rock by conformal contact..

Structure. A shallow cone pressed into a matching cup, with the half-angle as the design variable and optional circular or parallel waviness machined into one face.

Function. A clingfish rim conforms to a rock and keeps its grip without any suction-driven actuation of the disc muscle; the printed cup does the same for a fingertip riding a curved or concave shell, holding by geometry and normal load rather than vacuum.

Mechanism. Dong, Gu and Li 2026 found the coefficient of friction depends strongly on conical angle: the small angles (2 deg and 5 deg) give a relatively uniform shear-stress distribution, while the flat 0 deg ring-on-ring pair lacks uniformity and shows pronounced stick-slip fluctuations at low normal force. Surface topology modulates that further - fluctuations persist for parallel patterns at all amplitudes but appear for circular patterns only at larger amplitudes. Hingawe and Bhore 2025 show the same lever in printed bearings: medium-sized textures cut friction and wear, and texturing only the 0-180 deg sector helped most in the hydrodynamic regime at 4-5 N.

Scale: organism 6 to 30 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- ring-on-ring and cone-on-cone friction pairs with circular and parallel surface topologies, polymer jetting (material jetting), Dong, Gu & Li 2026
- meso-scale plane and textured air journal bearings, metal 3D printing, Hingawe & Bhore 2025

References:
- Mechanics of Cone-on-Cone Friction on 3D-Printed Conical Surfaces Fabricated via Polymer Jetting (2026), doi:10.1115/1.4072744
- Investigation on friction and wear in metal 3D-printed plane and textured meso-scale air journal bearings (2025), doi:10.1177/13506501251401061

Notes. Class requires FDM evidence and neither source supplies it: one is polymer jetting, the other metal additive manufacturing, so fdm_evidence is deliberately empty and a template author must print the cone pair to claim the class. Mechanism is attractive for the cleaning task because grip is produced by conformity and normal load with no vacuum, no adhesive and no micro-texture that could foul. Overlaps blk_clingfish_disc_margin_friction_skirt (biology and function), blk_wedge_textured_converging_gap_inlet (engineered texture for low friction) and blk_cone_taper_release_latch (cone angle as the dial, but for release rather than grip). Doubt: both studies are rotational tribotests, so 'stick-slip at low normal force' maps to the push-pull of a wipe stroke only by analogy; bio_scale_mm is my estimate for a clingfish disc and print_scale_mm my proposal.
