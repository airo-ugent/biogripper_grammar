---
id: blk_printed_shaft_rooted_in_soft_resin
name: Printed shaft rooted in soft resin
organism: Mammalia hair follicle in dermis (stiff shaft set in a soft matrix)
structure: 'A bristle made as a two-material assembly: the shaft is a stiff FDM-printed
  hair, cut to length or clustered, whose lower end is embedded and fixed in a poured
  soft resin mat that plays the role of the dermis. The socket is printed-free and
  replaceable, so shafts of different filament, diameter or tip geometry can be re-rooted
  in one mat.'
function: In skin the follicle gives a hair a compliant hinge that lets it deflect
  under contact and spring back, and the surrounding dermis takes the load so the
  shaft root is not fatigued. As a brick it gives a root hinge and a swappable bristle
  cassette on an otherwise hard printed finger or fingertip plate.
mechanism: Rotation concentrates in the soft socket rather than in the shaft, so hinge
  stiffness is set by the resin compliance and the embedded depth while the shaft
  stays nearly rigid and the tip keeps its position. The soft root is also a strain
  relief at the one place a printed bristle is weakest, the layer bond and root fillet
  that FDM strand adhesion controls.
bio_scale_mm:
- 3.0
- 30.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence:
- FDM-printed hair in PLA and in iron-filled conductive and ferromagnetic filaments,
  planted into soft resin used for resin crafts, with detailed material information
  and per-filament printability validation, Kamata 2023
other_print_evidence:
- the socket mat is a cast two-part soft craft resin (not an extruded print), Kamata
  2023
actuation:
- passive
- host_jaw
parameters:
- name: exposed shaft length
  min: 3
  max: 20
  unit: mm
  note: estimate; the resin fixative removes the effective length from bending
- name: embedded depth
  min: 2
  max: 8
  unit: mm
  note: estimate; pull-out resistance versus hinge compliance
- name: shaft diameter
  min: 0.4
  max: 2.5
  unit: mm
  note: stiff PLA or iron-filled filament shafts stay straight at these sizes
- name: socket mat thickness
  min: 3
  max: 10
  unit: mm
  note: estimate; thicker mat lowers hinge stiffness
- name: shaft areal density
  min: 1
  max: 25
  unit: per cm^2
  note: estimate; dense mats start to act as one pad instead of individual bristles
- name: resin compliance
  min: null
  max: null
  unit: shore
  note: Kamata 2023 say soft resin for crafts without a hardness grade
references:
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: 'Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair'
  year: 2023
  resolved: true
- doi: 10.1002/masy.202000203
  arxiv: null
  title: 3D Printing with Flexible Materials – Mechanical Properties and Material
    Fatigue
  year: 2021
  resolved: true
- doi: 10.1145/2807442.2807484
  arxiv: null
  title: '3D Printed Hair: Fused Deposition Modeling of Soft Strands, Fibers, and
    Bristles'
  year: 2015
  resolved: true
tags:
- brush
- wipe
- conform
- clean
confidence: 0.7
status: parked
restricted: false
notes: Overlaps blk_follicle_potted_sensing_bristle, blk_resilin_graded_bristle_socket,
  blk_distal_ribbed_sensilla_bristle_rows and blk_tapered_rooted_hair_bristle_array;
  the new content is a demonstrated two-step build (FDM shaft, cast soft root) that
  a template brick could exploit for replaceable bristle cassettes, which is also
  the route to keep a worn brush face serviceable. The follicle hinge itself is not
  measured in any of these sources and no source reports hinge stiffness, so the card
  is a build strategy more than a mechanism measurement. print_scale_mm [25, 70] is
  a fingertip pad patch sized to the gripper; the sources give no dimensions. Related
  to but distinct from blk_flexible_base_hook_that_springs_free, which roots a hook
  rather than a bristle.
provenance:
  query: 3D printed hair fused deposition modeling soft strands bristles
  seed: p006
  source: s2
  worker: p006
  batch: 3
---

# Printed shaft rooted in soft resin

Organism: Mammalia hair follicle in dermis (stiff shaft set in a soft matrix).

Structure. A bristle made as a two-material assembly: the shaft is a stiff FDM-printed hair, cut to length or clustered, whose lower end is embedded and fixed in a poured soft resin mat that plays the role of the dermis. The socket is printed-free and replaceable, so shafts of different filament, diameter or tip geometry can be re-rooted in one mat.

Function. In skin the follicle gives a hair a compliant hinge that lets it deflect under contact and spring back, and the surrounding dermis takes the load so the shaft root is not fatigued. As a brick it gives a root hinge and a swappable bristle cassette on an otherwise hard printed finger or fingertip plate.

Mechanism. Rotation concentrates in the soft socket rather than in the shaft, so hinge stiffness is set by the resin compliance and the embedded depth while the shaft stays nearly rigid and the tip keeps its position. The soft root is also a strain relief at the one place a printed bristle is weakest, the layer bond and root fillet that FDM strand adhesion controls.

Scale: organism 3 to 30 mm; proposed brick 25 to 70 mm.

FDM evidence:
- FDM-printed hair in PLA and in iron-filled conductive and ferromagnetic filaments, planted into soft resin used for resin crafts, with detailed material information and per-filament printability validation, Kamata 2023

Other print evidence (not FDM):
- the socket mat is a cast two-part soft craft resin (not an extruded print), Kamata 2023

References:
- Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair (2023), doi:10.1145/3586182.3615823
- 3D Printing with Flexible Materials – Mechanical Properties and Material Fatigue (2021), doi:10.1002/masy.202000203
- 3D Printed Hair: Fused Deposition Modeling of Soft Strands, Fibers, and Bristles (2015), doi:10.1145/2807442.2807484

Notes. Overlaps blk_follicle_potted_sensing_bristle, blk_resilin_graded_bristle_socket, blk_distal_ribbed_sensilla_bristle_rows and blk_tapered_rooted_hair_bristle_array; the new content is a demonstrated two-step build (FDM shaft, cast soft root) that a template brick could exploit for replaceable bristle cassettes, which is also the route to keep a worn brush face serviceable. The follicle hinge itself is not measured in any of these sources and no source reports hinge stiffness, so the card is a build strategy more than a mechanism measurement. print_scale_mm [25, 70] is a fingertip pad patch sized to the gripper; the sources give no dimensions. Related to but distinct from blk_flexible_base_hook_that_springs_free, which roots a hook rather than a bristle.
