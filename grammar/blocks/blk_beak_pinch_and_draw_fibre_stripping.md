---
id: blk_beak_pinch_and_draw_fibre_stripping
name: Beak pinch-and-draw fibre stripping tomia
organism: Passer domesticus (house sparrow) and Carpodacus mexicanus (house finch)
structure: The closed beak works as two hard keratin sheath edges pressed onto the
  soft tongue and palate, giving a narrow hard line contact that can take a single
  free fibre end. The feet anchor the object while the tip pulls, so jaws and feet
  form a three-point grip.
function: Urban house sparrows and house finches rip and unweave cotton fibres out
  of discarded cigarette butts and line the nest cup with the fluff. It turns a manufactured
  textile into soft loose media with no cutting tool.
mechanism: One tomial edge catches a free fibre end while the feet and the opposite
  jaw hold the butt, so a draw-back stroke puts the weave in tension and peels fluff
  off the filter. The grip is anisotropic - the hard edges slide forward over the
  weave and catch going back - so short repeated pulls ratchet fibres loose. The same
  light pinch then carries the fluff and packs it into the lining layer.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: tomial land width
  min: 0.1
  max: 0.8
  unit: mm
  note: flat catching land on the closing edge; design range, printable at 0.2 mm
    nozzle width
- name: catch face angle
  min: 15
  max: 60
  unit: deg
  note: scarf of the land against the pull direction; sets how hard fibres catch
- name: anvil pad thickness
  min: 1
  max: 4
  unit: mm
  note: compliant inner pad standing in for tongue/palate
- name: anvil ridge pitch
  min: 0.8
  max: 3
  unit: mm
  note: transverse ridges on the pad that hold a fibre against draw-out
- name: anvil ridge height
  min: 0.3
  max: 1.2
  unit: mm
  note: keeps the hard land proud of the fibre while the pad conforms
- name: grip length along tip
  min: 3
  max: 15
  unit: mm
  note: usable length of the edge before the jaw base interferes
- name: pull stroke amplitude
  min: 5
  max: 25
  unit: mm
  note: draw-back travel per stripping stroke
- name: pad durometer
  min: 60
  max: 95
  unit: Shore A
  note: TPU range for the compliant side; the anvil side stays rigid
references:
- doi: 10.3389/fevo.2017.00004
  arxiv: null
  title: Anthropogenic Nest Materials May Increase Breeding Costs for Urban Birds
  year: 2017
  resolved: true
- doi: 10.1111/1365-2656.14078
  arxiv: null
  title: Anthropogenic nest material use in a global sample of birds
  year: 2024
  resolved: true
- doi: 10.1098/rstb.2022.0157
  arxiv: null
  title: 'Bird nest building: visions for the future'
  year: 2023
  resolved: true
tags:
- grasp
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Media-handling brick for the hard/soft pinch: a rigid hooked land on the closing
  side against a ridged TPU anvil pad, so a pull stroke catches and strips a fibre
  or lifts one layer of a cloth stack instead of sliding off it. Direct fit to M1/M2
  (picking a flat and a crumpled cloth, separating a layer) and to feeding media at
  a brush station. The behaviour is stated in Suárez-Rodríguez 2017 (10.3389/fevo.2017.00004):
  ''the ripping-of and unweaving of cigarette butts to line nests'', and those birds
  ''weave anthropogenic materials'' into the lining; Sheard 2024 (10.1111/1365-2656.14078)
  shows this flexibility tracks material availability, i.e. the same grip works across
  very different media. OVERLAP: anisotropy is the same idea as pad_scales (blk_snake_scale,
  ventral scales), but the mechanism differs - there the whole surface is directional,
  here directionality comes from one hard land plus a compliant anvil in a jaw pair;
  merge with pad_scales only if the curator wants a single anisotropic-tip family.
  Also adjacent to pad_bristle (a comb catches) - this card has no bristles. EVIDENCE
  GAPS: no printing anywhere in this set, and no source gives the tomial geometry;
  all eight parameters are design ranges, none source values. bio_scale_mm [10,20]
  is an estimate for a 20-30 g passerine beak, not a reported measurement. print_scale_mm
  15-45 = a tip/pad insert on an existing fingertip. PRINT ARGUMENT: a 0.1-0.8 mm
  land is at the edge of FDM; print the land in PLA or PETG on the rigid shell and
  the anvil as a 1-4 mm TPU overmould or a separate press-in pad, or scale the land
  up to 0.4 mm and accept a blunter catch. DOUBT: the paper is about genotoxicity,
  not mechanics - the fibre-stripping act is quoted from its introduction, so the
  anisotropy claim is mine, not measured.'
