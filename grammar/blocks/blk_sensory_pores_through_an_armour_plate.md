---
id: blk_sensory_pores_through_an_armour_plate
name: Sensory pores through an armour plate
organism: Polyplacophora (chitons); dorsal aragonitic valves
structure: The eight separate aragonite dorsal valves are traversed by aesthete organs,
  sensory pores whose tissue runs through the mineral, at densities over 1000 per
  square millimetre, and their morphology, size, arrangement and density differ substantially
  between species. In a few lineages the largest megalaesthete pores have become true
  shell eyes embedded in the shell matrix, with a crystalline lens and a pigmented
  photoreceptive retina; shell eyes are known in Schizochitonidae and in the Acanthopleurinae
  and Tonicinae.
function: A chiton has no head and no cephalised sense organs, so the armour itself
  carries its sensing; several species are demonstrably photosensitive and pigmented
  aesthetes appear to work as photoreceptors. The animal keeps a whole-surface sensor
  and a hard,rasped-against shell at the same time.
mechanism: 'Sensing is moved into and behind the wear face: each channel passes through
  the hard plate so the receptor sits flush with or below the surface the animal scrapes
  against, protected by the same mineral that takes the abrasion. As a brick this
  is a rigid printed plate with a regular array of through channels, each hosting
  a compliant pin, a Hall/SPI taxel or an optical fibre, with the wiring on the quiet
  underside. The plate is a consumable: when the pore rims wear out, the plate is
  replaced and the sensing elements are reused.'
bio_scale_mm:
- 0.03
- 1.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: aesthete pore density
  min: 1000
  max: null
  unit: pores per mm^2
  note: quoted as 'densities of over 1000 mm-2' (Liu, Sigwart and Sun 2023); no upper
    bound given
- name: implied pore centre spacing
  min: 0.032
  max: 0.032
  unit: mm
  note: square root of 1/1000 mm^-2; derived, not reported
- name: printed channel pitch
  min: 2
  max: 8
  unit: mm
  note: 'design proposal: the bio spacing is three orders below print resolution,
    so the array is a scaled tactile field, not a pore copy'
- name: printed channel diameter
  min: 0.8
  max: 3.0
  unit: mm
  note: design proposal sized to an M2 sensor pin or a 1 mm fibre
- name: classes of sensory organ in one plate
  min: 1
  max: 3
  unit: organ types
  note: microaesthete pores, pigmented photoreceptive aesthetes and lensed shell eyes,
    arranged differently per species (Liu, Sigwart and Sun 2023)
- name: receptor recess depth below the wear face
  min: 0
  max: 1.5
  unit: mm
  note: design proposal; the biology protects the tissue inside the mineral, so the
    sensor must not stand proud
references:
- doi: 10.1007/s42995-023-00207-9
  arxiv: null
  title: Phylogenomic analyses shed light on the relationships of chiton superfamilies
    and shell-eye evolution
  year: 2023
  resolved: true
tags:
- conform
- wipe
- clean
- reach
confidence: 0.62
status: parked
restricted: false
notes: 'Off the literal radula-tooth seed but from the same mineralised-chiton hit
  set and read in full text (the bioRxiv preprint version of this DOI, whose text
  I read; the preprint DOI 10.1101/2022.12.12.520088 is printed in that file). Overlap:
  sits with pad_pocket (Hall taxel pocket) and with blk_insect_filiform_sensilla_array;
  the new claim is a sensing array carried in a hard replaceable wear plate rather
  than in a soft pad, which suits a scraping gripper. Doubt: the biological density
  (over 1000 pores per mm2) is unreachable in FDM, so what transfers is the architecture
  (channels through the armour, sensing behind it, plate as consumable) and not the
  pitch; confidence reflects the architecture only. bio_scale_mm is set from the derived
  pore spacing to a 1 mm sensory patch because the text I read reports pore density
  and gives no valve dimension in mm. Peebles 2017 (Otago thesis, doi null so uncitable
  here) adds a related brick worth flagging to the orchestrator: the valve''s articulamentum
  is alternating crossed-lamellar and spherulitic sublayers with a ventral acicular
  sublayer under a granular tegmentum, and isolated valves lost only 9-44 percent
  of their mass in 96 h of rock-tumbler abrasion, with the tegmentum wearing fastest
  - i.e. a crossed-ply laminate with a sacrificial coat as a wear-face recipe.'
provenance:
  query: chiton radula teeth mineralised
  seed: z012
  source: openalex
  worker: z012
  batch: 2
---

# Sensory pores through an armour plate

Organism: Polyplacophora (chitons); dorsal aragonitic valves.

Structure. The eight separate aragonite dorsal valves are traversed by aesthete organs, sensory pores whose tissue runs through the mineral, at densities over 1000 per square millimetre, and their morphology, size, arrangement and density differ substantially between species. In a few lineages the largest megalaesthete pores have become true shell eyes embedded in the shell matrix, with a crystalline lens and a pigmented photoreceptive retina; shell eyes are known in Schizochitonidae and in the Acanthopleurinae and Tonicinae.

Function. A chiton has no head and no cephalised sense organs, so the armour itself carries its sensing; several species are demonstrably photosensitive and pigmented aesthetes appear to work as photoreceptors. The animal keeps a whole-surface sensor and a hard,rasped-against shell at the same time.

Mechanism. Sensing is moved into and behind the wear face: each channel passes through the hard plate so the receptor sits flush with or below the surface the animal scrapes against, protected by the same mineral that takes the abrasion. As a brick this is a rigid printed plate with a regular array of through channels, each hosting a compliant pin, a Hall/SPI taxel or an optical fibre, with the wiring on the quiet underside. The plate is a consumable: when the pore rims wear out, the plate is replaced and the sensing elements are reused.

Scale: organism 0.03 to 1 mm; proposed brick 15 to 50 mm.

References:
- Phylogenomic analyses shed light on the relationships of chiton superfamilies and shell-eye evolution (2023), doi:10.1007/s42995-023-00207-9

Notes. Off the literal radula-tooth seed but from the same mineralised-chiton hit set and read in full text (the bioRxiv preprint version of this DOI, whose text I read; the preprint DOI 10.1101/2022.12.12.520088 is printed in that file). Overlap: sits with pad_pocket (Hall taxel pocket) and with blk_insect_filiform_sensilla_array; the new claim is a sensing array carried in a hard replaceable wear plate rather than in a soft pad, which suits a scraping gripper. Doubt: the biological density (over 1000 pores per mm2) is unreachable in FDM, so what transfers is the architecture (channels through the armour, sensing behind it, plate as consumable) and not the pitch; confidence reflects the architecture only. bio_scale_mm is set from the derived pore spacing to a 1 mm sensory patch because the text I read reports pore density and gives no valve dimension in mm. Peebles 2017 (Otago thesis, doi null so uncitable here) adds a related brick worth flagging to the orchestrator: the valve's articulamentum is alternating crossed-lamellar and spherulitic sublayers with a ventral acicular sublayer under a granular tegmentum, and isolated valves lost only 9-44 percent of their mass in 96 h of rock-tumbler abrasion, with the tegmentum wearing fastest - i.e. a crossed-ply laminate with a sacrificial coat as a wear-face recipe.
