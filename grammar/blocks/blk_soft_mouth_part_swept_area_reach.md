---
id: blk_soft_mouth_part_swept_area_reach
name: Soft mouth-part swept-area reach extension
organism: Giraffa camelopardalis (giraffe) and Loxodonta africana (African elephant)
structure: The tongue (trunk in elephant) is an enlarged soft part that projects ahead
  of the jaws; in the allometric dataset it is measured as protrusion from the incisors
  or lower gum to the tip, and it is treated as adding a swept volume on top of the
  intradental mouth box built from jaw length, incisor width and muzzle diameter.
function: It multiplies the plant volume a bite can reach and lets the animal pick
  out soft leaves inside that volume, so bite mass and bite leaf mass rise together
  with body size instead of the animal taking bigger, poorer bites.
mechanism: Intradental mouth volume only scales to a power slightly under one on body
  mass, yet bites actually taken in the field scale near 1.75, and the gap is closed
  when the soft part's own volume - taken as the longest mouth part cubed - is added;
  swept volume is therefore set by extension length more than by gape. A slender compliant
  extension also narrows the effective muzzle, which is what lets a browser work between
  thorns and twigs where a wide grazer muzzle cannot enter.
bio_scale_mm:
- 200.0
- 1500.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: extension length ahead of the jaw line
  min: 40
  max: 140
  unit: mm
  note: proposed; the source measures this quantity in cm but its values were beyond
    the fetched text
- name: slenderness (extension length / tip width)
  min: 8
  max: 25
  unit: ratio
  note: proposed; browsers work with narrow muzzles and prehensile lips (Pretorius
    et al. 2016)
- name: swept volume gain over the jaw box
  min: 2
  max: 10
  unit: ratio
  note: soft-part volume is taken as the longest mouth part cubed, the term that makes
    bite volume scale near 1.75 on body mass
- name: extension wall thickness
  min: 1.2
  max: 3.0
  unit: mm
  note: proposed
- name: tip working pad diameter
  min: 6
  max: 18
  unit: mm
  note: proposed
- name: neck bend radius
  min: 25
  max: 120
  unit: mm
  note: proposed minimum before a printed neck kinks or goes too floppy
references:
- doi: 10.1111/azo.12121
  arxiv: null
  title: 'Why elephant have trunks and giraffe long tongues: how plants shape large
    herbivore mouth morphology'
  year: 2015
  resolved: true
tags:
- reach
- grasp
- wipe
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_log_spiral (SpiRobs-style continuous appendage) and taper; the
  new content is a design rule for the reach family - swept working volume grows with
  the cube of the compliant extension, so adding a slender soft neck beats widening
  the gripper - plus the narrow-vs-wide muzzle trade for browsers and grazers. This
  is the weakest card in the set mechanistically: it is an allometric argument, not
  an anatomy-to-hardware mapping, and the only numbers I could read are the species
  body-mass span (10-4850 kg) and the scaling exponents; tongue/trunk lengths were
  in the unread part of the PDF, so bio_scale_mm [200,1500] is my estimate for ''longest
  soft mouth part'' across the two named megaherbivores. print_scale_mm [40,140] chosen
  so the probe reaches a gap without buckling; long thin TPU will be floppy, hence
  the low 0.45 - PLA/PETG thin-wall with a tip pad is the safer print. Year note:
  the fetched full text is dated February 2015 (c) 2015 while the hit record says
  2016; I cite 2015 from the text.'
provenance:
  query: giraffe tongue prehensile
  seed: s073
  source: s2
  worker: s073
  batch: 1
---

# Soft mouth-part swept-area reach extension

Organism: Giraffa camelopardalis (giraffe) and Loxodonta africana (African elephant).

Structure. The tongue (trunk in elephant) is an enlarged soft part that projects ahead of the jaws; in the allometric dataset it is measured as protrusion from the incisors or lower gum to the tip, and it is treated as adding a swept volume on top of the intradental mouth box built from jaw length, incisor width and muzzle diameter.

Function. It multiplies the plant volume a bite can reach and lets the animal pick out soft leaves inside that volume, so bite mass and bite leaf mass rise together with body size instead of the animal taking bigger, poorer bites.

Mechanism. Intradental mouth volume only scales to a power slightly under one on body mass, yet bites actually taken in the field scale near 1.75, and the gap is closed when the soft part's own volume - taken as the longest mouth part cubed - is added; swept volume is therefore set by extension length more than by gape. A slender compliant extension also narrows the effective muzzle, which is what lets a browser work between thorns and twigs where a wide grazer muzzle cannot enter.

Scale: organism 200 to 1500 mm; proposed brick 40 to 140 mm.

References:
- Why elephant have trunks and giraffe long tongues: how plants shape large herbivore mouth morphology (2015), doi:10.1111/azo.12121

Notes. Overlaps blk_log_spiral (SpiRobs-style continuous appendage) and taper; the new content is a design rule for the reach family - swept working volume grows with the cube of the compliant extension, so adding a slender soft neck beats widening the gripper - plus the narrow-vs-wide muzzle trade for browsers and grazers. This is the weakest card in the set mechanistically: it is an allometric argument, not an anatomy-to-hardware mapping, and the only numbers I could read are the species body-mass span (10-4850 kg) and the scaling exponents; tongue/trunk lengths were in the unread part of the PDF, so bio_scale_mm [200,1500] is my estimate for 'longest soft mouth part' across the two named megaherbivores. print_scale_mm [40,140] chosen so the probe reaches a gap without buckling; long thin TPU will be floppy, hence the low 0.45 - PLA/PETG thin-wall with a tip pad is the safer print. Year note: the fetched full text is dated February 2015 (c) 2015 while the hit record says 2016; I cite 2015 from the text.
