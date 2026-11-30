---
id: blk_fff_fuzzy_skin_hair_carpet
name: FFF fuzzy-skin hair carpet
organism: 'None in the sources (fused-filament process study); functional analogue:
  tenent setae carpets of insect tarsi and filiform papillae combs of mammalian tongues'
structure: A dense carpet of fine polymer hairs standing off a fused-filament-printed
  surface, raised by the print itself rather than modelled as separate bristles. Hair
  length, density and stiffness are treated as outputs of the machine settings, which
  the source varies in a full-factorial plan.
function: Gives a fingertip or pad face that grips better in shear and whose water-holding
  changes with the same topography, so one skin serves both dry wiping friction and
  damp capillary grip on curved surfaces.
mechanism: Each hair is a short compliant cantilever, so load is shared over many
  thin contacts that bend into local curvature and interlock with substrate asperities
  instead of one flat patch skidding on top. The same micro-relief multiplies the
  surface energy of the base polymer, shifting the wetting state and therefore the
  meniscus/capillary term of adhesion when the pad is wet with cleaning medium.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Fuzzy (hairy) skin surfaces made by fused filament fabrication, with morphology,
  wettability and friction measured across a full-factorial plan of process settings;
  filament material not named in the bibliographic record, Vesco and Salvi 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hair length
  min: 0.5
  max: 5
  unit: mm
  note: proposed compliant range; no dimension in the source record
- name: hair pitch
  min: 0.4
  max: 2
  unit: mm
  note: floor set by nozzle/line width of an FFF machine; not from source
- name: layer height
  min: 0.1
  max: 0.4
  unit: mm
  note: from Gajjar 2024 (0.2-0.4) and Mukhangaliyeva 2023 (0.1)
- name: build angle
  min: 0
  max: 90
  unit: deg
  note: reported as the most significant factor on surface texture, Mukhangaliyeva
    2023
- name: nozzle temperature
  min: 200
  max: 220
  unit: degC
  note: Gajjar 2024; sets interlayer bonding, hence hair-root strength
- name: extrusion speed
  min: 40
  max: 60
  unit: mm/s
  note: lower feed improves bonding, Gajjar 2024; Mukhangaliyeva 2023 optimum 40 mm/s
- name: pad backing Shore class
  min: 60
  max: 95
  unit: Shore A
  note: proposed TPU backing so the carpet conforms; not from source
references:
- doi: 10.1007/s40964-025-01285-0
  arxiv: null
  title: 'Fuzzy skin in fused filament fabrication: enhancing morphology, wettability,
    and friction through a full-factorial experimental plan'
  year: 2025
  resolved: true
- doi: 10.1007/s40964-024-00704-y
  arxiv: null
  title: Effects of key process parameters on tensile properties and interlayer bonding
    behavior of 3D printed PLA using fused filament fabrication
  year: 2024
  resolved: true
- doi: 10.1109/icmae59650.2023.10424531
  arxiv: null
  title: Optimization of Dimensional Accuracy and Surface Roughness of Fused Filament
    Fabrication Printed Hip Implants
  year: 2023
  resolved: true
tags:
- adhere
- wipe
- brush
- clean
- grasp
confidence: 0.5
status: parked
restricted: false
notes: 'Overlap: same family as pad_bristle, blk_angled_bristle_array_anisotropic
  and blk_tapered_rooted_hair_bristle_array; what it adds is an FFF route to a hair
  carpet that needs no separate bristle geometry and no resin casting or mould. Explicitly
  NOT a gecko-seta brick: FFF hairs are sub-millimetre to millimetre, two orders coarser
  than blk_gecko_setal_fibrillar_array, so it competes with papillae/bristle bricks,
  not with dry-adhesion setae. Doubts: the hit carries no abstract, so hair dimensions,
  polymer, and the factor levels of the full-factorial plan are all unknown to me
  and the parameter ranges above are mine, not the paper''s; fuzzy skin is normally
  reported on stiff filament and it is untested here whether TPU hairs stand up rather
  than mat. bio_scale_mm [1,20] is the setae-field/papillae-comb scale of the analogue
  appendage and is general knowledge, not reported by any source in this hit set.
  print_scale_mm [20,60] is a fingertip friction tile, chosen so a 40 mm face carries
  roughly 100-400 hair roots at the proposed pitch. The two text_file pointers in
  hits/g010.json (03.txt, 07.txt) are absent from the worktree, so nothing here comes
  from full text.'
provenance:
  query: fused filament printed micropillar friction surface
  seed: g010
  source: s2
  worker: g010
  batch: 3
---

# FFF fuzzy-skin hair carpet

Organism: None in the sources (fused-filament process study); functional analogue: tenent setae carpets of insect tarsi and filiform papillae combs of mammalian tongues.

Structure. A dense carpet of fine polymer hairs standing off a fused-filament-printed surface, raised by the print itself rather than modelled as separate bristles. Hair length, density and stiffness are treated as outputs of the machine settings, which the source varies in a full-factorial plan.

Function. Gives a fingertip or pad face that grips better in shear and whose water-holding changes with the same topography, so one skin serves both dry wiping friction and damp capillary grip on curved surfaces.

Mechanism. Each hair is a short compliant cantilever, so load is shared over many thin contacts that bend into local curvature and interlock with substrate asperities instead of one flat patch skidding on top. The same micro-relief multiplies the surface energy of the base polymer, shifting the wetting state and therefore the meniscus/capillary term of adhesion when the pad is wet with cleaning medium.

Scale: organism 1 to 20 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Fuzzy (hairy) skin surfaces made by fused filament fabrication, with morphology, wettability and friction measured across a full-factorial plan of process settings; filament material not named in the bibliographic record, Vesco and Salvi 2025

References:
- Fuzzy skin in fused filament fabrication: enhancing morphology, wettability, and friction through a full-factorial experimental plan (2025), doi:10.1007/s40964-025-01285-0
- Effects of key process parameters on tensile properties and interlayer bonding behavior of 3D printed PLA using fused filament fabrication (2024), doi:10.1007/s40964-024-00704-y
- Optimization of Dimensional Accuracy and Surface Roughness of Fused Filament Fabrication Printed Hip Implants (2023), doi:10.1109/icmae59650.2023.10424531

Notes. Overlap: same family as pad_bristle, blk_angled_bristle_array_anisotropic and blk_tapered_rooted_hair_bristle_array; what it adds is an FFF route to a hair carpet that needs no separate bristle geometry and no resin casting or mould. Explicitly NOT a gecko-seta brick: FFF hairs are sub-millimetre to millimetre, two orders coarser than blk_gecko_setal_fibrillar_array, so it competes with papillae/bristle bricks, not with dry-adhesion setae. Doubts: the hit carries no abstract, so hair dimensions, polymer, and the factor levels of the full-factorial plan are all unknown to me and the parameter ranges above are mine, not the paper's; fuzzy skin is normally reported on stiff filament and it is untested here whether TPU hairs stand up rather than mat. bio_scale_mm [1,20] is the setae-field/papillae-comb scale of the analogue appendage and is general knowledge, not reported by any source in this hit set. print_scale_mm [20,60] is a fingertip friction tile, chosen so a 40 mm face carries roughly 100-400 hair roots at the proposed pitch. The two text_file pointers in hits/g010.json (03.txt, 07.txt) are absent from the worktree, so nothing here comes from full text.
