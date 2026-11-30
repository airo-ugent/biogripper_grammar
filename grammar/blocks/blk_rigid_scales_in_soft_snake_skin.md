---
id: blk_rigid_scales_in_soft_snake_skin
name: Rigid scales in soft snake skin
organism: 'Snakes (Serpentes), ventral skin: stiff scales set into a compliant skin
  base (no species named in the abstract I read)'
structure: 'Instead of machining the roughness into one solid surface, the skin is
  a two-material sandwich: a soft continuous base with harder scale plates embedded
  in its outer face and fixed to the ventral side of the body. Scale outline and the
  way the plates are laid out (their orientation and spacing in the two body directions)
  are the design variables.'
function: It gives an undulating soft body effective slithering traction on rough
  ground and inside pipes, so the animal - and here the robot - converts travelling-wave
  bending into net translation without needing stiff joints or high normal load.
mechanism: The embedded hard scales act as one-way asperities that engage the substrate
  in one direction and lift or slide in the other, producing orthotropic friction
  with two different axes rather than a single back/front asymmetry. Because the effect
  comes from arrangement, the sign of anisotropy can be designed so the body travels
  with or against the direction the bending wave propagates, and the locomotion direction
  can be steered by biasing pressure in one of two air paths to break the symmetry
  of the body deformation.
bio_scale_mm:
- 8.0
- 40.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- 'Multi-material 3D-printed snakeskin: soft skin base with embedded rigid scales
  attached to the ventral surface of a soft pneumatic snake robot; the abstract does
  not name the process or the materials, Qi 2022'
- Rigid 3D-printed link body (process not stated) under a cast silicone skin carrying
  synthetic scales for directional friction, Garcia 2020
actuation:
- pneumatic
- passive
- host_jaw
parameters:
- name: scale_shape
  min: null
  max: null
  unit: null
  note: Qi 2022 varies scale outline; several shapes each give a different anisotropic
    friction type, no shape list in the abstract
- name: scale_pitch_mm
  min: 2
  max: 8
  unit: mm
  note: proposal; coarser than the fibril tread because these are macro plates
- name: rigid_area_fraction
  min: 0.2
  max: 0.6
  unit: fraction
  note: proposal; fraction of the pad face covered by hard plate rather than soft
    base
- name: base_thickness_mm
  min: 1
  max: 4
  unit: mm
  note: proposal; soft layer that lets the plates tilt
- name: plate_protrusion_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposal; engagement depth into the substrate
- name: arrangement_angle_deg
  min: 0
  max: 90
  unit: deg
  note: orientation of the plate array to the stroke axis; this is what flips travel
    with or against the wave in Qi 2022, values not reported
- name: pressure_bias_kpa
  min: null
  max: null
  unit: kPa
  note: steering input in Qi 2022 (extra pressure bias in one air path); no value
    in the abstract
references:
- doi: 10.1089/soro.2022.0051
  arxiv: null
  title: Bioinspired 3D-Printed Snakeskins Enable Effective Serpentine Locomotion
    of a Soft Robotic Snake
  year: 2022
  resolved: true
- doi: 10.1115/dscc2020-3204
  arxiv: null
  title: Design and Analysis of a New Mechanism for a Snake Like Robot
  year: 2020
  resolved: true
tags:
- wrap
- lock
- conform
- wipe
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Second overlap with pad_scales, from the different angle the library has no
  brick for: decoupling the compliant backing from the hard engaging element so one
  pad can be soft-bodied and still directional, and so the anisotropy axis can be
  re-set by layout instead of by rake. Neither source states a filament process, so
  both prints sit in other_print_evidence - I am deliberately not guessing that the
  Qi 2022 multi-material print was FDM. No friction coefficients or anisotropy ratios
  are given in the abstract, so nothing numeric to record beyond the qualitative ''orthotropic''
  claim; mobility was demonstrated on concrete, grass lawn and pipes of several diameters
  and materials, which is the closest thing to a substrate claim. For a cleaning brick
  I would read this as a two-material pad insert: TPU base, rigid PETG/PLA plates,
  printed on a dual-nozzle machine, or a soft pad with a separate hard scale skin
  slid over it. bio_scale_mm [8, 40] mm is my estimate for a scale-bearing skin patch,
  not source-reported; print_scale_mm [40, 120] mm assumes a segment or full pad face
  rather than a fingertip, because at 2-8 mm plate pitch you need several plates to
  see the effect.'
provenance:
  query: snake scale skin 3D printed
  seed: c012
  source: openalex
  worker: c012
  batch: 4
---

# Rigid scales in soft snake skin

Organism: Snakes (Serpentes), ventral skin: stiff scales set into a compliant skin base (no species named in the abstract I read).

Structure. Instead of machining the roughness into one solid surface, the skin is a two-material sandwich: a soft continuous base with harder scale plates embedded in its outer face and fixed to the ventral side of the body. Scale outline and the way the plates are laid out (their orientation and spacing in the two body directions) are the design variables.

Function. It gives an undulating soft body effective slithering traction on rough ground and inside pipes, so the animal - and here the robot - converts travelling-wave bending into net translation without needing stiff joints or high normal load.

Mechanism. The embedded hard scales act as one-way asperities that engage the substrate in one direction and lift or slide in the other, producing orthotropic friction with two different axes rather than a single back/front asymmetry. Because the effect comes from arrangement, the sign of anisotropy can be designed so the body travels with or against the direction the bending wave propagates, and the locomotion direction can be steered by biasing pressure in one of two air paths to break the symmetry of the body deformation.

Scale: organism 8 to 40 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Multi-material 3D-printed snakeskin: soft skin base with embedded rigid scales attached to the ventral surface of a soft pneumatic snake robot; the abstract does not name the process or the materials, Qi 2022
- Rigid 3D-printed link body (process not stated) under a cast silicone skin carrying synthetic scales for directional friction, Garcia 2020

References:
- Bioinspired 3D-Printed Snakeskins Enable Effective Serpentine Locomotion of a Soft Robotic Snake (2022), doi:10.1089/soro.2022.0051
- Design and Analysis of a New Mechanism for a Snake Like Robot (2020), doi:10.1115/dscc2020-3204

Notes. Second overlap with pad_scales, from the different angle the library has no brick for: decoupling the compliant backing from the hard engaging element so one pad can be soft-bodied and still directional, and so the anisotropy axis can be re-set by layout instead of by rake. Neither source states a filament process, so both prints sit in other_print_evidence - I am deliberately not guessing that the Qi 2022 multi-material print was FDM. No friction coefficients or anisotropy ratios are given in the abstract, so nothing numeric to record beyond the qualitative 'orthotropic' claim; mobility was demonstrated on concrete, grass lawn and pipes of several diameters and materials, which is the closest thing to a substrate claim. For a cleaning brick I would read this as a two-material pad insert: TPU base, rigid PETG/PLA plates, printed on a dual-nozzle machine, or a soft pad with a separate hard scale skin slid over it. bio_scale_mm [8, 40] mm is my estimate for a scale-bearing skin patch, not source-reported; print_scale_mm [40, 120] mm assumes a segment or full pad face rather than a fingertip, because at 2-8 mm plate pitch you need several plates to see the effect.
