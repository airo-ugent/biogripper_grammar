---
id: blk_acetabular_protuberance_sucker_valve
name: Acetabular protuberance sucker valve
organism: Octopus vulgaris (common octopus), sucker acetabulum
structure: The upper cup of the sucker is an ellipsoidal chamber flattened at the
  poles whose roof carries a large central protuberance; that protuberance fills nearly
  80% of the enclosed free volume and ends a few millimetres above the constricted
  orifice to the infundibulum. The disk-like infundibulum below it changes from conical
  to completely flat when the sucker attaches, while the acetabular shape stays almost
  unchanged.
function: 'It lets the animal hold rock, shell or prey for long periods without muscle
  effort: once the sucker has pulled vacuum, the protuberance caps the orifice and
  the sealed geometry, not continued contraction, carries the load. Release has to
  open that internal valve first, which is why puncturing the cavity collapses the
  holding force.'
mechanism: Radial muscle contraction thins the wall and enlarges the cavity; the cohesive
  water trapped inside resists that expansion and goes into tension, so internal pressure
  falls by up to 0.268 MPa below ambient. The enlarged cavity pulls the protuberance
  down onto the side walls of the orifice, closing it and splitting the water into
  two compartments, a torus in the acetabulum around the protuberance and a lens between
  the protuberance underside and the substrate. Under peel load the acetabulum keeps
  that configuration, so the pressure difference survives until the valve is forced
  open.
bio_scale_mm:
- 2.0
- 40.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Anchoring module with a hard vacuum-containing shell over a soft conformable skirt,
  Ecoflex 00-30 and Dragon Skin 00-10 silicone cast from moulds printed on a Projet
  HD 3000 powder printer, Sareh 2017
actuation:
- vacuum
- pneumatic
- hydraulic
- passive
parameters:
- name: sucker diameter
  min: 2
  max: 40
  unit: mm
  note: O. vulgaris arm, distal to proximal suckers (Tramacere 2014)
- name: protuberance fill fraction of acetabular free volume
  min: 0.7
  max: 0.8
  unit: fraction
  note: MRI of non-altered tissue, 'fills almost up to 80%' (Tramacere 2013)
- name: clearance protuberance underside to orifice wall
  min: 1
  max: 5
  unit: mm
  note: source states 'few millimetres' (Tramacere 2013)
- name: pressure held below ambient
  min: 0.1
  max: 0.268
  unit: MPa
  note: suction efficiency quoted for octopus suckers (Tramacere 2013, 2014)
- name: orifice diameter / acetabulum diameter
  min: null
  max: null
  unit: ratio
  note: constricted orifice described but never measured; key template variable
- name: printed valve-to-lip seat clearance
  min: 0.2
  max: 1.0
  unit: mm
  note: 'proposed: interference a rigid printed boss can hold against a TPU orifice
    lip'
references:
- doi: 10.1371/journal.pone.0065074
  arxiv: null
  title: The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers
  year: 2013
  resolved: true
- doi: 10.1093/icb/42.6.1146
  arxiv: null
  title: The Structure and Adhesive Mechanism of Octopus Suckers
  year: 2002
  resolved: true
- doi: 10.1002/aisy.201900154
  arxiv: null
  title: New Insights on the Control and Function of Octopus Suckers
  year: 2020
  resolved: true
- doi: 10.1098/rsif.2017.0395
  arxiv: null
  title: 'Anchoring like octopus: biologically inspired soft artificial sucker'
  year: 2017
  resolved: true
tags:
- adhere
- lock
- capture
- conform
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps blk_octopus_sucker_doming_adhesion_pad and blk_cephalopod_sucker_rim_seal
  (both in the library) but adds the internal valve geometry and its measured numbers
  (80% volume fill, mm-scale clearance to the orifice, two trapped water compartments),
  plus the in vivo evidence that the acetabulum keeps its shape under peel load and
  the puncture experiment showing the seal, not skin adhesion, carries the force.
  Print idea: a TPU cup with a PETG/PLA boss that seats on an internal ring lip, charged
  by a squeeze or a small pump and then held with zero power; a deliberate vent past
  the boss becomes the release stroke. Main doubt: FDM layers are not airtight, so
  the chamber needs an infill-sealing pass, a thin printed liner or potting, and the
  valve has to seal against a compliant lip rather than a rigid one. Print scale 25-45
  mm chosen as a cobot fingertip pad; the only robotic version in this seed (Sareh
  2017) reports no cup diameter, only a 40 mm sensing range, so the number is ours,
  not the source''s.'
provenance:
  query: octopus sucker infundibulum structure
  seed: b033
  source: openalex
  worker: b033
  batch: 3
---

# Acetabular protuberance sucker valve

Organism: Octopus vulgaris (common octopus), sucker acetabulum.

Structure. The upper cup of the sucker is an ellipsoidal chamber flattened at the poles whose roof carries a large central protuberance; that protuberance fills nearly 80% of the enclosed free volume and ends a few millimetres above the constricted orifice to the infundibulum. The disk-like infundibulum below it changes from conical to completely flat when the sucker attaches, while the acetabular shape stays almost unchanged.

Function. It lets the animal hold rock, shell or prey for long periods without muscle effort: once the sucker has pulled vacuum, the protuberance caps the orifice and the sealed geometry, not continued contraction, carries the load. Release has to open that internal valve first, which is why puncturing the cavity collapses the holding force.

Mechanism. Radial muscle contraction thins the wall and enlarges the cavity; the cohesive water trapped inside resists that expansion and goes into tension, so internal pressure falls by up to 0.268 MPa below ambient. The enlarged cavity pulls the protuberance down onto the side walls of the orifice, closing it and splitting the water into two compartments, a torus in the acetabulum around the protuberance and a lens between the protuberance underside and the substrate. Under peel load the acetabulum keeps that configuration, so the pressure difference survives until the valve is forced open.

Scale: organism 2 to 40 mm; proposed brick 25 to 45 mm.

Other print evidence (not FDM):
- Anchoring module with a hard vacuum-containing shell over a soft conformable skirt, Ecoflex 00-30 and Dragon Skin 00-10 silicone cast from moulds printed on a Projet HD 3000 powder printer, Sareh 2017

References:
- The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers (2013), doi:10.1371/journal.pone.0065074
- The Structure and Adhesive Mechanism of Octopus Suckers (2002), doi:10.1093/icb/42.6.1146
- New Insights on the Control and Function of Octopus Suckers (2020), doi:10.1002/aisy.201900154
- Anchoring like octopus: biologically inspired soft artificial sucker (2017), doi:10.1098/rsif.2017.0395

Notes. Overlaps blk_octopus_sucker_doming_adhesion_pad and blk_cephalopod_sucker_rim_seal (both in the library) but adds the internal valve geometry and its measured numbers (80% volume fill, mm-scale clearance to the orifice, two trapped water compartments), plus the in vivo evidence that the acetabulum keeps its shape under peel load and the puncture experiment showing the seal, not skin adhesion, carries the force. Print idea: a TPU cup with a PETG/PLA boss that seats on an internal ring lip, charged by a squeeze or a small pump and then held with zero power; a deliberate vent past the boss becomes the release stroke. Main doubt: FDM layers are not airtight, so the chamber needs an infill-sealing pass, a thin printed liner or potting, and the valve has to seal against a compliant lip rather than a rigid one. Print scale 25-45 mm chosen as a cobot fingertip pad; the only robotic version in this seed (Sareh 2017) reports no cup diameter, only a 40 mm sensing range, so the number is ours, not the source's.
