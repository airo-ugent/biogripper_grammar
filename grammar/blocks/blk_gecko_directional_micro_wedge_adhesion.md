---
id: blk_gecko_directional_micro_wedge_adhesion
name: Gecko directional micro-wedge adhesion
organism: Gekko gecko (tokay gecko), adhesive toe-pad lamellae bearing slanted setae
structure: Overlapping lamellae on the toe sole carry dense mats of obliquely angled,
  spatula-tipped fibrils. Synthetic versions replace the setae with rows of inclined
  wedges or blades, each with a long gently sloped leading face and a short steep
  trailing face.
function: Lets the animal carry body weight on smooth vertical glass and let go almost
  instantly, so climbing costs no suction, glue or pull-off muscle work.
mechanism: Shear toward the pointing direction lays the wedges down into full-face
  contact and jams them against the substrate, so the array carries high tangential
  load. Pulling straight off, or shearing backwards, rolls each wedge up and peels
  it clear, so adhesion collapses. The attach/detach switch is a direction of slide
  rather than a normal pull.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Micro-pillar and micro-wedge arrays moulded from a nanoparticle-reinforced silicone
  rubber composite, material-structure integrated route, process not stated as a print
  (Liu 2023)
- Micro-wedge dry-adhesive pad cast in Vytaflex 30 silicone from a three-axis-milled
  mould; the mould was machined, not printed (Nyanga 2025)
actuation:
- passive
- host_jaw
- tendon
- servo
parameters:
- name: wedge_rake_from_surface
  min: 30
  max: 60
  unit: deg
  note: gecko setae are strongly oblique; Xu 2022 gives 130 deg as the optimal fibril/substrate
    peel angle, which I read back as about a 50 deg skew - my derivation, not a stated
    wedge angle
- name: wedge_pitch
  min: 1.5
  max: 4.0
  unit: mm
  note: no pitch reported in any source I read; chosen so one wedge spans a few 0.4
    mm beads in TPU
- name: wedge_height
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed; needs at least four layers to hold the rake
- name: wedge_crest_land
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed; lower bound is one extrusion bead
- name: pad_length
  min: 20
  max: 40
  unit: mm
  note: matches the existing pad_* tip family so the wedge face swaps into the same
    fingertip mount
- name: preload_pressure
  min: 1.3
  max: 5.0
  unit: kPa
  note: Nyanga 2025 used a 1323 Pa preload; upper bound proposed for jaw-driven pressing
references:
- doi: 10.1007/s11465-022-0699-x
  arxiv: null
  title: 'Learning from biological attachment devices: applications of bioinspired
    reversible adhesive methods in robotics'
  year: 2022
  resolved: true
- doi: 10.1080/19475411.2023.2168783
  arxiv: null
  title: A strong and reversible adhesive fibrillar surface based on an advanced composite
    with high strength and strong adhesion
  year: 2023
  resolved: true
- doi: 10.7166/36-4-3193
  arxiv: null
  title: The Application of Taguchi Experiments in Developing Gecko-Inspired Dry Adhesive
    for Macro-Handling Applications
  year: 2025
  resolved: true
- doi: 10.3390/ma18071620
  arxiv: null
  title: 'Controlled Dry Adhesion of Bio-Inspired Fibrillar Polymers: Mechanics, Strategies,
    and Recent Advances'
  year: 2025
  resolved: true
tags:
- adhere
- conform
- grasp
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Measured values: microwedge array shear adhesive strength 137.3 kPa and micropillar
  array normal adhesive strength 50.9 kPa on a nanoparticle-reinforced silicone composite
  (Liu 2023); that wedge surface also held strong stable adhesion on rough and smooth
  substrates and showed clear adhesion anisotropy, demonstrated on a mechanical gripper
  that picked up and easily released a heavy glass plate - the closest precedent to
  our host_jaw shear switch. Low-cost contrast: micro-wedges cut into a mould and
  cast in Vytaflex 30 gave only 1924 Pa maximum adhesion pressure at 1323 Pa preload,
  and the authors conclude it may not suit macro-handling (Nyanga 2025), so abandoning
  micro/nano manufacturing costs roughly two orders of magnitude of adhesion. Xu 2022
  (review) describes wedge adhesives made by a dual-exposure lithographic mould process
  and used on Stickybot, a space gripper and a soft gripper; I read only the review,
  not those primary papers, so they are not listed as print evidence. OVERLAP: restates
  part of pad_tread (blk_layer_ridge_directional_friction_face, blk_print_ridge_directional_friction_tread)
  and pad_scales (snake ventral scales, anisotropic friction), and shares fibril geometry
  with pad_bristle; differs because the target is normal adhesion plus a shear switch,
  not friction asymmetry alone. NO FDM EVIDENCE in this seed for any wedge print,
  so the mechanism class is unproven here and confidence is capped: an FDM wedge row
  at 1.5-4 mm pitch can reproduce the directional stick/slip and the easy peel release,
  but not the kPa-level van der Waals adhesion, which needs sub-100 um tips.'
