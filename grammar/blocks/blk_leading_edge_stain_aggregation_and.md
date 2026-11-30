---
id: blk_leading_edge_stain_aggregation_and
name: Leading-edge stain aggregation and detach
organism: none (a sponge end-effector run in segmented pushes with a post-processing
  detach phase; no organism in the source)
structure: A sponge carrier whose face is set onto the surface at an interpolated
  pose for arbitrary surfaces, driven as a sequence of short straight pushes rather
  than a continuous back-and-forth wipe, and then cleared in a separate post-processing
  phase.
function: Instead of smearing a viscous stain, it rolls the material into a smaller
  mass at the leading edge, and then detaches that mass from the media so the media
  keeps working - a gather-and-release cycle rather than more passes.
mechanism: Each push segment advances a wedge-like contact that gathers high-viscosity
  material ahead of it, with a diffusion policy choosing the next segment and a hybrid
  force-position controller holding the gather load and the tool attitude on curved
  surfaces. Because the load ends up concentrated on the tool rather than spread on
  the surface, a corner or a gap can be emptied rather than painted over. The detach
  phase reverses the contact so the accumulated mass leaves the media, which is the
  release half of the same mechanism.
bio_scale_mm:
- 31.0
- 51.5
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- host_jaw
parameters:
- name: cleaning score gain
  min: 130
  max: 130
  unit: '% relative'
  note: stain area removed, up to 130 percent over baselines; abstract value only
- name: residue classes handled zero-shot
  min: 4
  max: 4
  unit: classes
  note: solid residues, liquid spills, unseen viscous stains, curved surfaces of varying
    geometry
- name: push segment length
  min: null
  max: null
  unit: mm
  note: not in the abstract; the printed knob for the beveled gather edge
- name: detach peel angle
  min: null
  max: null
  unit: deg
  note: not reported; needed for a printed peel-off face
- name: wipes to saturation
  min: 1
  max: null
  unit: passes
  note: 'from arXiv 2502.04479: one wetted wipe removed about half the surface contamination
    and further wipes added little, which argues for release-per-pass rather than
    more passes'
references:
- doi: null
  arxiv: '2608.00730'
  title: 'Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains
    and Surfaces with Segmented Pushing Trajectories'
  year: 2026
  resolved: true
- doi: 10.1140/epjp/s13360-025-07079-1
  arxiv: '2502.04479'
  title: Removal of radon progeny from delicate surfaces
  year: 2025
  resolved: true
tags:
- wipe
- clean
- capture
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: the gather edge is a wipe-side twin of blk_one_way_compliant_fingertip_edge
  and blk_nail_backed_slanted_peeling_lip (tip_nail_scoop family), and the release
  half overlaps blk_self_cleaning_insect_tibial_comb_notch, blk_self_cleaning_beetle_hairy_pad,
  blk_lotus_leaf_micro_hair_self_cleaning_skin and blk_sponge_contractile_wringing_collar;
  a merge rather than a new brick is likely. DOUBTS: only the abstract was available
  for this hit (no text_file in the seed), so the leading-edge geometry that a template
  would need is inferred from the words ''segmented pushing'' and ''detaches the aggregated
  material'' and is left null in the parameters; that is why this card rests on a
  mechanical argument for a printable beveled peel face rather than on a built version.
  The second reference is used for exactly one datum, the pass-saturation observation,
  and is not a wiping-tool paper. No print evidence anywhere in these two sources.
  EMBEDDED INSTRUCTIONS: none.'
provenance:
  query: surface wiping
  seed: c007
  source: arxiv
  worker: c007
  batch: 2
---

# Leading-edge stain aggregation and detach

Organism: none (a sponge end-effector run in segmented pushes with a post-processing detach phase; no organism in the source).

Structure. A sponge carrier whose face is set onto the surface at an interpolated pose for arbitrary surfaces, driven as a sequence of short straight pushes rather than a continuous back-and-forth wipe, and then cleared in a separate post-processing phase.

Function. Instead of smearing a viscous stain, it rolls the material into a smaller mass at the leading edge, and then detaches that mass from the media so the media keeps working - a gather-and-release cycle rather than more passes.

Mechanism. Each push segment advances a wedge-like contact that gathers high-viscosity material ahead of it, with a diffusion policy choosing the next segment and a hybrid force-position controller holding the gather load and the tool attitude on curved surfaces. Because the load ends up concentrated on the tool rather than spread on the surface, a corner or a gap can be emptied rather than painted over. The detach phase reverses the contact so the accumulated mass leaves the media, which is the release half of the same mechanism.

Scale: organism 31 to 51.5 mm; proposed brick 30 to 70 mm.

References:
- Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains and Surfaces with Segmented Pushing Trajectories (2026), arXiv:2608.00730
- Removal of radon progeny from delicate surfaces (2025), doi:10.1140/epjp/s13360-025-07079-1

Notes. OVERLAP: the gather edge is a wipe-side twin of blk_one_way_compliant_fingertip_edge and blk_nail_backed_slanted_peeling_lip (tip_nail_scoop family), and the release half overlaps blk_self_cleaning_insect_tibial_comb_notch, blk_self_cleaning_beetle_hairy_pad, blk_lotus_leaf_micro_hair_self_cleaning_skin and blk_sponge_contractile_wringing_collar; a merge rather than a new brick is likely. DOUBTS: only the abstract was available for this hit (no text_file in the seed), so the leading-edge geometry that a template would need is inferred from the words 'segmented pushing' and 'detaches the aggregated material' and is left null in the parameters; that is why this card rests on a mechanical argument for a printable beveled peel face rather than on a built version. The second reference is used for exactly one datum, the pass-saturation observation, and is not a wiping-tool paper. No print evidence anywhere in these two sources. EMBEDDED INSTRUCTIONS: none.
