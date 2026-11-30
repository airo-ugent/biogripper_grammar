---
id: blk_segmental_tarsal_friction_pad_chain
name: Segmental tarsal friction pad chain
organism: Phasmatodea (stick and leaf insects) - Medauroidea extradentata, Clonaria
  conformans, Carausius morosus; euplantulae
structure: 'The sole is not one pad but a chain: a pair of heel-like euplantulae at
  the distal end of each of the four proximal tarsomeres, sometimes a fifth on the
  distal segment, separated by more heavily sclerotized cuticle. Nine kinds of surface
  are found across the group - entirely smooth, flat pads, plateaus, coarse, maze,
  ridges, pointed acanthae, hairs, and conical nubs in three aspect-ratio classes.'
function: 'These pads make friction, not adhesion: pressed onto the substrate they
  generate large friction coefficients from shear and negligible pull-off, which is
  what anchors and propels the animal. Their segmentation lets the sole adjust to
  the profile of twigs and leaves, and the surface type tracks the habitat - smooth
  pads favour tree-dwellers, nubby pads favour ground-dwellers.'
mechanism: Each small land conforms to the local asperities under normal load, so
  holding force is bought by pushing harder, which the host jaw can do directly, rather
  than by sticking. The euplantular cuticle is measurably stiffer and less adhesive
  than the arolium on the same tarsus, so the land resists being peeled and stays
  in shear contact. Where present, conical outgrowths add asperity interlock on loose
  or rough ground, their aspect ratio being the variable that shifts between ecomorphs.
bio_scale_mm:
- 0.3
- 2.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: pad pairs per tarsus
  min: 4
  max: 5
  unit: pads
  note: one euplantula pair on each of tarsomeres 1-4, an accessory fifth on the distal
    tarsomere in some species
- name: pad spacing along the sole
  min: 0.3
  max: 1.0
  unit: mm
  note: one pad per tarsomere, read against the 1 mm scale bar of the phasmatodean
    tarsus in the Buscher figure
- name: pad surface feature scale
  min: 2
  max: 50
  unit: um
  note: SEM scale bars for the conical outgrowths and other microstructures (2 um)
    versus the rare hair-bearing pads (50 um)
- name: microstructure types to span
  min: 9
  max: 9
  unit: types
  note: smooth, flat pads, plateaus, coarse, maze, ridges, acanthae, hairs, and nubs,
    the last split into low, median and long aspect ratio
- name: printed pads per finger face
  min: 3
  max: 6
  unit: pads
  note: PROPOSED - discrete lands instead of one continuous skin, so the face articulates
    segment by segment
- name: printed pad land diameter
  min: 6
  max: 18
  unit: mm
  note: PROPOSED - a single small land per finger segment
- name: printed skin thickness per land
  min: 2
  max: 6
  unit: mm
  note: PROPOSED
- name: printed stiff articulation between lands
  min: 1.5
  max: 4
  unit: mm
  note: PROPOSED - the more sclerotized cuticle between euplantulae, printed in PETG
    or higher infill
references:
- doi: 10.3389/fevo.2018.00069
  arxiv: null
  title: The Evolution of Tarsal Adhesive Microstructures in Stick and Leaf Insects
    (Phasmatodea)
  year: 2018
  resolved: true
- doi: 10.3762/bjnano.15.52
  arxiv: null
  title: Comparative analysis of the ultrastructure and adhesive secretion pathways
    of different smooth attachment pads of the stick insect Medauroidea extradentata
    (Phasmatodea)
  year: 2024
  resolved: true
- doi: 10.1002/admi.202500616
  arxiv: null
  title: Comparative Analysis of Mechanical Properties of Arolium and Euplantulae
    in Medauroidea extradentata (Phasmatodea), Using In Vivo Atomic Force Microscopy,
    Supports Functional Specialization of both Types of Attachment Pads
  year: 2025
  resolved: true
