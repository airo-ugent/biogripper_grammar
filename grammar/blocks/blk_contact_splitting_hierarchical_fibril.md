---
id: blk_contact_splitting_hierarchical_fibril
name: Contact-splitting hierarchical fibril skin
organism: Gekko gecko (tokay gecko), Gekkonidae
structure: 'Two levels of branching: a 110 µm seta ends in 100-1000 flat spatular
  tips near 200 nm, so one hair becomes hundreds of small independent contacts sharing
  one bendable shaft.'
function: Lets a pad made of stiff keratin behave as if it were far softer, conforming
  to rough and smooth walls under body weight, resisting fracture, and keeping neighbouring
  hairs from sticking to each other.
mechanism: 'JKR contact splitting: the pull-off force of one contact goes with tip
  radius R while contacts per unit area go with 1/R^2, so adhesive stress rises as
  the tip shrinks; the spatula''s equivalent JKR sphere is only about 0.13 µm. Bending
  of the shafts drops the effective modulus of the array to 10^3-10^4 kPa against
  1.3-2.5 GPa for the bulk beta-keratin, which is how a light preload buys real contact
  area on a rough wall. Increasing the fibril modulus in simulation lowered contact
  depth but barely changed maximum push-off force, so geometry, not material, carries
  the conformance.'
bio_scale_mm:
- 0.11
- 14.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Hierarchical seta mimics with designed morphologies in photoresin by direct laser
  lithography, adhesion and friction compared with natural setae, Tricinci et al.
  2017
- Artificial spatulae cut from glass fibres by focused ion beam, Xu 2013
actuation:
- passive
- host_jaw
parameters:
- name: terminal tip radius
  min: 0.2
  max: 0.6
  unit: mm
  note: FDM floor; biological equivalent JKR radius 0.00013 mm, so only the first
    hierarchy level prints
- name: primary fibril height
  min: 1.5
  max: 6.0
  unit: mm
  note: scaled from the 110 µm seta
- name: primary fibril diameter
  min: 0.4
  max: 1.5
  unit: mm
  note: adhesive stress per contact goes as 1/R, so print the smallest tip the nozzle
    allows
- name: hierarchy ratio
  min: 2
  max: 10
  unit: ratio
  note: spatulae per seta reported as 100-1000; at FDM scale a single flattened or
    forked tip is the reachable substitute
- name: array effective modulus
  min: 1000
  max: 10000
  unit: kPa
  note: target for the printed skin; PLA and PETG bulk sit near the 1.3-2.5 GPa beta-keratin
    end, TPU 95A below it
- name: pad patch area
  min: 100
  max: 2000
  unit: mm2
  note: from the 1.0 mm2 test array up to the 2 cm2 toe pad
- name: counterface roughness window
  min: 0.05
  max: 0.5
  unit: mm
  note: adhesion is worst when roughness matches the tip and improves on coarser walls,
    the reason a fibrillar pad still works on tile grout
- name: fibril pitch
  min: 0.8
  max: 3.0
  unit: mm
  note: close-packed flaps behave like a smooth surface and lose adhesion (Das et
    al. 2013), so do not print at maximum density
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
- doi: 10.1098/rsif.2014.0371
  arxiv: null
  title: Role of contact electrification and electrostatic interactions in gecko adhesion
  year: 2014
  resolved: true
- doi: 10.1021/la403420f
  arxiv: null
  title: JKR Theory for the Stick–Slip Peeling and Adhesion Hysteresis of Gecko Mimetic
    Patterned Surfaces with a Smooth Glass Surface
  year: 2013
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'Overlaps blk_gecko_setal_fibrillar_array and blk_gecko_setal_dry_adhesion_cast_skin;
  adds the contact-splitting design rule (adhesive stress goes as 1/tip radius, density
  as 1/R^2), the array-versus-bulk modulus contrast, and the warning from Das et al.
  2013 that maximum flap density behaves like a smooth surface. Honest limit: van
  der Waals adhesion needs sub-micron tips, unreachable in FDM, so a printed version
  of this card buys conformance on curved and concave cleaning surfaces rather than
  true stiction. Izadi et al. 2014 argues contact electrification, not van der Waals
  or capillarity, sets gecko adhesion strength; if that holds, a PLA or PETG fibril
  pad rubbing on plastic surfaces could out-perform the contact models, which is a
  cheap bench test worth logging.'
provenance:
  query: gecko setae directional adhesion mechanics
  seed: g017
  source: openalex
  worker: g017
  batch: 3
---

# Contact-splitting hierarchical fibril skin

Organism: Gekko gecko (tokay gecko), Gekkonidae.

Structure. Two levels of branching: a 110 µm seta ends in 100-1000 flat spatular tips near 200 nm, so one hair becomes hundreds of small independent contacts sharing one bendable shaft.

Function. Lets a pad made of stiff keratin behave as if it were far softer, conforming to rough and smooth walls under body weight, resisting fracture, and keeping neighbouring hairs from sticking to each other.

Mechanism. JKR contact splitting: the pull-off force of one contact goes with tip radius R while contacts per unit area go with 1/R^2, so adhesive stress rises as the tip shrinks; the spatula's equivalent JKR sphere is only about 0.13 µm. Bending of the shafts drops the effective modulus of the array to 10^3-10^4 kPa against 1.3-2.5 GPa for the bulk beta-keratin, which is how a light preload buys real contact area on a rough wall. Increasing the fibril modulus in simulation lowered contact depth but barely changed maximum push-off force, so geometry, not material, carries the conformance.

Scale: organism 0.11 to 14 mm; proposed brick 20 to 70 mm.

Other print evidence (not FDM):
- Hierarchical seta mimics with designed morphologies in photoresin by direct laser lithography, adhesion and friction compared with natural setae, Tricinci et al. 2017
- Artificial spatulae cut from glass fibres by focused ion beam, Xu 2013

References:
- Mechanisms of Adhesion in Geckos (2002), doi:10.1093/icb/42.6.1081
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5
- Approximating gecko setae via direct laser lithography (2017), doi:10.1088/1361-665x/aa9e5f
- Dynamic Simulation and Parameter Analysis of Contact Mechanics for Mimicking Geckos' Foot Setae Array (2022), doi:10.3390/cryst12020282
- Role of contact electrification and electrostatic interactions in gecko adhesion (2014), doi:10.1098/rsif.2014.0371
- JKR Theory for the Stick–Slip Peeling and Adhesion Hysteresis of Gecko Mimetic Patterned Surfaces with a Smooth Glass Surface (2013), doi:10.1021/la403420f

Notes. Overlaps blk_gecko_setal_fibrillar_array and blk_gecko_setal_dry_adhesion_cast_skin; adds the contact-splitting design rule (adhesive stress goes as 1/tip radius, density as 1/R^2), the array-versus-bulk modulus contrast, and the warning from Das et al. 2013 that maximum flap density behaves like a smooth surface. Honest limit: van der Waals adhesion needs sub-micron tips, unreachable in FDM, so a printed version of this card buys conformance on curved and concave cleaning surfaces rather than true stiction. Izadi et al. 2014 argues contact electrification, not van der Waals or capillarity, sets gecko adhesion strength; if that holds, a PLA or PETG fibril pad rubbing on plastic surfaces could out-perform the contact models, which is a cheap bench test worth logging.
