---
id: blk_spatulate_setal_sole_for_rod_grip
name: Spatulate setal sole for rod grip
organism: Monochamus alternatus (Japanese pine sawyer beetle, Cerambycidae)
structure: Five flattened, broadened tarsomeres, the first three sheathed in a felty
  ventral sole of ribbon-shaped setae whose shafts carry longitudinal striae and end
  in broadened spindle-shaped terminals 8 um long, 5 um wide and only 0.3 um thick
  (about 26 um2 of contact face each). One female foreleg was estimated to hold about
  23,600 adhesive setae (5,300, 4,900 and 13,400 on tarsomeres 1-3); the third tarsomere
  is distinctly bilobed and the terminals face inward toward the lobe midlines.
function: Gives a 410-520 mg beetle a hold on pine bark, needles and cylindrical twigs
  in any posture - horizontal, vertical, ceiling, feeding, oviposition and mate-guarding
  - reaching up to 206 mN traction and a safety factor of 32 on a horizontal 20 mm
  glass rod.
mechanism: 'Thousands of ultrathin spatulate terminals deform locally so the sole
  conforms to convex curvature; an adhesion-mediating fluid is released with each
  step and the joint is loaded in shear, with force carried by intermolecular contact
  rather than by suction. On a rod the beetle adds pure mechanics: body aligned with
  the axis and legs of both sides closing around it, so the tarsi generate normal
  force as well as friction. That combination is why measured traction was higher
  on the 20 mm rod (males 78-196 mN) than on the flat plate (35-117 mN), and the beetle
  refused the vertical plate entirely.'
bio_scale_mm:
- 0.76
- 2.78
print_scale_mm:
- 35.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: seta_length_um
  min: 37
  max: 80
  unit: um
  note: gradient from proximal to distal edge of each tarsomere; mean central seta
    73 um
- name: seta_shaft_width_um
  min: 4
  max: 5
  unit: um
  note: flattened ribbon shaft, base to terminal
- name: terminal_length_um
  min: 8
  max: 8
  unit: um
  note: spatulate tapered terminal
- name: terminal_width_um
  min: 5
  max: 5
  unit: um
  note: gives about 26 um2 potential contact area per seta
- name: terminal_thickness_um
  min: 0.3
  max: 0.3
  unit: um
  note: ultrathin membrane that follows asperities; 5-10 setulae keep it from matting
- name: setae_per_tarsomere
  min: 4900
  max: 13400
  unit: count
  note: bilobed 3rd tarsomere carries the most; 23,600 per foreleg, 0.61 mm2 potential
    contact per tarsus, 3.7 mm2 over six legs
- name: target_rod_diameter_mm
  min: 10
  max: 25
  unit: mm
  note: 20 mm glass rod was the best substrate; host pine trunks/twigs were 10-25
    mm
- name: printed_cradle_radius_mm
  min: 8
  max: 30
  unit: mm
  note: 'my choice: concave fingertip radius matching the rod range above, on a 35-70
    mm pad segment'
references:
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
- doi: 10.1080/00222938300770481
  arxiv: null
  title: The adherence of beetle tarsal setae to glass
  year: 1983
  resolved: true
- doi: 10.1098/rsos.171108
  arxiv: null
  title: How tight are beetle hugs? Attachment in mating leaf beetles
  year: 2017
  resolved: true
tags:
- adhere
- conform
- grasp
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'Best fit in this seed for the stated mission of wiping and scraping curved
  and concave surfaces: the biological pad performs better on a 20 mm convex rod than
  on flat glass, and the source explicitly reads it as a lesson for technical grippers.
  New relative to pad_plain and pad_bristle: it is the curved-substrate case, plus
  the count and area budget (23,600 setae, 0.61 mm2 contact per tarsus) that tells
  a designer how much contact area a printed pad must recover by compliance. Also
  corroborated by Voigt 2017 Royal Society Open Science, where convex elytra beat
  flat glass because leg, tarsus and setae sit at more favourable shear angles (45x
  and 30x body weight for males and females). Voigt 2017 cites a pre-existing beetle-inspired
  adhesive tape (their ref 1) but gives no process, so it is not print evidence here.
  Doubt: the 0.3 um terminal membrane is unreachable by FDM; a printed version is
  a coarse crinkle or skin, and the fluid the beetle deposits each step is not reproduced.'
provenance:
  query: beetle tarsal setae attachment
  seed: s115
  source: openalex
  worker: s115
  batch: 1
---

# Spatulate setal sole for rod grip

Organism: Monochamus alternatus (Japanese pine sawyer beetle, Cerambycidae).

Structure. Five flattened, broadened tarsomeres, the first three sheathed in a felty ventral sole of ribbon-shaped setae whose shafts carry longitudinal striae and end in broadened spindle-shaped terminals 8 um long, 5 um wide and only 0.3 um thick (about 26 um2 of contact face each). One female foreleg was estimated to hold about 23,600 adhesive setae (5,300, 4,900 and 13,400 on tarsomeres 1-3); the third tarsomere is distinctly bilobed and the terminals face inward toward the lobe midlines.

Function. Gives a 410-520 mg beetle a hold on pine bark, needles and cylindrical twigs in any posture - horizontal, vertical, ceiling, feeding, oviposition and mate-guarding - reaching up to 206 mN traction and a safety factor of 32 on a horizontal 20 mm glass rod.

Mechanism. Thousands of ultrathin spatulate terminals deform locally so the sole conforms to convex curvature; an adhesion-mediating fluid is released with each step and the joint is loaded in shear, with force carried by intermolecular contact rather than by suction. On a rod the beetle adds pure mechanics: body aligned with the axis and legs of both sides closing around it, so the tarsi generate normal force as well as friction. That combination is why measured traction was higher on the 20 mm rod (males 78-196 mN) than on the flat plate (35-117 mN), and the beetle refused the vertical plate entirely.

Scale: organism 0.76 to 2.78 mm; proposed brick 35 to 70 mm.

References:
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5
- The adherence of beetle tarsal setae to glass (1983), doi:10.1080/00222938300770481
- How tight are beetle hugs? Attachment in mating leaf beetles (2017), doi:10.1098/rsos.171108

Notes. Best fit in this seed for the stated mission of wiping and scraping curved and concave surfaces: the biological pad performs better on a 20 mm convex rod than on flat glass, and the source explicitly reads it as a lesson for technical grippers. New relative to pad_plain and pad_bristle: it is the curved-substrate case, plus the count and area budget (23,600 setae, 0.61 mm2 contact per tarsus) that tells a designer how much contact area a printed pad must recover by compliance. Also corroborated by Voigt 2017 Royal Society Open Science, where convex elytra beat flat glass because leg, tarsus and setae sit at more favourable shear angles (45x and 30x body weight for males and females). Voigt 2017 cites a pre-existing beetle-inspired adhesive tape (their ref 1) but gives no process, so it is not print evidence here. Doubt: the 0.3 um terminal membrane is unreachable by FDM; a printed version is a coarse crinkle or skin, and the fluid the beetle deposits each step is not reproduced.
