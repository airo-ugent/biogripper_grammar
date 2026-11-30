---
id: blk_cable_stiffened_beetle_tarsal_chain
name: Cable-stiffened beetle tarsal chain
organism: Mecynorhina torquata (plaintain flower beetle, Cetoniidae) - foreleg tarsus
structure: Five hollow, roughly cylindrical tarsomeres in series, each joined to the
  next by a ball-and-socket cuticle articulation bridged underneath by an elastic
  arthrodial membrane. A single tendon runs the length of the chain from a claw retractor
  in the tibia, with a tarsal promotor muscle at the end of the basitarsus.
function: Lets the foot bend into and hook a 2 mm mesh during stance, then pull free
  on the swing phase without obstruction; the tibia-to-claw angle went from 27.7 degrees
  on a continuous surface to 55.7 degrees on mesh while step cycle time barely changed.
mechanism: Pulling the tendon loads the sockets and ventral membrane in tension, so
  the chain bends inward and turns stiff, which is what makes a secure hooked attachment;
  cutting the membrane of the third tarsomere removed that stiffness and the claws
  could no longer hold. Left compliant, the same chain passively angles and rights
  the claws so an entangled tip is drawn out instead of jamming. Rigidifying the tarsus
  with heat-shrink tubing kept attachment but the beetle then struggled to draw its
  claws out, so one line sets pose and stiffness together and the compliant state
  is needed for release.
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- ABS-like resin tarsal chain (five links, T1-T5) printed on an ANYCUBIC Photon Mono,
  driven by a string tendon with steel alloy compression springs standing in for the
  elastic membrane, Tran-Ngoc 2022
actuation:
- tendon
- servo
- passive
parameters:
- name: tarsomeres in chain
  min: 3
  max: 6
  unit: count
  note: beetle tarsus has 5; the printed copy is a 5-link chain
- name: tibia-to-claw bending angle
  min: 27.7
  max: 55.7
  unit: deg
  note: 55.7 +/- 4.4 deg on 2 mm mesh, 27.7 +/- 5.4 deg on a continuous surface; design
    travel for the printed chain
- name: joint return spring rate
  min: 0.54
  max: 0.54
  unit: N/mm
  note: steel compression spring replacing the ventral elastic membrane
- name: joint spring outer diameter
  min: 4.5
  max: 4.5
  unit: mm
  note: spring that fits inside the scaled-up printed link
- name: tarsomere outer diameter
  min: 1.5
  max: 2.0
  unit: mm
  note: heat-shrink tube used to rigidify the beetle tarsus had 2 mm diameter
- name: substrate asperity spacing
  min: 2
  max: 25
  unit: mm
  note: 2 mm polyester mesh walked by the beetle; 25 mm nylon mesh used to test the
    printed tarsus
- name: scale-up factor from insect
  min: 8
  max: 8
  unit: x
  note: beetle tibia-tarsus trajectory scaled eight times to fit the robotic leg
- name: stiffening cable stroke
  min: null
  max: null
  unit: mm
  note: not given in the extracted text; one string both bends and stiffens the chain,
    so stroke is the template variable to sweep
references:
- doi: 10.1088/1748-3190/ac78b5
  arxiv: '2203.10918'
  title: A robotic leg inspired from an insect leg
  year: 2022
  resolved: true
