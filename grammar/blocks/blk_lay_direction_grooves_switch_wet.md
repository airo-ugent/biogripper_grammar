---
id: blk_lay_direction_grooves_switch_wet
name: Lay-direction grooves switch wet friction
organism: None in source (nitrile-butadiene rubber O-ring sliding on ground steel);
  wet skin ridges and frog/fish pad drainage are the nearest biological analogues,
  already held separately
structure: A countersurface whose roughness has a lay - parallel micro-grooves left
  by grinding - sliding under a soft elastomer pad with a fluid film in the gap.
function: The lay direction decides how easily the wiping fluid can be squeezed out
  of the contact, so a wet pad grips differently along and across the very same texture.
mechanism: In the multiscale mean-field model the anisotropic roughness power spectrum
  enters through direction-dependent flow factors and friction factors, so pressure-driven
  fluid moves readily along the grooves and is dammed across them, which changes film
  thickness and the share of load carried by asperity contact. The measured lubricated
  nitrile-rubber-on-steel contacts matched the theory quantitatively for both isotropic
  and anisotropic lay, so roughness direction alone can set the friction of the same
  material pair. For a wipe face this means an easy axis and a hard axis that exist
  only when the surface is wet.
bio_scale_mm:
- 0.001
- 0.5
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: groove spacing
  min: 0.3
  max: 2.0
  unit: mm
  note: FDM floor; the source's lay is grinding marks, which a filament print cannot
    copy - at print scale the texture becomes a macro channel and should dominate
    drainage even more
- name: groove depth
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed from the printable spacing; not reported by the source
- name: lay angle to stroke direction
  min: 0
  max: 90
  unit: deg
  note: the control variable in the paper
- name: lubricant viscosity
  min: null
  max: null
  unit: Pa s
  note: not in the abstract; sets where the contact sits between full film and mixed
    regime
- name: normal preload
  min: null
  max: null
  unit: kPa
  note: seal-type light preload assumed; value not in the abstract
- name: sliding speed
  min: null
  max: null
  unit: mm/s
  note: enters through the hydrodynamic term; values not in the abstract
references:
- doi: null
  arxiv: '1704.01797'
  title: Influence of anisotropic surface roughness on lubricated rubber friction
    with application to hydraulic seals
  year: 2017
  resolved: true
tags:
- wipe
- clean
- adhere
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only - no full text was available for this hit, so no numbers are
  quoted and bio_scale_mm is my placeholder for ground-finish lay. Overlap: blk_elongated_pad_cells_for_wet_friction,
  blk_elongated_hexagonal_wet_drainage_pockets, blk_torrent_frog_toe_pad_drainage_channels,
  blk_tree_frog_hexagonal_drainage_pad, blk_leaky_bristle_comb_for_wet_strokes. Those
  bricks move fluid out to restore contact; this one is the friction law of a *sustained*
  lubricated contact and contributes the flow-factor/friction-factor handle, i.e.
  a template axis (lay angle) that only shows up in the wet strokes a wiping gripper
  actually performs. Two doubts to resolve before a template: (1) the abstract does
  not state the SIGN of the effect (which lay direction gives high friction), so the
  easy/hard axis assignment must be checked against the paper''s figures; (2) at FDM
  feature sizes the contact leaves the asperity regime the model is about, so part
  of the mechanism may not transfer. No FDM evidence: the elastomer is moulded NBR
  and the countersurface is ground steel.'
provenance:
  query: anisotropic friction
  seed: g005
  source: arxiv
  worker: g005
  batch: 3
---

# Lay-direction grooves switch wet friction

Organism: None in source (nitrile-butadiene rubber O-ring sliding on ground steel); wet skin ridges and frog/fish pad drainage are the nearest biological analogues, already held separately.

Structure. A countersurface whose roughness has a lay - parallel micro-grooves left by grinding - sliding under a soft elastomer pad with a fluid film in the gap.

Function. The lay direction decides how easily the wiping fluid can be squeezed out of the contact, so a wet pad grips differently along and across the very same texture.

Mechanism. In the multiscale mean-field model the anisotropic roughness power spectrum enters through direction-dependent flow factors and friction factors, so pressure-driven fluid moves readily along the grooves and is dammed across them, which changes film thickness and the share of load carried by asperity contact. The measured lubricated nitrile-rubber-on-steel contacts matched the theory quantitatively for both isotropic and anisotropic lay, so roughness direction alone can set the friction of the same material pair. For a wipe face this means an easy axis and a hard axis that exist only when the surface is wet.

Scale: organism 0.001 to 0.5 mm; proposed brick 40 to 120 mm.

References:
- Influence of anisotropic surface roughness on lubricated rubber friction with application to hydraulic seals (2017), arXiv:1704.01797

Notes. Abstract only - no full text was available for this hit, so no numbers are quoted and bio_scale_mm is my placeholder for ground-finish lay. Overlap: blk_elongated_pad_cells_for_wet_friction, blk_elongated_hexagonal_wet_drainage_pockets, blk_torrent_frog_toe_pad_drainage_channels, blk_tree_frog_hexagonal_drainage_pad, blk_leaky_bristle_comb_for_wet_strokes. Those bricks move fluid out to restore contact; this one is the friction law of a *sustained* lubricated contact and contributes the flow-factor/friction-factor handle, i.e. a template axis (lay angle) that only shows up in the wet strokes a wiping gripper actually performs. Two doubts to resolve before a template: (1) the abstract does not state the SIGN of the effect (which lay direction gives high friction), so the easy/hard axis assignment must be checked against the paper's figures; (2) at FDM feature sizes the contact leaves the asperity regime the model is about, so part of the mechanism may not transfer. No FDM evidence: the elastomer is moulded NBR and the countersurface is ground steel.
