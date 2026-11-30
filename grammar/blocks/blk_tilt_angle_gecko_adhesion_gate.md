---
id: blk_tilt_angle_gecko_adhesion_gate
name: Tilt-angle gecko adhesion gate
organism: Gekko gecko (tokay gecko), Gekkonidae
structure: Each toe carries about twenty rows of keratinised lamellae and each lamella
  a setal array, so a seta is a 110 µm long, 4-6 µm wide hair leaning distally and
  splitting into 100-1000 flat terminal spatulae. The array is a mat of pre-bent cantilevers,
  not an upright brush.
function: The lean makes the pad grip hard when the foot is drawn toward the body
  and let go almost free when it pushes off, so millions of hairs cycle in about 15
  ms without a release muscle.
mechanism: Adhesion needs flat spatular contact, which only exists while the shaft
  lies near-parallel to the substrate; raising the shaft angle to 30 deg makes a seta
  detach spontaneously. Between gripping and releasing directions the lateral friction
  and normal adhesion of one seta change by more than three orders of magnitude, and
  the tilt of an artificial fibril array moves adhesion strength across about two
  orders of magnitude. A light normal preload plus roughly 5 µm of backward shear
  loads every spatula, so shear rather than squeeze carries the grip.
bio_scale_mm:
- 1.0
- 14.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Tilted asymmetric PDMS microflaps in two densities sheared against smooth SiO2 in
  a modified surface force apparatus, forming process unstated in abstract, Das et
  al. 2013
- Artificial gecko setae in photoresin built by direct laser lithography, several
  designed setal morphologies compared against the natural counterpart, Tricinci et
  al. 2017
- Glass-fibre artificial spatulae milled with a focused ion beam and pulled off in
  an AFM, Xu 2013
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: fibril shaft tilt to substrate
  min: 0
  max: 45
  unit: deg
  note: single seta detaches at 30 deg (Autumn 2002; Zhou et al. 2013); print pre-tilted
    10-20 deg so jaw closure drives it toward grip
- name: fibril height
  min: 1.5
  max: 8.0
  unit: mm
  note: gecko seta 0.11 mm; scaled up until a 0.4 mm nozzle can still hold the lean
- name: fibril diameter
  min: 0.4
  max: 2.0
  unit: mm
  note: gecko seta 0.004-0.006 mm; lateral stiffness goes as d^4/l^3 versus axial
    d^2/l, so diameter sets the grip/release asymmetry (Lin et al. 2022)
- name: fibril pitch
  min: 0.8
  max: 4.0
  unit: mm
  note: keep pitch above twice the diameter so printed tips neither fuse in the printer
    nor self-mat
- name: engagement shear slide
  min: 0.005
  max: 1.0
  unit: mm
  note: 5 µm at setal scale gave 200 µN per seta; on a printed array the equivalent
    stroke is a fraction of a fibril height
- name: normal preload
  min: null
  max: null
  unit: kPa
  note: 'sources give preload qualitatively only: push-off force of a modelled setal
    array grows with preload then saturates (Lin et al. 2022)'
- name: array effective modulus
  min: 1000
  max: 10000
  unit: kPa
  note: measured for the gecko setal array against 1.3-2.5 GPa bulk beta-keratin,
    i.e. an order-of-magnitude softening bought by geometry alone
- name: pad area
  min: 200
  max: 2000
  unit: mm2
  note: one tokay toe tested over about 2 cm2 gave 4.3 N lateral force; a 1-2 cm2
    printed patch is the matching brick size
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
- doi: 10.1088/1361-665x/aa9e5f
  arxiv: null
  title: Approximating gecko setae via direct laser lithography
  year: 2017
  resolved: true
- doi: 10.3390/cryst12020282
  arxiv: null
  title: Dynamic Simulation and Parameter Analysis of Contact Mechanics for Mimicking
    Geckos' Foot Setae Array
  year: 2022
  resolved: true
tags:
- adhere
- lock
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'Overlaps blk_gecko_directional_micro_wedge_traction and blk_gecko_setal_fibrillar_array:
  what this card adds is the tilt/detachment numbers (30 deg gate, two orders of magnitude
  versus tilt, d^4/l^3 lateral stiffness) that a template can be swept over. print_scale_mm
  chosen from the gecko toe contact patch (about 2 cm2, so 14 mm across) shrunk to
  a single fingertip face that still fits a 0.4 mm nozzle fibril field. FDM GATE NOT
  MET by this seed: no hit prints by filament, so the directional effect at FDM scale
  rests on bending friction and tip interlock, not van der Waals contact; expect traction,
  not true adhesion, hence confidence 0.35.'
provenance:
  query: gecko setae directional adhesion mechanics
  seed: g017
  source: openalex
  worker: g017
  batch: 3
---

# Tilt-angle gecko adhesion gate

Organism: Gekko gecko (tokay gecko), Gekkonidae.

Structure. Each toe carries about twenty rows of keratinised lamellae and each lamella a setal array, so a seta is a 110 µm long, 4-6 µm wide hair leaning distally and splitting into 100-1000 flat terminal spatulae. The array is a mat of pre-bent cantilevers, not an upright brush.

Function. The lean makes the pad grip hard when the foot is drawn toward the body and let go almost free when it pushes off, so millions of hairs cycle in about 15 ms without a release muscle.

Mechanism. Adhesion needs flat spatular contact, which only exists while the shaft lies near-parallel to the substrate; raising the shaft angle to 30 deg makes a seta detach spontaneously. Between gripping and releasing directions the lateral friction and normal adhesion of one seta change by more than three orders of magnitude, and the tilt of an artificial fibril array moves adhesion strength across about two orders of magnitude. A light normal preload plus roughly 5 µm of backward shear loads every spatula, so shear rather than squeeze carries the grip.

Scale: organism 1 to 14 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- Tilted asymmetric PDMS microflaps in two densities sheared against smooth SiO2 in a modified surface force apparatus, forming process unstated in abstract, Das et al. 2013
- Artificial gecko setae in photoresin built by direct laser lithography, several designed setal morphologies compared against the natural counterpart, Tricinci et al. 2017
- Glass-fibre artificial spatulae milled with a focused ion beam and pulled off in an AFM, Xu 2013

References:
- Mechanisms of Adhesion in Geckos (2002), doi:10.1093/icb/42.6.1081
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5
- JKR Theory for the Stick–Slip Peeling and Adhesion Hysteresis of Gecko Mimetic Patterned Surfaces with a Smooth Glass Surface (2013), doi:10.1021/la403420f
- Approximating gecko setae via direct laser lithography (2017), doi:10.1088/1361-665x/aa9e5f
- Dynamic Simulation and Parameter Analysis of Contact Mechanics for Mimicking Geckos' Foot Setae Array (2022), doi:10.3390/cryst12020282

Notes. Overlaps blk_gecko_directional_micro_wedge_traction and blk_gecko_setal_fibrillar_array: what this card adds is the tilt/detachment numbers (30 deg gate, two orders of magnitude versus tilt, d^4/l^3 lateral stiffness) that a template can be swept over. print_scale_mm chosen from the gecko toe contact patch (about 2 cm2, so 14 mm across) shrunk to a single fingertip face that still fits a 0.4 mm nozzle fibril field. FDM GATE NOT MET by this seed: no hit prints by filament, so the directional effect at FDM scale rests on bending friction and tip interlock, not van der Waals contact; expect traction, not true adhesion, hence confidence 0.35.
