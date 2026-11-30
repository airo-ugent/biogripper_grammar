---
id: blk_roughness_matched_beetle_claw
name: Roughness-matched beetle claw interlocking
organism: Pachnoda marginata (Congo rose chafer, Scarabaeidae), pretarsal claws; Monochamus
  alternatus for claw dimensions
structure: A pair of hard, curved, sharply pointed claws at the end of each tarsus,
  standing proud of the soft hairy pads. The claw wall is a stiff cuticle composite
  that bends and finally fractures rather than wearing down.
function: Gives the beetle its slide-resisting grip on coarse ground and bark by hooking
  surface irregularities, and it is the structure that carries the load when a surface
  is too rough for adhesive setae to touch it.
mechanism: Grip is set by the size ratio between the substrate asperity (roughness
  Ra or mean particle diameter) and the claw tip diameter, not by the claw force alone.
  When asperities are much larger than the tip the tip drops into the gaps and interlocks,
  so attachment rises steeply and then saturates as texture coarsens further; when
  asperities are comparable to or finer than the tip, the claw rides on the particles
  and the contact friction of the claw material governs.
bio_scale_mm:
- 0.008
- 0.604
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: claw tip width
  min: 0.3
  max: 1.5
  unit: mm
  note: insect value 0.008 mm (Monochamus cryo-SEM); the FDM floor is about one extrusion
    width, so only the ratio to the asperity transfers
- name: claw length
  min: 5
  max: 15
  unit: mm
  note: insect value 0.604 mm (Voigt 2017), roughly 10-25x scale-up
- name: engaged asperity size
  min: 1
  max: 10
  unit: mm
  note: grits, perforations, foam cells, weld beads the brick is meant to catch
- name: asperity to tip-width ratio
  min: 1
  max: 10
  unit: ratio
  note: 'the governing variable in Dai 2002: above ~1 the claw interlocks, at or below
    1 it is plain friction; the source gives the rule, not a threshold number'
- name: claws per contact element
  min: 2
  max: 8
  unit: count
  note: one pair per insect foot; a fingertip pad carries several pairs in a staggered
    field
- name: claw face strength target
  min: 143
  max: 684
  unit: MPa bending stress at fracture
  note: measured for the insect claw in fracture tests (Dai 2002); read as a hard
    PETG/PA face over a TPU root, not a filament datasheet value
- name: claw arc angle
  min: 90
  max: 180
  unit: deg
  note: curved claws, taken from cryo-SEM Fig. 2b of Voigt 2017; not numerically measured
    there
references:
- doi: 10.1242/jeb.205.16.2479
  arxiv: null
  title: Roughness-dependent friction force of the tarsal claw system in the beetlePachnoda
    marginata(Coleoptera, Scarabaeidae)
  year: 2002
  resolved: true
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
tags:
- adhere
- grasp
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_beetle_claw_spiny_interlocking_grip (Coleoptera, general) and
  blk_insect_claw_frictional_self_lock_on (which already names Pachnoda marginata).
  What this card adds over them: an explicit design rule stated as a dimensionless
  group (asperity size vs tip width, with the saturation of grip beyond it), and the
  cuticle fracture-stress figure as a hard-face requirement for a two-material printed
  claw. Scale caveat: bio_scale_mm min is the 8 um claw tip width and max is the 0.604
  mm claw length measured on Monochamus alternatus (Voigt 2017, full text read) because
  Dai 2002 gives the size law without a claw dimension in the abstract I saw. print_scale_mm
  12-40 mm is a claw-bearing fingertip element; the ratio, not the absolute size,
  is what is reproduced (a 0.3-0.5 mm printed tip on 1-5 mm asperities). No source
  in this seed printed anything, so both evidence lists are empty. The batch hit Zi,
  Xu, Tian and Ding 2022, A mechanical adhesive gripper inspired by beetle claw for
  a rock climbing robot (10.1016/j.mechmachtheory.2022.105168, OA at https://doi.org/10.2139/ssrn.4133210)
  is the obvious FDM-evidence lead but its hit carried an empty abstract, so it is
  not cited here; likewise Bußhardt and Gorb 2014 (10.1007/s00359-014-0896-0) for
  the claw retractor that would justify the tendon option.'
provenance:
  query: beetle tarsal claw attachment
  seed: b001
  source: openalex
  worker: b001
  batch: 3
---

# Roughness-matched beetle claw interlocking

Organism: Pachnoda marginata (Congo rose chafer, Scarabaeidae), pretarsal claws; Monochamus alternatus for claw dimensions.

Structure. A pair of hard, curved, sharply pointed claws at the end of each tarsus, standing proud of the soft hairy pads. The claw wall is a stiff cuticle composite that bends and finally fractures rather than wearing down.

Function. Gives the beetle its slide-resisting grip on coarse ground and bark by hooking surface irregularities, and it is the structure that carries the load when a surface is too rough for adhesive setae to touch it.

Mechanism. Grip is set by the size ratio between the substrate asperity (roughness Ra or mean particle diameter) and the claw tip diameter, not by the claw force alone. When asperities are much larger than the tip the tip drops into the gaps and interlocks, so attachment rises steeply and then saturates as texture coarsens further; when asperities are comparable to or finer than the tip, the claw rides on the particles and the contact friction of the claw material governs.

Scale: organism 0.008 to 0.604 mm; proposed brick 12 to 40 mm.

References:
- Roughness-dependent friction force of the tarsal claw system in the beetlePachnoda marginata(Coleoptera, Scarabaeidae) (2002), doi:10.1242/jeb.205.16.2479
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5

Notes. Overlaps blk_beetle_claw_spiny_interlocking_grip (Coleoptera, general) and blk_insect_claw_frictional_self_lock_on (which already names Pachnoda marginata). What this card adds over them: an explicit design rule stated as a dimensionless group (asperity size vs tip width, with the saturation of grip beyond it), and the cuticle fracture-stress figure as a hard-face requirement for a two-material printed claw. Scale caveat: bio_scale_mm min is the 8 um claw tip width and max is the 0.604 mm claw length measured on Monochamus alternatus (Voigt 2017, full text read) because Dai 2002 gives the size law without a claw dimension in the abstract I saw. print_scale_mm 12-40 mm is a claw-bearing fingertip element; the ratio, not the absolute size, is what is reproduced (a 0.3-0.5 mm printed tip on 1-5 mm asperities). No source in this seed printed anything, so both evidence lists are empty. The batch hit Zi, Xu, Tian and Ding 2022, A mechanical adhesive gripper inspired by beetle claw for a rock climbing robot (10.1016/j.mechmachtheory.2022.105168, OA at https://doi.org/10.2139/ssrn.4133210) is the obvious FDM-evidence lead but its hit carried an empty abstract, so it is not cited here; likewise Bußhardt and Gorb 2014 (10.1007/s00359-014-0896-0) for the claw retractor that would justify the tendon option.
