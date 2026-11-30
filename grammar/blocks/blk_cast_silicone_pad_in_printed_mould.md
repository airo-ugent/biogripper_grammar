---
id: blk_cast_silicone_pad_in_printed_mould
name: Cast silicone pad in printed mould
organism: Mammalia digital pulp pad (Homo sapiens fingertip pulp and palmar pad over
  the phalanx)
structure: Soft silicone pads sit on the fingertip, on the intermediate phalanx of
  each finger and on the palm; each is cast in a two-part mould that is itself printed
  and released with the structural parts. The pad is a thick soft layer bonded to
  a stiff printed shell.
function: It gives compliant, high-friction contact at two stations per finger as
  well as in the palm, so a wrap grasp conforms locally to the object and resists
  slip while the hand senses nothing at the joints. It also takes the first yield
  in an overload, protecting the phalanx behind it.
mechanism: 'A soft skin over a stiff core deforms into the object''s local curvature,
  raising real contact area and friction at low normal load, and its graded thickness
  lets the intermediate phalanx contribute to containment, not just the tip. Under
  overload the pad and then the printed phalanx yield first and the part is reprinted.
  For a brick library the transferable element is the recipe: print the mould cavity,
  cast the pad, so a single-material FDM finger still gets a soft contact face.'
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 12.0
- 25.0
fdm_evidence:
- Two-part moulds for the fingertip, intermediate-phalanx and palm pads, printed in
  PLA and released with the structural parts, Wang 2026
other_print_evidence:
- 'Compliant fingertip and palm contact pads cast from soft silicone into the printed
  two-part moulds (process: casting, mould printed by FDM), Wang 2026'
actuation:
- passive
- host_jaw
parameters:
- name: Pad stations per finger
  min: 2
  max: 2
  unit: count
  note: Fingertip plus intermediate phalanx (paper, Fig. 2b), plus palm pads.
- name: Pad thickness
  min: 2
  max: 5
  unit: mm
  note: Proposed range for a cast or printed soft layer at human fingertip scale;
    the source gives no thickness or Shore value.
- name: Pad footprint (pulp face)
  min: 10
  max: 18
  unit: mm
  note: Adult human fingertip pulp; not reported by the source.
- name: Pad hardness
  min: null
  max: null
  unit: Shore 00
  note: Source says only 'soft silicone'; durometer not stated.
- name: Mould parting planes
  min: 2
  max: 2
  unit: count
  note: Two-part printed mould per pad (paper, fabrication section).
- name: Print layer height for the mould face
  min: null
  max: null
  unit: mm
  note: The paper states a layer height and nozzle for the PLA parts, chosen for stiffness
    and dimensional accuracy; both values are blanked in our extraction.
references:
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.7
status: rejected
restricted: false
notes: 'Overlap: the pad_plain brick (blk_mammalian_fingertip_digital_pulp, blk_heel_pad_compartmented_lattice),
  blk_human_palmar_pad_with_foam_core (pad_pocket), blk_human_fingertip_dual_stiffness_pad
  and blk_shearing_skin_of_the_finger_pad. The increment is a fabrication route plus
  a placement rule: a printed two-part mould cast with silicone, and pads on the intermediate
  phalanx as well as the tip, which is a cheap way to make a wrap grasp contain the
  object. fdm_evidence is about the mould, not the pad; the pad itself is cast, so
  it is listed under other_print_evidence and the distinction is deliberate rather
  than inferred. bio_scale_mm is the fingertip pulp unit, print_scale_mm a printed-and-cast
  fingertip cap; neither from the source. Confidence 0.7 because the cast half of
  the recipe is not FDM, though an all-filament version (TPU skin over a PETG core)
  should reproduce the function. The extraction also blanks mass/price body-text figures
  but Table 1 values (374 g, USD 314, 7 actuated DoFs) survived and are used above.'
provenance:
  query: Aero Hand Open
  seed: f04
  source: arxiv
  worker: f04
  batch: 2
---

# Cast silicone pad in printed mould

Organism: Mammalia digital pulp pad (Homo sapiens fingertip pulp and palmar pad over the phalanx).

Structure. Soft silicone pads sit on the fingertip, on the intermediate phalanx of each finger and on the palm; each is cast in a two-part mould that is itself printed and released with the structural parts. The pad is a thick soft layer bonded to a stiff printed shell.

Function. It gives compliant, high-friction contact at two stations per finger as well as in the palm, so a wrap grasp conforms locally to the object and resists slip while the hand senses nothing at the joints. It also takes the first yield in an overload, protecting the phalanx behind it.

Mechanism. A soft skin over a stiff core deforms into the object's local curvature, raising real contact area and friction at low normal load, and its graded thickness lets the intermediate phalanx contribute to containment, not just the tip. Under overload the pad and then the printed phalanx yield first and the part is reprinted. For a brick library the transferable element is the recipe: print the mould cavity, cast the pad, so a single-material FDM finger still gets a soft contact face.

Scale: organism 10 to 20 mm; proposed brick 12 to 25 mm.

FDM evidence:
- Two-part moulds for the fingertip, intermediate-phalanx and palm pads, printed in PLA and released with the structural parts, Wang 2026

Other print evidence (not FDM):
- Compliant fingertip and palm contact pads cast from soft silicone into the printed two-part moulds (process: casting, mould printed by FDM), Wang 2026

References:
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578

Notes. Overlap: the pad_plain brick (blk_mammalian_fingertip_digital_pulp, blk_heel_pad_compartmented_lattice), blk_human_palmar_pad_with_foam_core (pad_pocket), blk_human_fingertip_dual_stiffness_pad and blk_shearing_skin_of_the_finger_pad. The increment is a fabrication route plus a placement rule: a printed two-part mould cast with silicone, and pads on the intermediate phalanx as well as the tip, which is a cheap way to make a wrap grasp contain the object. fdm_evidence is about the mould, not the pad; the pad itself is cast, so it is listed under other_print_evidence and the distinction is deliberate rather than inferred. bio_scale_mm is the fingertip pulp unit, print_scale_mm a printed-and-cast fingertip cap; neither from the source. Confidence 0.7 because the cast half of the recipe is not FDM, though an all-filament version (TPU skin over a PETG core) should reproduce the function. The extraction also blanks mass/price body-text figures but Table 1 values (374 g, USD 314, 7 actuated DoFs) survived and are used above.