tags:
- grasp
- wipe
- scrape
- conform
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: partly covered by pad_microspine (Hinged microspine array in soft
  pad, caterpillar and cockroach leg spines) and by Caterpillar asymmetric-friction
  foot array, and the segmented sole echoes pad_plain''s tpu_fingertip_cap_over_rigid_link.
  New here: a chain of segment-borne soft lands whose force law is friction (load-proportional,
  no pull-off) rather than adhesion, and a nine-class surface vocabulary with an ecomorph
  rule (smooth for canopy, nubby for ground) that a template family can span directly.
  Best fit of the three pad cards for the wiping task, because it needs no fluid,
  no vacuum and no extra actuator - the host jaw''s own press force makes the hold.
  Print scale chosen as a finger face carrying 3-5 lands. FDM EVIDENCE GAP: no printed
  version in this seed; the conical outgrowths are micron-scale and cannot be printed,
  so the template substitutes mm-scale nub arrays and the card is scored on the segmental
  layout, not the microstructure.'
provenance:
  query: insect smooth adhesive pad arolium
  seed: g019
  source: openalex
  worker: g019
  batch: 3
---

# Segmental tarsal friction pad chain

Organism: Phasmatodea (stick and leaf insects) - Medauroidea extradentata, Clonaria conformans, Carausius morosus; euplantulae.

Structure. The sole is not one pad but a chain: a pair of heel-like euplantulae at the distal end of each of the four proximal tarsomeres, sometimes a fifth on the distal segment, separated by more heavily sclerotized cuticle. Nine kinds of surface are found across the group - entirely smooth, flat pads, plateaus, coarse, maze, ridges, pointed acanthae, hairs, and conical nubs in three aspect-ratio classes.

Function. These pads make friction, not adhesion: pressed onto the substrate they generate large friction coefficients from shear and negligible pull-off, which is what anchors and propels the animal. Their segmentation lets the sole adjust to the profile of twigs and leaves, and the surface type tracks the habitat - smooth pads favour tree-dwellers, nubby pads favour ground-dwellers.

Mechanism. Each small land conforms to the local asperities under normal load, so holding force is bought by pushing harder, which the host jaw can do directly, rather than by sticking. The euplantular cuticle is measurably stiffer and less adhesive than the arolium on the same tarsus, so the land resists being peeled and stays in shear contact. Where present, conical outgrowths add asperity interlock on loose or rough ground, their aspect ratio being the variable that shifts between ecomorphs.

Scale: organism 0.3 to 2 mm; proposed brick 30 to 80 mm.

References:
- The Evolution of Tarsal Adhesive Microstructures in Stick and Leaf Insects (Phasmatodea) (2018), doi:10.3389/fevo.2018.00069
- Comparative analysis of the ultrastructure and adhesive secretion pathways of different smooth attachment pads of the stick insect Medauroidea extradentata (Phasmatodea) (2024), doi:10.3762/bjnano.15.52
- Comparative Analysis of Mechanical Properties of Arolium and Euplantulae in Medauroidea extradentata (Phasmatodea), Using In Vivo Atomic Force Microscopy, Supports Functional Specialization of both Types of Attachment Pads (2025), doi:10.1002/admi.202500616

Notes. OVERLAP: partly covered by pad_microspine (Hinged microspine array in soft pad, caterpillar and cockroach leg spines) and by Caterpillar asymmetric-friction foot array, and the segmented sole echoes pad_plain's tpu_fingertip_cap_over_rigid_link. New here: a chain of segment-borne soft lands whose force law is friction (load-proportional, no pull-off) rather than adhesion, and a nine-class surface vocabulary with an ecomorph rule (smooth for canopy, nubby for ground) that a template family can span directly. Best fit of the three pad cards for the wiping task, because it needs no fluid, no vacuum and no extra actuator - the host jaw's own press force makes the hold. Print scale chosen as a finger face carrying 3-5 lands. FDM EVIDENCE GAP: no printed version in this seed; the conical outgrowths are micron-scale and cannot be printed, so the template substitutes mm-scale nub arrays and the card is scored on the segmental layout, not the microstructure.
