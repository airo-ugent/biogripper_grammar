---
id: blk_guard_comb_tooth_array_for_media
name: Guard-comb tooth array for media standoff
organism: None reported (clipper guard comb; kin to the grooming combs already in
  the library as insect and bird combs)
structure: A spine carrying a row of parallel slender teeth with rounded tips, sized
  so hair passes between them; the printed variant keeps only an outer skin about
  1 mm thick instead of a solid body.
function: The teeth meter the gap between a moving edge and a soft surface and lift
  loose fibres as they pass - on a gripper, a comb face that holds a wiping cloth
  or sponge at a fixed standoff and strips lint off a pad.
mechanism: Tooth spacing selects what passes; tooth-root stress decides whether a
  knock survives. Dropping the printed comb from 1.67 m onto concrete broke the PLA
  parts while the ABS parts, solid and shell, held, and the 1 mm shell reached the
  same strength on about 28 per cent less material - root geometry and filament toughness,
  not tooth bulk, carry the load.
bio_scale_mm:
- 45.0
- 70.0
print_scale_mm:
- 35.0
- 60.0
fdm_evidence:
- hair-clipper guard comb printed as four FDM models - solid and 1 mm shell, in PLA
  and in ABS; PLA failed the drop test, ABS survived, shell ABS best, Ali 2022
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: body wall thickness
  min: 1.0
  max: null
  unit: mm
  note: the shell design; solid was the other arm
- name: printed body volume
  min: 6.72
  max: 9.37
  unit: cm3
  note: shell vs solid, same envelope
- name: impact test drop height
  min: 1670
  max: 1670
  unit: mm
  note: free fall from 5 ft onto concrete, friction coefficient 0.3 in the model;
    head-drop and leg-drop orientations
- name: tooth spacing
  min: null
  max: null
  unit: null
  note: not reported in the text read (design copied from a commercial Philips clipper
    guard)
- name: tooth length
  min: null
  max: null
  unit: null
  note: not reported in the text read
- name: tooth-root fillet
  min: null
  max: null
  unit: null
  note: not reported; failure was read off SEM fractography of the broken PLA part
references:
- doi: 10.3390/su14138071
  arxiv: null
  title: Investigation of the Impact Resistance Behavior of Customized Hair Clipper
    Comb Fabricated by Fused Deposition Modeling
  year: 2022
  resolved: true
tags:
- brush
- wipe
- clean
- conform
confidence: 0.65
status: parked
restricted: false
notes: 'OVERLAP: comb-shaped bricks already exist in the library - ''Antennal cleaner
  pass-through comb'', ''Angled-groove swappable bristle comb'', ''Duck bill lamellae
  sieve comb'', ''High-edge-count branching comb'' - none of them carry a printed-tooth
  durability number, and the low-confidence ''Ladybird wing toiletry comb'' note explicitly
  says bristles at 0.3-1.2 mm are the FDM weak point. This card is that missing mechanical
  evidence for comb and scraper teeth. bio_scale_mm [45, 70] and print_scale_mm [35,
  60] are my estimate of a clipper-guard envelope: the paper reports printed volumes
  (9.37 cm3 solid, 6.72 cm3 shell) and drop height but no outer dimensions. MATERIAL
  CAVEAT: the surviving arm is ABS, which is outside the TPU/PETG/PLA set, so the
  transferable result is only ''unfilled PLA teeth are the brittle arm and a 1 mm
  shell is not the weak spot'' - it does not show PETG or TPU teeth passing anything.
  No embedded instruction found in the fetched text.'
provenance:
  query: 3D printed hair fused deposition modeling
  seed: p016
  source: openalex
  worker: p016
  batch: 3
---

# Guard-comb tooth array for media standoff

Organism: None reported (clipper guard comb; kin to the grooming combs already in the library as insect and bird combs).

Structure. A spine carrying a row of parallel slender teeth with rounded tips, sized so hair passes between them; the printed variant keeps only an outer skin about 1 mm thick instead of a solid body.

Function. The teeth meter the gap between a moving edge and a soft surface and lift loose fibres as they pass - on a gripper, a comb face that holds a wiping cloth or sponge at a fixed standoff and strips lint off a pad.

Mechanism. Tooth spacing selects what passes; tooth-root stress decides whether a knock survives. Dropping the printed comb from 1.67 m onto concrete broke the PLA parts while the ABS parts, solid and shell, held, and the 1 mm shell reached the same strength on about 28 per cent less material - root geometry and filament toughness, not tooth bulk, carry the load.

Scale: organism 45 to 70 mm; proposed brick 35 to 60 mm.

FDM evidence:
- hair-clipper guard comb printed as four FDM models - solid and 1 mm shell, in PLA and in ABS; PLA failed the drop test, ABS survived, shell ABS best, Ali 2022

References:
- Investigation of the Impact Resistance Behavior of Customized Hair Clipper Comb Fabricated by Fused Deposition Modeling (2022), doi:10.3390/su14138071

Notes. OVERLAP: comb-shaped bricks already exist in the library - 'Antennal cleaner pass-through comb', 'Angled-groove swappable bristle comb', 'Duck bill lamellae sieve comb', 'High-edge-count branching comb' - none of them carry a printed-tooth durability number, and the low-confidence 'Ladybird wing toiletry comb' note explicitly says bristles at 0.3-1.2 mm are the FDM weak point. This card is that missing mechanical evidence for comb and scraper teeth. bio_scale_mm [45, 70] and print_scale_mm [35, 60] are my estimate of a clipper-guard envelope: the paper reports printed volumes (9.37 cm3 solid, 6.72 cm3 shell) and drop height but no outer dimensions. MATERIAL CAVEAT: the surviving arm is ABS, which is outside the TPU/PETG/PLA set, so the transferable result is only 'unfilled PLA teeth are the brittle arm and a 1 mm shell is not the weak spot' - it does not show PETG or TPU teeth passing anything. No embedded instruction found in the fetched text.
