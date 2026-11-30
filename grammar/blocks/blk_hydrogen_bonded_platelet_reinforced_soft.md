---
id: blk_hydrogen_bonded_platelet_reinforced_soft
name: Hydrogen-bonded platelet-reinforced soft matrix
organism: Decapodiform cephalopods (Dosidicus gigas, Sepia esculenta, Sepioteuthis
  lessoniana), sucker ring teeth material
structure: The teeth are made exclusively of a multigene family of modular, block-copolymer-like
  proteins ('suckerins') that fold into β-sheet stacks of a constrained nanoscale
  size, dispersed as hard platelets through a softer amorphous protein matrix, all
  held together by cooperative hydrogen bonding.
function: It gives the animal a mineral-free grappling tooth with a GPa-class modulus
  and good toughness from protein alone, and the network stays soluble and reprocessable,
  so the material can be made, reshaped and renewed without a curing step.
mechanism: Many short, size-limited β-sheet platelets do double duty as reinforcing
  fillers and as reversible cross-link nodes; because they are nanoconfined they cannot
  grow into one large brittle crystal, so load is shared across a high density of
  hydrogen-bonded contacts that can break and re-form and thereby dissipate energy.
  The amorphous bridges between platelets keep the network extensible. Recombinant
  versions of the same modules show a concentration-driven random-coil to β-sheet
  switch, i.e. the hard-phase fraction sets itself during processing, which is what
  makes the bulk properties tunable from soft gels to stiff films.
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hard-phase domain size
  min: null
  max: null
  unit: nm
  note: source says β-sheets of precise nanoscale dimensions but gives no size; unreachable
    in FDM, listed to mark the scale gap
- name: hard-island spacing in a printed analogue
  min: 1.0
  max: 8.0
  unit: mm
  note: 'proposed: rigid PETG/PLA inserts or stiff islands distributed through a TPU
    body'
- name: hard-island size
  min: 2.0
  max: 15.0
  unit: mm
  note: proposed platelet/short-rib geometry, macro version of dispersed hard domains
- name: hard-phase area fraction
  min: 0.1
  max: 0.5
  unit: fraction
  note: proposed sweep; no volume fraction is reported by the sources
- name: modulus
  min: null
  max: null
  unit: GPa
  note: 'source: GPa-range for the dry tooth (Helft 2024), which is the same class
    as PLA/PETG, so a hard/soft print can match it rather than lose two decades'
- name: cross-link type
  min: null
  max: null
  unit: note
  note: physical (hydrogen-bonded) only, no mineral or covalent cross-link - the source's
    key claim
references:
- doi: 10.1021/nn502149u
  arxiv: null
  title: Nanoconfined β-Sheets Mechanically Reinforce the Supra-Biomolecular Network
    of Robust Squid Sucker Ring Teeth
  year: 2014
  resolved: true
- doi: 10.1021/bm500670r
  arxiv: null
  title: Biomimetic Production of Silk-Like Recombinant Squid Sucker Ring Teeth Proteins
  year: 2014
  resolved: true
- doi: 10.1016/j.actbio.2016.09.040
  arxiv: null
  title: Modular peptides from the thermoplastic squid sucker ring teeth form amyloid-like
    cross-β supramolecular networks
  year: 2016
  resolved: true
- doi: 10.32657/10356/66023
  arxiv: null
  title: Preparation and characterization of biomimetic materials inspired by jumbo
    squid sucker ring teeth
  year: 2016
  resolved: true
