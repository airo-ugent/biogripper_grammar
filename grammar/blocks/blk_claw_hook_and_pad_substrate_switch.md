---
id: blk_claw_hook_and_pad_substrate_switch
name: Claw-hook and pad substrate switch
organism: Orthohalarachne attenuata (walrus nasal mite, hexapod larva)
structure: A pretarsus with two highly sclerotised claws and, dorsally between them,
  a single median soft resilin-rich pad (the authors classify it as an arolium rather
  than a paired pulvillus), on an eight-segment leg whose tarsus is secondarily split
  into basitarsus and telotarsus.
function: One foot must hold on soft wet mucus, on smooth wet and dry films, and on
  1 um and 12 um polishing papers while the larva crawls to a new host. Attachment
  is strongest on walrus mucosa (safety factor 348.95 +/- 38.70) and next on wet glass
  (167.80 +/- 119.09).
mechanism: 'The two strategies are switched by the substrate, not by a second actuator:
  the claws penetrate and hook into soft or irregular material, while the pad is everted
  and inflated by haemolymph pressure to make conformal contact on smooth surfaces
  where the claws cannot buy anything. Leg posture sets which element carries the
  load, with muscle control and flexible cuticle between the two elements. A printed
  analogue is a ring of short rigid hooks around a compliant dome set slightly recessed,
  so a soft or fibrous target engages the hooks and a smooth target presses the dome.'
bio_scale_mm:
- 0.02
- 0.4
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- hydraulic
parameters:
- name: hook protrusion beyond the pad face
  min: 1.0
  max: 4.0
  unit: mm
  note: print proposal; governs which substrate engages first
- name: dome set-back under the pad face
  min: 0.3
  max: 1.5
  unit: mm
  note: print proposal, so the pad only loads after the hooks bottom out
- name: hooks per element
  min: 2
  max: 8
  unit: count
  note: two claws per pretarsus in the source; a printed ring can carry more
- name: dome diameter
  min: 4.0
  max: 12.0
  unit: mm
  note: print proposal
- name: dome wall thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: print proposal for a TPU deflection element
- name: target asperity or fibre size the hooks must reach
  min: 0.5
  max: 5.0
  unit: mm
  note: scaled from the source substrates (1 um and 12 um roughness papers, 110 um
    transparency film); the animal's window is micrometres
references:
- doi: 10.1007/s10493-025-01094-8
  arxiv: null
  title: Locomotion and attachment mechanisms of the respiratory mite Orthohalarachne
    attenuata
  year: 2025
  resolved: true
- doi: 10.1098/rstb.2014.0027
  arxiv: null
  title: Scaling and biomechanics of surface attachment in climbing animals
  year: 2014
  resolved: true
tags:
- grasp
- conform
- adhere
- capture
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: blk_claw_rim_with_soft_pad_synergy (Insecta tarsi, claws plus arolium/plantular
  pads) and blk_claw_seta_hybrid_tarsal_tip. New content: a quantified substrate switch
  on soft fibrous and wet targets plus force data on roughness papers. The biological
  pad is inflated hydraulically (haemolymph pressure), which the batch promotion criteria
  exclude, so keep only the passive load-sharing between hooks and a compliant dome
  in the brick. Deviation to disclose: the available text stops in the Methods / start
  of Results, so safety factors, roughness classes and film thickness come from the
  abstract and methods, and morphometrics are absent - bio_scale_mm is my estimate
  for a mite pretarsus. The rstb reference is used only for the general claw-versus-pad
  roughness argument; I saw its abstract, not its analysis of mites.'
provenance:
  query: beetle claw attachment rough fibrous substrate
  seed: o018
  source: openalex
  worker: o018
  batch: 2
---

# Claw-hook and pad substrate switch

Organism: Orthohalarachne attenuata (walrus nasal mite, hexapod larva).

Structure. A pretarsus with two highly sclerotised claws and, dorsally between them, a single median soft resilin-rich pad (the authors classify it as an arolium rather than a paired pulvillus), on an eight-segment leg whose tarsus is secondarily split into basitarsus and telotarsus.

Function. One foot must hold on soft wet mucus, on smooth wet and dry films, and on 1 um and 12 um polishing papers while the larva crawls to a new host. Attachment is strongest on walrus mucosa (safety factor 348.95 +/- 38.70) and next on wet glass (167.80 +/- 119.09).

Mechanism. The two strategies are switched by the substrate, not by a second actuator: the claws penetrate and hook into soft or irregular material, while the pad is everted and inflated by haemolymph pressure to make conformal contact on smooth surfaces where the claws cannot buy anything. Leg posture sets which element carries the load, with muscle control and flexible cuticle between the two elements. A printed analogue is a ring of short rigid hooks around a compliant dome set slightly recessed, so a soft or fibrous target engages the hooks and a smooth target presses the dome.

Scale: organism 0.02 to 0.4 mm; proposed brick 12 to 35 mm.

References:
- Locomotion and attachment mechanisms of the respiratory mite Orthohalarachne attenuata (2025), doi:10.1007/s10493-025-01094-8
- Scaling and biomechanics of surface attachment in climbing animals (2014), doi:10.1098/rstb.2014.0027

Notes. Overlap: blk_claw_rim_with_soft_pad_synergy (Insecta tarsi, claws plus arolium/plantular pads) and blk_claw_seta_hybrid_tarsal_tip. New content: a quantified substrate switch on soft fibrous and wet targets plus force data on roughness papers. The biological pad is inflated hydraulically (haemolymph pressure), which the batch promotion criteria exclude, so keep only the passive load-sharing between hooks and a compliant dome in the brick. Deviation to disclose: the available text stops in the Methods / start of Results, so safety factors, roughness classes and film thickness come from the abstract and methods, and morphometrics are absent - bio_scale_mm is my estimate for a mite pretarsus. The rstb reference is used only for the general claw-versus-pad roughness argument; I saw its abstract, not its analysis of mites.