provenance:
  query: anisotropic microwedge low-cost fabrication
  seed: g012
  source: openalex
  worker: g012
  batch: 4
---

# Gecko directional micro-wedge adhesion

Organism: Gekko gecko (tokay gecko), adhesive toe-pad lamellae bearing slanted setae.

Structure. Overlapping lamellae on the toe sole carry dense mats of obliquely angled, spatula-tipped fibrils. Synthetic versions replace the setae with rows of inclined wedges or blades, each with a long gently sloped leading face and a short steep trailing face.

Function. Lets the animal carry body weight on smooth vertical glass and let go almost instantly, so climbing costs no suction, glue or pull-off muscle work.

Mechanism. Shear toward the pointing direction lays the wedges down into full-face contact and jams them against the substrate, so the array carries high tangential load. Pulling straight off, or shearing backwards, rolls each wedge up and peels it clear, so adhesion collapses. The attach/detach switch is a direction of slide rather than a normal pull.

Scale: organism 10 to 20 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- Micro-pillar and micro-wedge arrays moulded from a nanoparticle-reinforced silicone rubber composite, material-structure integrated route, process not stated as a print (Liu 2023)
- Micro-wedge dry-adhesive pad cast in Vytaflex 30 silicone from a three-axis-milled mould; the mould was machined, not printed (Nyanga 2025)

References:
- Learning from biological attachment devices: applications of bioinspired reversible adhesive methods in robotics (2022), doi:10.1007/s11465-022-0699-x
- A strong and reversible adhesive fibrillar surface based on an advanced composite with high strength and strong adhesion (2023), doi:10.1080/19475411.2023.2168783
- The Application of Taguchi Experiments in Developing Gecko-Inspired Dry Adhesive for Macro-Handling Applications (2025), doi:10.7166/36-4-3193
- Controlled Dry Adhesion of Bio-Inspired Fibrillar Polymers: Mechanics, Strategies, and Recent Advances (2025), doi:10.3390/ma18071620

Notes. Measured values: microwedge array shear adhesive strength 137.3 kPa and micropillar array normal adhesive strength 50.9 kPa on a nanoparticle-reinforced silicone composite (Liu 2023); that wedge surface also held strong stable adhesion on rough and smooth substrates and showed clear adhesion anisotropy, demonstrated on a mechanical gripper that picked up and easily released a heavy glass plate - the closest precedent to our host_jaw shear switch. Low-cost contrast: micro-wedges cut into a mould and cast in Vytaflex 30 gave only 1924 Pa maximum adhesion pressure at 1323 Pa preload, and the authors conclude it may not suit macro-handling (Nyanga 2025), so abandoning micro/nano manufacturing costs roughly two orders of magnitude of adhesion. Xu 2022 (review) describes wedge adhesives made by a dual-exposure lithographic mould process and used on Stickybot, a space gripper and a soft gripper; I read only the review, not those primary papers, so they are not listed as print evidence. OVERLAP: restates part of pad_tread (blk_layer_ridge_directional_friction_face, blk_print_ridge_directional_friction_tread) and pad_scales (snake ventral scales, anisotropic friction), and shares fibril geometry with pad_bristle; differs because the target is normal adhesion plus a shear switch, not friction asymmetry alone. NO FDM EVIDENCE in this seed for any wedge print, so the mechanism class is unproven here and confidence is capped: an FDM wedge row at 1.5-4 mm pitch can reproduce the directional stick/slip and the easy peel release, but not the kPa-level van der Waals adhesion, which needs sub-100 um tips.
