---
id: blk_elephant_digital_cushion_compartment
name: Elephant digital cushion compartment lattice
organism: Loxodonta africana (African elephant), Elephantidae generally
structure: The palmar/plantar side of the foot carries a thick subcutaneous cushion
  built from sheets and strands of fibrous connective tissue. Those walls close large
  metacarpal and digital compartments that are subdivided into smaller adipose-filled
  chambers, sandwiched between the foot bones and the thick sole skin.
function: The cushion distributes body weight across a wide contact area during stance
  and stores or absorbs mechanical energy from each step. It is also richly vascularised
  and innervated, so the same tissue reports substrate contact to the animal.
mechanism: 'Axial load squeezes the fat-filled chambers against their closed collagen
  walls, and measured internal chamber pressure rises above the pressure at the sole
  surface, so the pad bulges sideways and enlarges contact instead of letting one
  spot carry the load. The fibre sheets act like ply in a reinforced pressure vessel:
  compliant in compression, nearly inextensible in tension. Because the tissue is
  viscoelastic, stiffness and hysteresis grow with loading rate.'
bio_scale_mm:
- 150.0
- 300.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: cushion thickness
  min: 6
  max: 20
  unit: mm
  note: proposed for a 45-90 mm printed pad; the seed's sources give no dimension
- name: septal wall thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed single-wall FDM gauge; source reports sheets and strands, not thickness
- name: large compartment span
  min: 8
  max: 25
  unit: mm
  note: first tier (metacarpal/digital compartments), Weissengruber 2006
- name: sub-chamber cell size
  min: 2
  max: 8
  unit: mm
  note: second tier inside each compartment; the two-tier hierarchy is the elephant-specific
    part
- name: wall orientation to load axis
  min: 0
  max: 90
  unit: deg
  note: sweep the fibre directions; walls carry tension, so orientation sets the deflected
    shape
- name: number of compartment tiers
  min: 1
  max: 3
  unit: count
  note: source describes two tiers in the elephant cushion
- name: internal to surface pressure ratio
  min: 1
  max: null
  unit: ratio
  note: 'Warner 2014: internal cushion pressures exceeded palmar surface pressures
    in the same region; no ratio reported'
- name: contact layer thickness
  min: 1.5
  max: 5
  unit: mm
  note: analogue of the thick sole skin; propose a dense-skin or stiffer PETG outer
    layer
references:
- doi: 10.1111/j.1469-7580.2006.00648.x
  arxiv: null
  title: The structure of the cushions in the feet of African elephants (Loxodonta
    africana)
  year: 2006
  resolved: true
- doi: 10.7287/peerj.preprints.231v1
  arxiv: null
  title: Regional variation in digital cushion pressure in the forefeet of horses
    and elephants.
  year: 2014
  resolved: true
- doi: 10.1371/journal.pone.0155223
  arxiv: null
  title: Housing and Demographic Risk Factors Impacting Foot and Musculoskeletal Health
    in African Elephants [Loxodonta africana] and Asian Elephants [Elephas maximus]
    in North American Zoos
  year: 2016
  resolved: true
- doi: 10.17509/ajse.v1i3.37738
  arxiv: null
  title: 'An Elephant Foot Analogy: Design and Development of Landing Gear'
  year: 2021
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.62
status: merged
restricted: false
notes: 'Overlap: blk_heel_pad_compartmented_lattice (merged into pad_plain), blk_heel_pad_closed_cell_septal_mesh,
  blk_fingertip_pulp_septal_compartment_pad, blk_cat_paw_pad_two_layer_lattice_cushion.
  Adds the elephant evidence: a measured two-tier hierarchy, Warner 2014''s direct
  evidence that internal chamber pressure exceeds contact-surface pressure, and the
  bone-anchored upper boundary. No source in this seed printed anything, so both evidence
  lists are empty and confidence is a geometry-only transfer. bio_scale_mm is my inference
  of whole-pad span for a several-tonne animal; no source dimension is given. print_scale_mm
  chosen to sit in the library''s existing tip-pad family. Swamy 2021 is a thin landing-gear
  study with no geometry and no process, kept only as a design precedent. Doubt: adipose
  tissue behaves as a sealed fluid-like filler, so a printed lattice with open voids
  will be more compliant and less pressure-generating unless the chambers are actually
  closed.'
provenance:
  query: elephant foot pad structure
  seed: z004
  source: openalex
  worker: z004
  batch: 2
---

# Elephant digital cushion compartment lattice

Organism: Loxodonta africana (African elephant), Elephantidae generally.

Structure. The palmar/plantar side of the foot carries a thick subcutaneous cushion built from sheets and strands of fibrous connective tissue. Those walls close large metacarpal and digital compartments that are subdivided into smaller adipose-filled chambers, sandwiched between the foot bones and the thick sole skin.

Function. The cushion distributes body weight across a wide contact area during stance and stores or absorbs mechanical energy from each step. It is also richly vascularised and innervated, so the same tissue reports substrate contact to the animal.

Mechanism. Axial load squeezes the fat-filled chambers against their closed collagen walls, and measured internal chamber pressure rises above the pressure at the sole surface, so the pad bulges sideways and enlarges contact instead of letting one spot carry the load. The fibre sheets act like ply in a reinforced pressure vessel: compliant in compression, nearly inextensible in tension. Because the tissue is viscoelastic, stiffness and hysteresis grow with loading rate.

Scale: organism 150 to 300 mm; proposed brick 45 to 90 mm.

References:
- The structure of the cushions in the feet of African elephants (Loxodonta africana) (2006), doi:10.1111/j.1469-7580.2006.00648.x
- Regional variation in digital cushion pressure in the forefeet of horses and elephants. (2014), doi:10.7287/peerj.preprints.231v1
- Housing and Demographic Risk Factors Impacting Foot and Musculoskeletal Health in African Elephants [Loxodonta africana] and Asian Elephants [Elephas maximus] in North American Zoos (2016), doi:10.1371/journal.pone.0155223
- An Elephant Foot Analogy: Design and Development of Landing Gear (2021), doi:10.17509/ajse.v1i3.37738

Notes. Overlap: blk_heel_pad_compartmented_lattice (merged into pad_plain), blk_heel_pad_closed_cell_septal_mesh, blk_fingertip_pulp_septal_compartment_pad, blk_cat_paw_pad_two_layer_lattice_cushion. Adds the elephant evidence: a measured two-tier hierarchy, Warner 2014's direct evidence that internal chamber pressure exceeds contact-surface pressure, and the bone-anchored upper boundary. No source in this seed printed anything, so both evidence lists are empty and confidence is a geometry-only transfer. bio_scale_mm is my inference of whole-pad span for a several-tonne animal; no source dimension is given. print_scale_mm chosen to sit in the library's existing tip-pad family. Swamy 2021 is a thin landing-gear study with no geometry and no process, kept only as a design precedent. Doubt: adipose tissue behaves as a sealed fluid-like filler, so a printed lattice with open voids will be more compliant and less pressure-generating unless the chambers are actually closed.
