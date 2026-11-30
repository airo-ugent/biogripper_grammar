---
id: blk_vascularly_tuned_pad_curvature_and
name: Vascularly tuned pad curvature and stiffness
organism: Tree frogs (Hylidae/Rhacophoridae), dermis of the toe pad and digit
structure: The pad interior between the terminal phalanx and the ventral epidermis
  is heavily vascularised and carries a deformable lymph space, plus collagen tethers
  that link bone to the ventral basement membrane with low lateral connectivity; a
  cartilaginous intercalary element sits between the terminal and subterminal phalanx.
function: Lets the animal change, per toe, how the pad sits on the surface - its curvature,
  its stiffness and how load spreads through it - during reach, load and detachment,
  instead of relying on one fixed passive compliance.
mechanism: Langowski et al. argue from the morphology that varying blood pressure
  can actively modify pad curvature and pad stiffness, and that the low lateral connectivity
  of the collagen network makes the pad soft in dorso-ventral compression and in lateral
  extension while transmitting shear to the skeleton. The intercalary element adds
  digit flexibility and axial rotation of the terminal phalanx, which is how the pad
  gets aligned before friction does the work. This is presented as a hypothesis supported
  by structure, not by direct measurement.
bio_scale_mm:
- 2.5
- 4.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- passive
- host_jaw
parameters:
- name: pad curvature radius, unloaded
  min: 0.72
  max: 5.81
  unit: mm
  note: juveniles to adults, L. caerulea (Langowski 2018); the tunable quantity a
    fluid chamber would swing between
- name: pad diameter
  min: 1.2
  max: 3.6
  unit: mm
  note: range across the species surveyed (Chakraborti dp 1.2-1.5, Ba-Omar 2.47-2.81,
    geometric model dp 3.6) in Langowski 2018
- name: pad projected area
  min: 0.82
  max: 4.7
  unit: mm2
  note: single-pad areas reported for several species (Langowski 2018)
- name: pad effective modulus
  min: 0.004
  max: 0.025
  unit: GPa
  note: 4-25 kPa (Barnes 2011); 'ca. 20 kPa' in Langowski 2018 - the band a pressurised
    pad should sweep through
- name: contact area scaling with body mass
  min: 0.68
  max: 0.68
  unit: exponent
  note: 'A ~ m^0.68 (Langowski 2018): contact area, not pressure, is what the animal
    grows - size a printed pad by required contact area'
- name: chamber wall thickness
  min: 0.4
  max: 1.2
  unit: mm
  note: my proposal for a printed TPU bladder under the friction skin; no source value
references:
- doi: 10.1186/s12983-018-0273-x
  arxiv: null
  title: 'Tree frog attachment: mechanisms, challenges, and perspectives'
  year: 2018
  resolved: true
- doi: 10.1007/s00359-011-0658-1
  arxiv: null
  title: Elastic modulus of tree frog adhesive toe pads
  year: 2011
  resolved: true
tags:
- conform
- stiffen
- adhere
- wipe
- reach
confidence: 0.4
status: verified
restricted: false
notes: 'Not in the library: existing pad bricks (pad_plain, blk_lateral_confinement_ring_for_soft_pad,
  ''Cast silicone pad in printed mould'') are all passively compliant; this card is
  about SWITCHING pad curvature and stiffness with an internal fluid pressure, which
  is the frog''s answer to ''stick when loaded, release when detached'' without vacuum.
  Caveat stated on the card face: Langowski et al. present vascular control of curvature/stiffness
  as a hypothesis inferred from morphology, and the dermal nerve plexus / smooth-muscle
  gland story is contested in the same text. So the mechanism is not demonstrated,
  and nothing was printed by any source here. Confidence 0.4, and the class''s FDM-evidence
  requirement is unmet: would need a printed TPU pad with an internal chamber measured
  for curvature and contact-area change versus pressure.'
provenance:
  query: tree frog toe pad friction
  seed: g018
  source: openalex
  worker: g018
  batch: 3
---

# Vascularly tuned pad curvature and stiffness

Organism: Tree frogs (Hylidae/Rhacophoridae), dermis of the toe pad and digit.

Structure. The pad interior between the terminal phalanx and the ventral epidermis is heavily vascularised and carries a deformable lymph space, plus collagen tethers that link bone to the ventral basement membrane with low lateral connectivity; a cartilaginous intercalary element sits between the terminal and subterminal phalanx.

Function. Lets the animal change, per toe, how the pad sits on the surface - its curvature, its stiffness and how load spreads through it - during reach, load and detachment, instead of relying on one fixed passive compliance.

Mechanism. Langowski et al. argue from the morphology that varying blood pressure can actively modify pad curvature and pad stiffness, and that the low lateral connectivity of the collagen network makes the pad soft in dorso-ventral compression and in lateral extension while transmitting shear to the skeleton. The intercalary element adds digit flexibility and axial rotation of the terminal phalanx, which is how the pad gets aligned before friction does the work. This is presented as a hypothesis supported by structure, not by direct measurement.

Scale: organism 2.5 to 4 mm; proposed brick 25 to 60 mm.

References:
- Tree frog attachment: mechanisms, challenges, and perspectives (2018), doi:10.1186/s12983-018-0273-x
- Elastic modulus of tree frog adhesive toe pads (2011), doi:10.1007/s00359-011-0658-1

Notes. Not in the library: existing pad bricks (pad_plain, blk_lateral_confinement_ring_for_soft_pad, 'Cast silicone pad in printed mould') are all passively compliant; this card is about SWITCHING pad curvature and stiffness with an internal fluid pressure, which is the frog's answer to 'stick when loaded, release when detached' without vacuum. Caveat stated on the card face: Langowski et al. present vascular control of curvature/stiffness as a hypothesis inferred from morphology, and the dermal nerve plexus / smooth-muscle gland story is contested in the same text. So the mechanism is not demonstrated, and nothing was printed by any source here. Confidence 0.4, and the class's FDM-evidence requirement is unmet: would need a printed TPU pad with an internal chamber measured for curvature and contact-area change versus pressure.
