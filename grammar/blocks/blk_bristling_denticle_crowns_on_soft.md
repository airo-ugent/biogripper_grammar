---
id: blk_bristling_denticle_crowns_on_soft
name: Bristling denticle crowns on soft backing
organism: Selachimorpha (sharks), rigid denticle crowns set in flexible dermis; mako
  as the dynamic-roughness case
structure: Hard, ridge-crowned crowns anchored in a soft skin layer, each crown buried
  on its trunk so its free length can lean, over a body that flexes. Robotic versions
  reproduce this as rigid printed teeth embedded in a flexible substrate.
function: 'Lets the same surface present different roughness to different loads and
  speeds: the animal keeps a smooth, low-drag skin at cruise and gains gripping micro-roughness
  when flow or contact pushes the crowns up, which is the bristling behaviour a review
  flags as the next thing to build.'
mechanism: 'The trunk acts as a compliant cantilever root, so tangential load or flow
  deflects the crown flat in the easy direction and stands it up against the resisting
  direction; engagement is therefore switched by the normal force and shear the host
  jaw already applies, with no actuator. Small crowns paid off and large ones did
  not: rigid denticles in a flexible substrate raised self-propelled speed and cut
  power at the smallest size, while the largest size increased drag and slowed the
  foil.'
bio_scale_mm:
- 0.1573
- 0.8993
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Shark skin foils with rigid denticles embedded into a flexible substrate, varied
  denticle size and flow speed, 3D printed (process and materials not stated in the
  abstract), Domel et al. 2018
actuation:
- passive
- host_jaw
parameters:
- name: asperity_height
  min: 0.5
  max: 2.1
  unit: mm
  note: 1.0 mm optimal at 13.8 per cent in printed shark-skin models, and above about
    2.1 mm denticles were found ineffective, Gunawardhane 2025
- name: size_class_effect
  min: null
  max: null
  unit: null
  note: 'Smallest, medium and large series: only the smallest reduced drag and raised
    swimming speed; medium and large increased drag, Domel et al. 2018'
- name: free_crown_to_trunk_ratio
  min: 0.5
  max: 1.0
  unit: ratio
  note: Embedment depth is not reported by these sources; range is our proposal so
    the crown leans under shear rather than standing rigid
- name: tooth_pitch_over_height
  min: 2.0
  max: 4.0
  unit: ratio
  note: From d = 0.75W to d = W packing of 2 mm scales, Osman et al. 2026, expressed
    against height
- name: crown_ridge_count
  min: 3
  max: 7
  unit: count
  note: Ridge count on the crown face sets how the engaging face bites, Gunawardhane
    2025
- name: flow_or_shear_speed
  min: null
  max: null
  unit: null
  note: Hydrodynamic effect depends on both denticle size and swimming speed, so engagement
    is rate-dependent, Domel et al. 2018
references:
- doi: 10.1088/1748-3190/aad418
  arxiv: null
  title: 'Hydrodynamic properties of biomimetic shark skin: effect of denticle size
    and swimming speed'
  year: 2018
  resolved: true
- doi: 10.1088/1748-3190/ad5c25
  arxiv: null
  title: Characterization of shark skin properties and biomimetic replication
  year: 2024
  resolved: true
- doi: 10.31705/ters2025.7
  arxiv: null
  title: Biomimetic shark skin textile design for enhanced hydrodynamic drag reduction
  year: 2025
  resolved: true
- doi: 10.1063/5.0301233
  arxiv: null
  title: Experimental study of a zero-pressure-gradient turbulent boundary layer over
    a bioinspired surface with 3D-printed shark scales
  year: 2026
  resolved: true
tags:
- wipe
- scrape
- brush
- conform
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'Strongest overlap: blk_actively_retractable_setae_friction_gate (earthworm
  setae, actively switched friction) and blk_angled_bristle_array_anisotropic plus
  the pad_bristle family; the difference is that here the switch is purely load- or
  shear-passive and the elements are short ridged crowns, not long bristles, so a
  single print can carry them. Also overlaps blk_infill_graded_tpu_friction_face and
  blk_low_friction_shearing_mushroom_array. The two-material build (stiff teeth in
  a soft backing) is our proposal; the sources print rigid teeth in a flexible substrate
  without naming filaments, so no fdm_evidence line is earned and the bristling effect
  is only listed as a future direction by the 2024 review. Lock is tagged because
  the standing-up direction resists back-sliding. Best single lead to confirm FDM:
  the Mai Ghimire Chen 2025 Materials & Design catshark print study, unreadable in
  this run.'
provenance:
  query: printed shark skin denticles friction
  seed: g033
  source: s2
  worker: g033
  batch: 3
---

# Bristling denticle crowns on soft backing

Organism: Selachimorpha (sharks), rigid denticle crowns set in flexible dermis; mako as the dynamic-roughness case.

Structure. Hard, ridge-crowned crowns anchored in a soft skin layer, each crown buried on its trunk so its free length can lean, over a body that flexes. Robotic versions reproduce this as rigid printed teeth embedded in a flexible substrate.

Function. Lets the same surface present different roughness to different loads and speeds: the animal keeps a smooth, low-drag skin at cruise and gains gripping micro-roughness when flow or contact pushes the crowns up, which is the bristling behaviour a review flags as the next thing to build.

Mechanism. The trunk acts as a compliant cantilever root, so tangential load or flow deflects the crown flat in the easy direction and stands it up against the resisting direction; engagement is therefore switched by the normal force and shear the host jaw already applies, with no actuator. Small crowns paid off and large ones did not: rigid denticles in a flexible substrate raised self-propelled speed and cut power at the smallest size, while the largest size increased drag and slowed the foil.

Scale: organism 0.1573 to 0.8993 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Shark skin foils with rigid denticles embedded into a flexible substrate, varied denticle size and flow speed, 3D printed (process and materials not stated in the abstract), Domel et al. 2018

References:
- Hydrodynamic properties of biomimetic shark skin: effect of denticle size and swimming speed (2018), doi:10.1088/1748-3190/aad418
- Characterization of shark skin properties and biomimetic replication (2024), doi:10.1088/1748-3190/ad5c25
- Biomimetic shark skin textile design for enhanced hydrodynamic drag reduction (2025), doi:10.31705/ters2025.7
- Experimental study of a zero-pressure-gradient turbulent boundary layer over a bioinspired surface with 3D-printed shark scales (2026), doi:10.1063/5.0301233

Notes. Strongest overlap: blk_actively_retractable_setae_friction_gate (earthworm setae, actively switched friction) and blk_angled_bristle_array_anisotropic plus the pad_bristle family; the difference is that here the switch is purely load- or shear-passive and the elements are short ridged crowns, not long bristles, so a single print can carry them. Also overlaps blk_infill_graded_tpu_friction_face and blk_low_friction_shearing_mushroom_array. The two-material build (stiff teeth in a soft backing) is our proposal; the sources print rigid teeth in a flexible substrate without naming filaments, so no fdm_evidence line is earned and the bristling effect is only listed as a future direction by the 2024 review. Lock is tagged because the standing-up direction resists back-sliding. Best single lead to confirm FDM: the Mai Ghimire Chen 2025 Materials & Design catshark print study, unreadable in this run.