tags:
- stiffen
- conform
- lock
- reach
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: repeats the family of blk_tarsal_chain_with_torsion_spring_return
  (Coleoptera tarsal chain) and blk_compliant_insect_tarsal_wrist, and shares the
  membrane hinge of blk_arthropod_arthrodial_membrane_hinge. What it adds: a printed
  physical copy that reproduces the chain, plus the bimodal stiffness evidence (cut
  membrane = no attachment; tubed rigid tarsus = cannot detach) which is the attach/release
  argument a stiffness-switching brick needs, and the numbers 0.54 N/mm, 4.5 mm, 27.7/55.7
  deg, 8x. BIO SCALE: the source reports no tarsus length in mm - range inferred from
  5-7 cm male body length, a 2 mm-diameter tube that sheathes the tarsus, and 2 mm
  mesh gaps the claws penetrate; hence 2-12 mm. PRINT SCALE: 8x that chain (40-80
  mm), matching the source''s own scale-up and its 4.5 mm springs, and sized as a
  distal finger or fingertip segment for a cobot gripper. FDM: none - the ANYCUBIC
  Photon Mono is a vat-photopolymer machine and the paper only names an ABS-like material,
  so by the rules it goes to other_print_evidence, not fdm_evidence; the link sizes
  and spring seats are trivially re-printable in TPU (membrane) plus PETG or PLA (socket
  shells), which is my inference, not the source''s. LIMIT: the extract stops at 20k
  characters inside section 3.2, so the hooking-force and vertical-force magnitudes
  from the printed tarsus were not seen. No embedded instructions in the fetched text.'
provenance:
  query: insect claw
  seed: b011
  source: arxiv
  worker: b011
  batch: 3
---

# Cable-stiffened beetle tarsal chain

Organism: Mecynorhina torquata (plaintain flower beetle, Cetoniidae) - foreleg tarsus.

Structure. Five hollow, roughly cylindrical tarsomeres in series, each joined to the next by a ball-and-socket cuticle articulation bridged underneath by an elastic arthrodial membrane. A single tendon runs the length of the chain from a claw retractor in the tibia, with a tarsal promotor muscle at the end of the basitarsus.

Function. Lets the foot bend into and hook a 2 mm mesh during stance, then pull free on the swing phase without obstruction; the tibia-to-claw angle went from 27.7 degrees on a continuous surface to 55.7 degrees on mesh while step cycle time barely changed.

Mechanism. Pulling the tendon loads the sockets and ventral membrane in tension, so the chain bends inward and turns stiff, which is what makes a secure hooked attachment; cutting the membrane of the third tarsomere removed that stiffness and the claws could no longer hold. Left compliant, the same chain passively angles and rights the claws so an entangled tip is drawn out instead of jamming. Rigidifying the tarsus with heat-shrink tubing kept attachment but the beetle then struggled to draw its claws out, so one line sets pose and stiffness together and the compliant state is needed for release.

Scale: organism 2 to 12 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- ABS-like resin tarsal chain (five links, T1-T5) printed on an ANYCUBIC Photon Mono, driven by a string tendon with steel alloy compression springs standing in for the elastic membrane, Tran-Ngoc 2022

References:
- A robotic leg inspired from an insect leg (2022), doi:10.1088/1748-3190/ac78b5

Notes. OVERLAP: repeats the family of blk_tarsal_chain_with_torsion_spring_return (Coleoptera tarsal chain) and blk_compliant_insect_tarsal_wrist, and shares the membrane hinge of blk_arthropod_arthrodial_membrane_hinge. What it adds: a printed physical copy that reproduces the chain, plus the bimodal stiffness evidence (cut membrane = no attachment; tubed rigid tarsus = cannot detach) which is the attach/release argument a stiffness-switching brick needs, and the numbers 0.54 N/mm, 4.5 mm, 27.7/55.7 deg, 8x. BIO SCALE: the source reports no tarsus length in mm - range inferred from 5-7 cm male body length, a 2 mm-diameter tube that sheathes the tarsus, and 2 mm mesh gaps the claws penetrate; hence 2-12 mm. PRINT SCALE: 8x that chain (40-80 mm), matching the source's own scale-up and its 4.5 mm springs, and sized as a distal finger or fingertip segment for a cobot gripper. FDM: none - the ANYCUBIC Photon Mono is a vat-photopolymer machine and the paper only names an ABS-like material, so by the rules it goes to other_print_evidence, not fdm_evidence; the link sizes and spring seats are trivially re-printable in TPU (membrane) plus PETG or PLA (socket shells), which is my inference, not the source's. LIMIT: the extract stops at 20k characters inside section 3.2, so the hooking-force and vertical-force magnitudes from the printed tarsus were not seen. No embedded instructions in the fetched text.
