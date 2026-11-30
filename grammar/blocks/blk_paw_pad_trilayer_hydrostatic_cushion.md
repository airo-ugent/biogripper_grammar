---
id: blk_paw_pad_trilayer_hydrostatic_cushion
name: Paw pad trilayer hydrostatic cushion
organism: Canis lupus familiaris (domestic dog, German shepherd in the companion studies)
structure: 'The ground-facing pad is a stack of three tissues: a thick stratified
  epithelium whose underside is thrown up into conical dermal papillae, a dermis below
  it, and a subcutaneous layer at the bottom. The epithelium and its papillae behave
  as one structured upper element, and the dermis together with the subcutis behaves
  as one deep bulk.'
function: It takes the repeated impact of a running digitigrade animal, holding stress
  inside the soft tissue down while still carrying body weight between footfalls.
  Part of the impact energy is stored and given back rather than only dissipated,
  so the pad returns some of what the animal paid out on landing.
mechanism: In finite-element compression the structured upper layer spread load so
  that von Mises stress came out nearly uniform across it, with no internal point
  carrying a peak, and it kept attenuating over impact speeds of 0.05 to 0.4 m/s.
  Below it the dermis plus subcutis is a confined near-incompressible bulk, so pressing
  one region pushes the whole bulk and the pad responds hydrostatically (storing,
  releasing and dissipating) instead of by fibre bending alone. Shape governs the
  first part of the compression stroke and the viscoelastic tissue governs the later
  load-bearing part, which is why the layers only satisfy the requirement as a set.
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- hydraulic
parameters:
- name: impact velocity band attenuated
  min: 0.05
  max: 0.4
  unit: m/s
  note: 'source-reported: range over which the epidermis layer attenuated ground impact
    in the 2017 finite-element model'
- name: layer count in stack
  min: 2
  max: 3
  unit: layers
  note: biology is epithelium / dermis / subcutis; a printed pad may merge the two
    deep layers into one core, which is still the functional pair (spread layer over
    confined bulk)
- name: upper structured layer thickness (printed)
  min: 1.5
  max: 4
  unit: mm
  note: my proposal; no source gives a tissue thickness
- name: confined core thickness (printed)
  min: 4
  max: 12
  unit: mm
  note: my proposal; must be deep enough to bulge without the skin touching the rigid
    backing
- name: skin-to-core stiffness ratio
  min: 3
  max: 10
  unit: ratio
  note: my proposal to get the stress-equalising skin; the sources give the layer
    order and the uniform-stress outcome, not a modulus ratio
- name: free bulge edge as fraction of footprint
  min: 0.0
  max: 0.3
  unit: fraction
  note: 'printed route to a hydrostatic response: confine the core under the skin
    everywhere except a small relief margin it can bulge toward; 0 is the fully sealed
    chamber'
- name: pad footprint (printed)
  min: 15
  max: 40
  unit: mm
  note: brick scale for one cobot fingertip; the sources report no pad dimensions
- name: design target for outer layer
  min: null
  max: null
  unit: null
  note: the source's criterion is a flat von Mises field in the outer layer, not a
    lowest peak stress; read it off a simulation or a translucent coupon rather than
    from a stiffness number
references:
- doi: 10.1242/bio.024828
  arxiv: null
  title: How does paw pad of canine attenuate ground impacts? A multi-layer cushion
    system
  year: 2017
  resolved: true
- doi: 10.7287/peerj.preprints.2340v1
  arxiv: null
  title: 'How does paw pad of Canine attenuate ground impacts: a micromechanical finite
    element study'
  year: 2016
  resolved: true
- doi: 10.3390/app16052378
  arxiv: null
  title: Effects of Canine Paw Pad Morphology on Nonlinear Mechanical Behavior and
    Cushioning Performance
  year: 2026
  resolved: true
- doi: 10.1111/j.1469-7580.2006.00648.x
  arxiv: null
  title: The structure of the cushions in the feet of African elephants (Loxodonta
    africana)
  year: 2006
  resolved: true
tags:
- conform
- grasp
- wipe
- stiffen
confidence: 0.6
status: merged
restricted: false
notes: 'OVERLAP, stated plainly: the two canine mechanisms in this seed are already
  in the library from batch-01 seed s053 - blk_dog_pad_honeycomb_with_papillae_cones
  (references 10.7287/peerj.preprints.2340v1, confidence 0.5) and blk_dog_pad_flared_height_profile
  (references 10.3390/app16052378, confidence 0.85) - so I did not re-card either.
  What this card adds over them is 10.1242/bio.024828, which no card in the repo cites,
  and the 0.05-0.4 m/s attenuation band that the honeycomb card carries as a null-valued
  parameter because its abstract gave no number. Also new relative to those two: the
  outer layer is described as levelling stress (uniform von Mises) rather than only
  softening, and the deep layer as a hydrostatic store/release/dissipate system, which
  is a stacking rule, not a texture or a profile. Further overlap: blk_ostrich_toe_pad_trilayer_stack
  (skin/fascia/cushion graded outside-in, and that card already notes the same epithelium-dermis-subcutis
  order in the cat paw), blk_cat_paw_pad_two_layer_lattice_cushion (shell over TPMS
  core with shear-thickening infill, printed by an unstated additive process), blk_fluid_filled_digital_pulp_cushion
  (incompressible core, hydraulic variant), blk_two_layer_dermis_stiffness_segregation,
  blk_heel_pad_compartmented_lattice; it belongs to the pad_plain / pad_pocket tip
  family. The elephant reference is from the neighbouring seed z004''s hit file, which
  appeared in my search results; I saw only its abstract, and I cite it for one claim:
  a large-animal plantar cushion is built as fibrous sheets and strands enclosing
  adipose-filled chambers that distribute, store and absorb load, i.e. the confined-bulk-plus-septation
  idea carried at weight-bearing scale. Printability doubt: the biological deep layer
  works because it is a sealed, water-rich bulk, and a leak-tight sealed chamber in
  FDM TPU is the weak link, so the recommended realisation is a passive confined-core
  or closed-cell variant (dense skin over low-infill core, no external fluid), with
  hydraulic listed only for that chambered option. Scale doubt: bio_scale_mm [15,45]
  is my estimate for a dog''s principal digital and metacarpal pads - none of these
  abstracts reports a pad dimension; print_scale_mm is a fingertip pad chosen to sit
  inside the existing 8-30 mm tip family. Confidence 0.6 is for the stack as geometry;
  the uniform-stress and hydrostatic claims are finite-element output, not measurements,
  and nothing in any of these four sources was printed, so both evidence lists are
  empty. Abstract-only card: no hit in this seed carried a text_file or oa_url, so
  no full text was read. No embedded instructions in any tool output.'
