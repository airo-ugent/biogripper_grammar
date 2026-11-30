---
id: blk_squirrel_paw_pad_conforming_array
name: Squirrel paw-pad conforming array
organism: Epixerus ebii (African palm squirrel)
structure: Ten separate hairless pads on the palmar surface, five digital, three interdigital
  and two metacarpal, laid out in a concentric arc with flexion creases between them
  and the hypothenar pad larger than the thenar. Each pad is a thick cornified block
  (mean 75.54 um) over a collagen-rich dermis; the plantar surface drops the digital
  pads and keeps only four interdigital plus two metatarsal pads in the same arc.
function: Gives a climbing paw grip on bark and palm fronds while the digits still
  flex. Each island touches the substrate on its own, so the array keeps contact across
  an irregular curved surface.
mechanism: Gaps between discrete islands let each pad find its own part of the surface
  profile, so total contact survives over a wider range of object curvature than a
  monolithic pad of the same area. Flexion creases concentrate bending between islands,
  letting the array fold around a branch. The pads are hairless, so grip comes from
  the cornified face itself rather than from fur.
bio_scale_mm:
- 9.8
- 16.4
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_island_count
  min: 3
  max: 10
  unit: count
  note: forefoot has 10 pads (5 digital + 3 interdigital + 2 metacarpal); 3 is the
    practical minimum on one cobot fingertip
- name: pad_island_width_mm
  min: 2
  max: 8
  unit: mm
  note: bio paw is 9.8 to 10.9 mm across and carries 10 pads, so islands are ~1 to
    2 mm; scaled up for a gripper
- name: gap_between_islands_mm
  min: 0.8
  max: 4.0
  unit: mm
  note: web space between islands, widest where the interdigital pads sit
- name: arc_radius_mm
  min: 5
  max: 20
  unit: mm
  note: pads arranged in a concentric circle about the metacarpus; the arc radius
    sets the branch diameter it wraps
- name: island_protrusion_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: how far each pad stands proud of the backing so islands contact before the
    backing does
- name: crease_depth_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: flexion crease as a living hinge between islands; printable as a V-groove
    in one pass
- name: metacarpal_to_digital_area_ratio
  min: 1.0
  max: 2.0
  unit: ratio
  note: hypothenar larger than thenar, and the first interdigital pad is the largest
    interdigital; no absolute areas reported
references:
- doi: 10.33899/ijvs.2019.126047.1216
  arxiv: null
  title: Functional morphology of the trunk and paw pad skin of the African palm squirrel
    (Epixerus ebii)
  year: 2020
  resolved: true
tags:
- conform
- grasp
- wrap
- wipe
confidence: 0.75
status: verified
restricted: false
notes: 'Single source, gross anatomy plus histology, no tribology, no print. The conforming
  benefit is my mechanical reading of the reported pad layout and of the concentric-arc
  arrangement; a printed coupon compared with a monolithic pad is the honest test,
  so confidence is set below the plain-pad card. Overlap: offers pad_plain a segmented
  alternative and speaks directly to the concave bowl and inside-corner targets, and
  the arc of islands is a tip-level cousin of the palm hub. Rodent rather than primate,
  but returned by this seed and the same digital-pad family; bio_scale_mm is source-reported
  (palmar paw width 0.98 cm to plantar paw length 1.64 cm), though the paper gives
  no per-pad dimensions. print_scale_mm chosen as a cobot fingertip pad, not from
  a printed model.'
provenance:
  query: primate palm friction ridged skin
  seed: s057
  source: openalex
  worker: s057
  batch: 1
---

# Squirrel paw-pad conforming array

Organism: Epixerus ebii (African palm squirrel).

Structure. Ten separate hairless pads on the palmar surface, five digital, three interdigital and two metacarpal, laid out in a concentric arc with flexion creases between them and the hypothenar pad larger than the thenar. Each pad is a thick cornified block (mean 75.54 um) over a collagen-rich dermis; the plantar surface drops the digital pads and keeps only four interdigital plus two metatarsal pads in the same arc.

Function. Gives a climbing paw grip on bark and palm fronds while the digits still flex. Each island touches the substrate on its own, so the array keeps contact across an irregular curved surface.

Mechanism. Gaps between discrete islands let each pad find its own part of the surface profile, so total contact survives over a wider range of object curvature than a monolithic pad of the same area. Flexion creases concentrate bending between islands, letting the array fold around a branch. The pads are hairless, so grip comes from the cornified face itself rather than from fur.

Scale: organism 9.8 to 16.4 mm; proposed brick 15 to 35 mm.

References:
- Functional morphology of the trunk and paw pad skin of the African palm squirrel (Epixerus ebii) (2020), doi:10.33899/ijvs.2019.126047.1216

Notes. Single source, gross anatomy plus histology, no tribology, no print. The conforming benefit is my mechanical reading of the reported pad layout and of the concentric-arc arrangement; a printed coupon compared with a monolithic pad is the honest test, so confidence is set below the plain-pad card. Overlap: offers pad_plain a segmented alternative and speaks directly to the concave bowl and inside-corner targets, and the arc of islands is a tip-level cousin of the palm hub. Rodent rather than primate, but returned by this seed and the same digital-pad family; bio_scale_mm is source-reported (palmar paw width 0.98 cm to plantar paw length 1.64 cm), though the paper gives no per-pad dimensions. print_scale_mm chosen as a cobot fingertip pad, not from a printed model.
