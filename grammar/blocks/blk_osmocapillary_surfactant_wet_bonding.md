---
id: blk_osmocapillary_surfactant_wet_bonding
name: Osmocapillary surfactant wet bonding
organism: Tree frogs (Hylidae, Rhacophoridae) secreting surfactant-bearing mucus at
  the pad
structure: The pad floods its own contact line with a mucus film that carries surfactants,
  so the liquid spreads over substrates it would otherwise bead up on, rather than
  the pad relying on the surface energy of the solid itself.
function: It keeps attachment reliable on low-surface-energy, moist, oily and greasy
  substrates where dry contact adhesion and ordinary pressure-sensitive adhesives
  both fail, and it releases cleanly afterwards.
mechanism: The surfactant-loaded film wets almost any substrate, and an osmotic imbalance
  across that interfacial liquid keeps drawing more of it into the contact, sustaining
  a dense field of capillary bridges that resist normal pull-off. Adhesion is carried
  by the liquid chemistry plus the compliant channelled pad, so release comes from
  peeling the bridges apart rather than from breaking a vacuum seal.
bio_scale_mm:
- 0.01
- 0.02
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: reservoir pad thickness
  min: 2
  max: 6
  unit: mm
  note: my proposal for a printed TPU lattice carrying the liquid, not a source value
- name: reservoir porosity
  min: null
  max: null
  unit: '-'
  note: not in the abstract; governs how much surfactant film the pad can hold and
    re-supply
- name: interfacial liquid film thickness
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: surfactant concentration
  min: null
  max: null
  unit: wt%
  note: not reported in the abstract; the boundary condition for wetting greasy surfaces
- name: osmolyte concentration difference across the film
  min: null
  max: null
  unit: mOsm
  note: the driving term, unquantified in what I could see
- name: surface energy of target substrate
  min: null
  max: null
  unit: mN/m
  note: stated only qualitatively as low-energy, moist, oily and greasy
references:
- doi: null
  arxiv: '2509.05730'
  title: Tree-frog-inspired osmocapillary adhesive bonding to diverse substrates
  year: 2025
  resolved: true
tags:
- adhere
- clean
- wipe
- capture
confidence: 0.25
status: verified
restricted: false
notes: 'ABSTRACT-ONLY CARD: I could not fetch a full text for 2509.05730 (no text_file
  in the hit list), so nothing beyond the abstract is checked and most parameters
  are null by necessity. OVERLAP: blk_tree_frog_wet_capillary_toe_pad and blk_mucus_channel_fluid_reservoir_pad
  already cover capillary mucus adhesion; what is new here is the osmotic term and
  the explicit claim of holding on to low-energy, oily and greasy substrates, which
  is exactly the difficult-to-reach-cleaning case. PRINTABILITY HONESTLY: the mechanism
  is chemistry, not geometry - an FDM brick can only be the porous carrier pad and
  the liquid supply, so confidence is low and this is really a partner brick for a
  wet-media holder rather than a stand-alone adhesive. bio_scale_mm is carried over
  from the other tree-frog sources because this abstract gives no dimension at all.
  No print evidence of any kind, so other_print_evidence is empty too.'
provenance:
  query: tree frog adhesion
  seed: g004
  source: arxiv
  worker: g004
  batch: 3
---

# Osmocapillary surfactant wet bonding

Organism: Tree frogs (Hylidae, Rhacophoridae) secreting surfactant-bearing mucus at the pad.

Structure. The pad floods its own contact line with a mucus film that carries surfactants, so the liquid spreads over substrates it would otherwise bead up on, rather than the pad relying on the surface energy of the solid itself.

Function. It keeps attachment reliable on low-surface-energy, moist, oily and greasy substrates where dry contact adhesion and ordinary pressure-sensitive adhesives both fail, and it releases cleanly afterwards.

Mechanism. The surfactant-loaded film wets almost any substrate, and an osmotic imbalance across that interfacial liquid keeps drawing more of it into the contact, sustaining a dense field of capillary bridges that resist normal pull-off. Adhesion is carried by the liquid chemistry plus the compliant channelled pad, so release comes from peeling the bridges apart rather than from breaking a vacuum seal.

Scale: organism 0.01 to 0.02 mm; proposed brick 25 to 60 mm.

References:
- Tree-frog-inspired osmocapillary adhesive bonding to diverse substrates (2025), arXiv:2509.05730

Notes. ABSTRACT-ONLY CARD: I could not fetch a full text for 2509.05730 (no text_file in the hit list), so nothing beyond the abstract is checked and most parameters are null by necessity. OVERLAP: blk_tree_frog_wet_capillary_toe_pad and blk_mucus_channel_fluid_reservoir_pad already cover capillary mucus adhesion; what is new here is the osmotic term and the explicit claim of holding on to low-energy, oily and greasy substrates, which is exactly the difficult-to-reach-cleaning case. PRINTABILITY HONESTLY: the mechanism is chemistry, not geometry - an FDM brick can only be the porous carrier pad and the liquid supply, so confidence is low and this is really a partner brick for a wet-media holder rather than a stand-alone adhesive. bio_scale_mm is carried over from the other tree-frog sources because this abstract gives no dimension at all. No print evidence of any kind, so other_print_evidence is empty too.