provenance:
  query: canine digital pad structure
  seed: z005
  source: crossref
  worker: z005
  batch: 2
---

# Paw pad trilayer hydrostatic cushion

Organism: Canis lupus familiaris (domestic dog, German shepherd in the companion studies).

Structure. The ground-facing pad is a stack of three tissues: a thick stratified epithelium whose underside is thrown up into conical dermal papillae, a dermis below it, and a subcutaneous layer at the bottom. The epithelium and its papillae behave as one structured upper element, and the dermis together with the subcutis behaves as one deep bulk.

Function. It takes the repeated impact of a running digitigrade animal, holding stress inside the soft tissue down while still carrying body weight between footfalls. Part of the impact energy is stored and given back rather than only dissipated, so the pad returns some of what the animal paid out on landing.

Mechanism. In finite-element compression the structured upper layer spread load so that von Mises stress came out nearly uniform across it, with no internal point carrying a peak, and it kept attenuating over impact speeds of 0.05 to 0.4 m/s. Below it the dermis plus subcutis is a confined near-incompressible bulk, so pressing one region pushes the whole bulk and the pad responds hydrostatically (storing, releasing and dissipating) instead of by fibre bending alone. Shape governs the first part of the compression stroke and the viscoelastic tissue governs the later load-bearing part, which is why the layers only satisfy the requirement as a set.

Scale: organism 15 to 45 mm; proposed brick 15 to 40 mm.

References:
- How does paw pad of canine attenuate ground impacts? A multi-layer cushion system (2017), doi:10.1242/bio.024828
- How does paw pad of Canine attenuate ground impacts: a micromechanical finite element study (2016), doi:10.7287/peerj.preprints.2340v1
- Effects of Canine Paw Pad Morphology on Nonlinear Mechanical Behavior and Cushioning Performance (2026), doi:10.3390/app16052378
- The structure of the cushions in the feet of African elephants (Loxodonta africana) (2006), doi:10.1111/j.1469-7580.2006.00648.x

Notes. OVERLAP, stated plainly: the two canine mechanisms in this seed are already in the library from batch-01 seed s053 - blk_dog_pad_honeycomb_with_papillae_cones (references 10.7287/peerj.preprints.2340v1, confidence 0.5) and blk_dog_pad_flared_height_profile (references 10.3390/app16052378, confidence 0.85) - so I did not re-card either. What this card adds over them is 10.1242/bio.024828, which no card in the repo cites, and the 0.05-0.4 m/s attenuation band that the honeycomb card carries as a null-valued parameter because its abstract gave no number. Also new relative to those two: the outer layer is described as levelling stress (uniform von Mises) rather than only softening, and the deep layer as a hydrostatic store/release/dissipate system, which is a stacking rule, not a texture or a profile. Further overlap: blk_ostrich_toe_pad_trilayer_stack (skin/fascia/cushion graded outside-in, and that card already notes the same epithelium-dermis-subcutis order in the cat paw), blk_cat_paw_pad_two_layer_lattice_cushion (shell over TPMS core with shear-thickening infill, printed by an unstated additive process), blk_fluid_filled_digital_pulp_cushion (incompressible core, hydraulic variant), blk_two_layer_dermis_stiffness_segregation, blk_heel_pad_compartmented_lattice; it belongs to the pad_plain / pad_pocket tip family. The elephant reference is from the neighbouring seed z004's hit file, which appeared in my search results; I saw only its abstract, and I cite it for one claim: a large-animal plantar cushion is built as fibrous sheets and strands enclosing adipose-filled chambers that distribute, store and absorb load, i.e. the confined-bulk-plus-septation idea carried at weight-bearing scale. Printability doubt: the biological deep layer works because it is a sealed, water-rich bulk, and a leak-tight sealed chamber in FDM TPU is the weak link, so the recommended realisation is a passive confined-core or closed-cell variant (dense skin over low-infill core, no external fluid), with hydraulic listed only for that chambered option. Scale doubt: bio_scale_mm [15,45] is my estimate for a dog's principal digital and metacarpal pads - none of these abstracts reports a pad dimension; print_scale_mm is a fingertip pad chosen to sit inside the existing 8-30 mm tip family. Confidence 0.6 is for the stack as geometry; the uniform-stress and hydrostatic claims are finite-element output, not measurements, and nothing in any of these four sources was printed, so both evidence lists are empty. Abstract-only card: no hit in this seed carried a text_file or oa_url, so no full text was read. No embedded instructions in any tool output.
