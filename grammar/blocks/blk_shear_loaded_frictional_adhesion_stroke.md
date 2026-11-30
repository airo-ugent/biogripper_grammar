---
id: blk_shear_loaded_frictional_adhesion_stroke
name: Shear-loaded frictional adhesion stroke
organism: Gekko gecko (tokay gecko), Gekkonidae
structure: The setal mat on a lamella is about a square millimetre of curved cantilevers
  whose tips only meet the wall when the foot is drawn backward, giving the pad a
  soft squeeze-in state and a stiff loaded state. A whole toe spreads the same mat
  over about 2 cm2.
function: Turns the drag the gripper already produces during a wipe into holding force,
  so the pad carries load in shear instead of in squeeze; friction along the setal
  curvature is well above the normal adhesion.
mechanism: 'Frictional adhesion: shearing along the setal curve flattens and stretches
  the spatular tips into contact while bending unloads the trailing ones, so pull-off
  force depends on the preload-and-slide history rather than contact area alone. Isolated
  arrays reached 0.37 N of friction over 1.0 mm2 and a single toe 4.3 N over 2 cm2,
  with lateral sliding required to develop the strong force. Run in reverse the same
  stroke peels the contacts out, which is what makes the pad reversible without vacuum.'
bio_scale_mm:
- 1.0
- 14.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Tilted PDMS microflaps whose adhesion rose after shearing along the tilt and fell
  after shearing against it, forming process unstated in abstract, Das et al. 2013
actuation:
- passive
- host_jaw
parameters:
- name: shear direction relative to fibril lean
  min: 0
  max: 180
  unit: deg
  note: 0 deg = gripping (along the curve), 180 deg = releasing; the two PDMS flap
    directions bracket this
- name: engagement slide
  min: 0.005
  max: 2.0
  unit: mm
  note: 5 µm per seta at biological scale; printed array needs a slide of order its
    fibril height
- name: fibril height
  min: 1.5
  max: 8.0
  unit: mm
  note: scaled from the 110 µm gecko seta
- name: fibril diameter
  min: 0.4
  max: 2.0
  unit: mm
  note: bending stiffness 3*r^4*E/(4*l^3) sets how much shear the array can take before
    it stands up and releases (Lin et al. 2022)
- name: normal preload
  min: null
  max: null
  unit: kPa
  note: preload raises array push-off force to saturation in the simulation; no absolute
    number given
- name: target shear stress on pad
  min: 370
  max: 2150
  unit: kPa
  note: 0.37 N over 1.0 mm2 array and 4.3 N over 200 mm2 toe; both are upper-bound
    biology, treat as a ceiling not a promise
- name: substrate roughness tolerance
  min: 0.0002
  max: 0.5
  unit: mm
  note: adhesion dips at a roughness matching the terminal feature and rises again
    on coarser walls, the reason a fibrillar pad still works on tile grout
- name: surface energy of counterface
  min: null
  max: null
  unit: mJ/m2
  note: higher counterface surface energy raised both push-off force and contact depth
    in the model; PDMS/SiO2 and glass are the tested pairings
references:
- doi: 10.1093/icb/42.6.1081
  arxiv: null
  title: Mechanisms of Adhesion in Geckos
  year: 2002
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
- doi: 10.1021/la403420f
  arxiv: null
  title: JKR Theory for the Stick–Slip Peeling and Adhesion Hysteresis of Gecko Mimetic
    Patterned Surfaces with a Smooth Glass Surface
  year: 2013
  resolved: true
- doi: 10.3390/cryst12020282
  arxiv: null
  title: Dynamic Simulation and Parameter Analysis of Contact Mechanics for Mimicking
    Geckos' Foot Setae Array
  year: 2022
  resolved: true
tags:
- adhere
- wipe
- scrape
- conform
confidence: 0.45
status: verified
restricted: false
notes: Overlaps blk_dense_bristle_field_transmitting_sustained_shear, blk_angled_bristle_array_anisotropic,
  blk_pre_shear_tuned_pad_stiffness and blk_normal_soft_shear_stiff_wiping_mount;
  adds the measured grip/release asymmetry (more than three orders of magnitude) and
  the preload-plus-slide engagement rule. print_scale_mm is a full fingertip face
  on a cobot finger, chosen because the effect here is bending friction that survives
  coarse scaling. Zhou et al. 2013 states explicitly that gecko-inspired dry adhesion
  beats vacuum suction, magnetic adsorption and velcro for climbing robots on rough
  surfaces, which is the argument for this mechanism class.
provenance:
  query: gecko setae directional adhesion mechanics
  seed: g017
  source: openalex
  worker: g017
  batch: 3
---

# Shear-loaded frictional adhesion stroke

Organism: Gekko gecko (tokay gecko), Gekkonidae.

Structure. The setal mat on a lamella is about a square millimetre of curved cantilevers whose tips only meet the wall when the foot is drawn backward, giving the pad a soft squeeze-in state and a stiff loaded state. A whole toe spreads the same mat over about 2 cm2.

Function. Turns the drag the gripper already produces during a wipe into holding force, so the pad carries load in shear instead of in squeeze; friction along the setal curvature is well above the normal adhesion.

Mechanism. Frictional adhesion: shearing along the setal curve flattens and stretches the spatular tips into contact while bending unloads the trailing ones, so pull-off force depends on the preload-and-slide history rather than contact area alone. Isolated arrays reached 0.37 N of friction over 1.0 mm2 and a single toe 4.3 N over 2 cm2, with lateral sliding required to develop the strong force. Run in reverse the same stroke peels the contacts out, which is what makes the pad reversible without vacuum.

Scale: organism 1 to 14 mm; proposed brick 25 to 90 mm.

Other print evidence (not FDM):
- Tilted PDMS microflaps whose adhesion rose after shearing along the tilt and fell after shearing against it, forming process unstated in abstract, Das et al. 2013

References:
- Mechanisms of Adhesion in Geckos (2002), doi:10.1093/icb/42.6.1081
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5
- JKR Theory for the Stick–Slip Peeling and Adhesion Hysteresis of Gecko Mimetic Patterned Surfaces with a Smooth Glass Surface (2013), doi:10.1021/la403420f
- Dynamic Simulation and Parameter Analysis of Contact Mechanics for Mimicking Geckos' Foot Setae Array (2022), doi:10.3390/cryst12020282

Notes. Overlaps blk_dense_bristle_field_transmitting_sustained_shear, blk_angled_bristle_array_anisotropic, blk_pre_shear_tuned_pad_stiffness and blk_normal_soft_shear_stiff_wiping_mount; adds the measured grip/release asymmetry (more than three orders of magnitude) and the preload-plus-slide engagement rule. print_scale_mm is a full fingertip face on a cobot finger, chosen because the effect here is bending friction that survives coarse scaling. Zhou et al. 2013 states explicitly that gecko-inspired dry adhesion beats vacuum suction, magnetic adsorption and velcro for climbing robots on rough surfaces, which is the argument for this mechanism class.