tags:
- stiffen
- conform
- capture
confidence: 0.35
status: verified
restricted: false
notes: 'This is a materials-architecture card, not a geometry card: it belongs to
  the ''TPU and PETG compliant elements'' class rather than a tip shape. The nanometre
  reinforcement is unreachable in FDM, so the only transferable design rule is a two-phase
  layout - discrete hard islands/short ribs of PLA or PETG inside a soft TPU matrix,
  with the hard phase kept small and separated so it reinforces without making the
  part brittle - plus the reversible/annealable bond idea, which in a print becomes
  the re-settable hook family. Overlaps: blk_crab_cuticle_stiffness_step, blk_dual_stiffness_fingertip_contact_shell,
  blk_mixed_stiffness_scratch_and_gather_tooth_row, blk_chitin_matrix_grit_anchoring_scaffold
  (hard phase dispersed in organic matrix) - the new content is that this reinforcement
  needs neither mineral nor covalent cross-linking and that the hard phase is size-limited
  on purpose. Weakest of the four cards: if the curator wants only source-reported
  geometry, drop this one. bio_scale_mm inferred; no print evidence of any process
  in this hit set (the sources made cast films, melt-spun and electrospun fibres and
  hydrogels, which are not prints, so they are not in either evidence list).'
provenance:
  query: squid sucker ring teeth
  seed: b034
  source: openalex
  worker: b034
  batch: 3
---

# Hydrogen-bonded platelet-reinforced soft matrix

Organism: Decapodiform cephalopods (Dosidicus gigas, Sepia esculenta, Sepioteuthis lessoniana), sucker ring teeth material.

Structure. The teeth are made exclusively of a multigene family of modular, block-copolymer-like proteins ('suckerins') that fold into β-sheet stacks of a constrained nanoscale size, dispersed as hard platelets through a softer amorphous protein matrix, all held together by cooperative hydrogen bonding.

Function. It gives the animal a mineral-free grappling tooth with a GPa-class modulus and good toughness from protein alone, and the network stays soluble and reprocessable, so the material can be made, reshaped and renewed without a curing step.

Mechanism. Many short, size-limited β-sheet platelets do double duty as reinforcing fillers and as reversible cross-link nodes; because they are nanoconfined they cannot grow into one large brittle crystal, so load is shared across a high density of hydrogen-bonded contacts that can break and re-form and thereby dissipate energy. The amorphous bridges between platelets keep the network extensible. Recombinant versions of the same modules show a concentration-driven random-coil to β-sheet switch, i.e. the hard-phase fraction sets itself during processing, which is what makes the bulk properties tunable from soft gels to stiff films.

Scale: organism 1 to 30 mm; proposed brick 20 to 80 mm.

References:
- Nanoconfined β-Sheets Mechanically Reinforce the Supra-Biomolecular Network of Robust Squid Sucker Ring Teeth (2014), doi:10.1021/nn502149u
- Biomimetic Production of Silk-Like Recombinant Squid Sucker Ring Teeth Proteins (2014), doi:10.1021/bm500670r
- Modular peptides from the thermoplastic squid sucker ring teeth form amyloid-like cross-β supramolecular networks (2016), doi:10.1016/j.actbio.2016.09.040
- Preparation and characterization of biomimetic materials inspired by jumbo squid sucker ring teeth (2016), doi:10.32657/10356/66023

Notes. This is a materials-architecture card, not a geometry card: it belongs to the 'TPU and PETG compliant elements' class rather than a tip shape. The nanometre reinforcement is unreachable in FDM, so the only transferable design rule is a two-phase layout - discrete hard islands/short ribs of PLA or PETG inside a soft TPU matrix, with the hard phase kept small and separated so it reinforces without making the part brittle - plus the reversible/annealable bond idea, which in a print becomes the re-settable hook family. Overlaps: blk_crab_cuticle_stiffness_step, blk_dual_stiffness_fingertip_contact_shell, blk_mixed_stiffness_scratch_and_gather_tooth_row, blk_chitin_matrix_grit_anchoring_scaffold (hard phase dispersed in organic matrix) - the new content is that this reinforcement needs neither mineral nor covalent cross-linking and that the hard phase is size-limited on purpose. Weakest of the four cards: if the curator wants only source-reported geometry, drop this one. bio_scale_mm inferred; no print evidence of any process in this hit set (the sources made cast films, melt-spun and electrospun fibres and hydrogels, which are not prints, so they are not in either evidence list).