provenance:
  query: bird beak nest material manipulation
  seed: s182
  source: openalex
  worker: s182
  batch: 1
---

# Beak pinch-and-draw fibre stripping tomia

Organism: Passer domesticus (house sparrow) and Carpodacus mexicanus (house finch).

Structure. The closed beak works as two hard keratin sheath edges pressed onto the soft tongue and palate, giving a narrow hard line contact that can take a single free fibre end. The feet anchor the object while the tip pulls, so jaws and feet form a three-point grip.

Function. Urban house sparrows and house finches rip and unweave cotton fibres out of discarded cigarette butts and line the nest cup with the fluff. It turns a manufactured textile into soft loose media with no cutting tool.

Mechanism. One tomial edge catches a free fibre end while the feet and the opposite jaw hold the butt, so a draw-back stroke puts the weave in tension and peels fluff off the filter. The grip is anisotropic - the hard edges slide forward over the weave and catch going back - so short repeated pulls ratchet fibres loose. The same light pinch then carries the fluff and packs it into the lining layer.

Scale: organism 10 to 20 mm; proposed brick 15 to 45 mm.

References:
- Anthropogenic Nest Materials May Increase Breeding Costs for Urban Birds (2017), doi:10.3389/fevo.2017.00004
- Anthropogenic nest material use in a global sample of birds (2024), doi:10.1111/1365-2656.14078
- Bird nest building: visions for the future (2023), doi:10.1098/rstb.2022.0157

Notes. Media-handling brick for the hard/soft pinch: a rigid hooked land on the closing side against a ridged TPU anvil pad, so a pull stroke catches and strips a fibre or lifts one layer of a cloth stack instead of sliding off it. Direct fit to M1/M2 (picking a flat and a crumpled cloth, separating a layer) and to feeding media at a brush station. The behaviour is stated in Suárez-Rodríguez 2017 (10.3389/fevo.2017.00004): 'the ripping-of and unweaving of cigarette butts to line nests', and those birds 'weave anthropogenic materials' into the lining; Sheard 2024 (10.1111/1365-2656.14078) shows this flexibility tracks material availability, i.e. the same grip works across very different media. OVERLAP: anisotropy is the same idea as pad_scales (blk_snake_scale, ventral scales), but the mechanism differs - there the whole surface is directional, here directionality comes from one hard land plus a compliant anvil in a jaw pair; merge with pad_scales only if the curator wants a single anisotropic-tip family. Also adjacent to pad_bristle (a comb catches) - this card has no bristles. EVIDENCE GAPS: no printing anywhere in this set, and no source gives the tomial geometry; all eight parameters are design ranges, none source values. bio_scale_mm [10,20] is an estimate for a 20-30 g passerine beak, not a reported measurement. print_scale_mm 15-45 = a tip/pad insert on an existing fingertip. PRINT ARGUMENT: a 0.1-0.8 mm land is at the edge of FDM; print the land in PLA or PETG on the rigid shell and the anvil as a 1-4 mm TPU overmould or a separate press-in pad, or scale the land up to 0.4 mm and accept a blunter catch. DOUBT: the paper is about genotoxicity, not mechanics - the fibre-stripping act is quoted from its introduction, so the anisotropy claim is mine, not measured.
