---
id: blk_beetle_hind_wing_pressurised_vein_hinge
name: Beetle hind-wing pressurised vein hinge
organism: Coccinellidae (ladybird) hind wings and the hollow wing veins of Dorcus
  titanus platymelus (stag beetle); Coleoptera wing membrane and veins
structure: 'The fold lines of the hind wing are hollow veins: a pressurisable lumen
  enclosed by a wall whose upper and lower faces contain stiff sclerotised material
  and soft resilin in different proportions, so the two sides of the tube differ in
  stiffness. Beside the fold line the membrane thickens on one side only.'
function: It lets a wing several times the area of the elytral space be packed flat
  under the hardened forewings and then unfolded and tensioned from inside by a pressure
  change, with the folding direction fixed by anatomy rather than by muscle geometry.
mechanism: Pressure inside the vein expands the lumen; because the wall is stiffer
  on one face than the other, the vein bends predictably toward the less stiff side,
  and the one-sided thickening next to the hinge zone raises stiffness exactly where
  rotation rather than strain is required. Mühlich 2021 abstracted both principles
  into a hybrid laminate of elastomer, glass-fibre layers and a TPU skin whose stiffness
  ratio above and below the actuation chamber is adjusted by the number of GFRP plies,
  and showed that inflating the embedded cushion rotates the element toward the softer
  laminate.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: hinge zone width
  min: 25
  max: 100
  unit: mm
  note: bending angle increases with hinge width (Mühlich 2021)
- name: wall stiffness asymmetry (stiff side / soft side)
  min: 2
  max: 10
  unit: '-'
  note: source tunes it by GFRP ply count above vs below the chamber (example 4 plies
    / 2 elastomer / 2 plies); bend direction is always toward the softer side
- name: soft-side material modulus
  min: 16
  max: 127
  unit: MPa
  note: elastomer 15.98 MPa and TPU film 126.43 MPa, Mühlich 2021 Table 1
- name: actuation pressure
  min: null
  max: null
  unit: kPa
  note: not given in the fetched text; the paper states the maximum is set by the
    interlaminar adhesion strength of the layered wall
- name: lumen (channel) height
  min: 1
  max: 6
  unit: mm
  note: my proposal for a two-wall TPU print, not a source value; a bonded twin-wall
    band at this scale is printable
- name: reinforcement thickening beside hinge
  min: 1
  max: 4
  unit: mm
  note: one-sided thickness increase next to the hinge zone, abstracted from the ladybird
    wing in Mühlich 2021 (their ITECH demonstrator uses it)
- name: fiber/extrusion orientation in stiff faces
  min: -45
  max: 45
  unit: deg
  note: +/-45 deg in the source laminate
references:
- doi: 10.3390/biomimetics6030043
  arxiv: null
  title: Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence
    of Pneumatic Actuation
  year: 2021
  resolved: true
- doi: 10.18419/opus-11650
  arxiv: null
  title: 'Compliant folding : design and fabrication methodology for bio-inspired
    kinetic folding mechanisms utilized by distinct flexible hinge zones'
  year: 2021
  resolved: true
tags:
- conform
- stiffen
- reach
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_resilin_biased_one_way_vein_hinge (Dermaptera hindwing veins)
  and blk_ladybird_resilin_wing_fold_hinge (Harmonia axyridis) already carry the biological
  vein hinge, blk_proboscis_crescent_section_hydraulic the pressure-bent crescent
  tube, and blk_prestretched_orthogonal_laminate plus blk_print_frozen_bilayer_pre_strain_snap
  the printed bimorph analogues. Its contribution is a stiffness-asymmetry rule with
  numbers a template can span: bend direction from the ply ratio, angle from band
  width and soft-side modulus, pressure ceiling from the bond line, plus the one-sided
  thickening that also fixes fold direction. That is the tendon-free, in-finger version
  of stiffness switching for this batch: pressure ON curls the band, pressure OFF
  leaves a passive spring-back. bio_scale_mm is a scale estimate for a coleopteran
  hind-wing fold zone - no dimension for the insect is given in these sources; the
  upper bound is the 100 mm hinge width of the abstraction. print_scale_mm chosen
  as the hinge band inside a 25-80 mm finger segment. No print evidence: the demonstrator
  is a hand-laid elastomer/GFRP/TPU-film laminate, so both evidence lists are empty;
  sealing an internal lumen in one FDM pass is the main open risk, with a bonded twin-wall
  or PneuNet-style folded channel as fallback. No instructions found in the fetched
  text.'
provenance:
  query: Strelitzia flower hinge-free
  seed: b017
  source: openalex
  worker: b017
  batch: 3
---

# Beetle hind-wing pressurised vein hinge

Organism: Coccinellidae (ladybird) hind wings and the hollow wing veins of Dorcus titanus platymelus (stag beetle); Coleoptera wing membrane and veins.

Structure. The fold lines of the hind wing are hollow veins: a pressurisable lumen enclosed by a wall whose upper and lower faces contain stiff sclerotised material and soft resilin in different proportions, so the two sides of the tube differ in stiffness. Beside the fold line the membrane thickens on one side only.

Function. It lets a wing several times the area of the elytral space be packed flat under the hardened forewings and then unfolded and tensioned from inside by a pressure change, with the folding direction fixed by anatomy rather than by muscle geometry.

Mechanism. Pressure inside the vein expands the lumen; because the wall is stiffer on one face than the other, the vein bends predictably toward the less stiff side, and the one-sided thickening next to the hinge zone raises stiffness exactly where rotation rather than strain is required. Mühlich 2021 abstracted both principles into a hybrid laminate of elastomer, glass-fibre layers and a TPU skin whose stiffness ratio above and below the actuation chamber is adjusted by the number of GFRP plies, and showed that inflating the embedded cushion rotates the element toward the softer laminate.

Scale: organism 10 to 100 mm; proposed brick 25 to 80 mm.

References:
- Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence of Pneumatic Actuation (2021), doi:10.3390/biomimetics6030043
- Compliant folding : design and fabrication methodology for bio-inspired kinetic folding mechanisms utilized by distinct flexible hinge zones (2021), doi:10.18419/opus-11650

Notes. Overlap: blk_resilin_biased_one_way_vein_hinge (Dermaptera hindwing veins) and blk_ladybird_resilin_wing_fold_hinge (Harmonia axyridis) already carry the biological vein hinge, blk_proboscis_crescent_section_hydraulic the pressure-bent crescent tube, and blk_prestretched_orthogonal_laminate plus blk_print_frozen_bilayer_pre_strain_snap the printed bimorph analogues. Its contribution is a stiffness-asymmetry rule with numbers a template can span: bend direction from the ply ratio, angle from band width and soft-side modulus, pressure ceiling from the bond line, plus the one-sided thickening that also fixes fold direction. That is the tendon-free, in-finger version of stiffness switching for this batch: pressure ON curls the band, pressure OFF leaves a passive spring-back. bio_scale_mm is a scale estimate for a coleopteran hind-wing fold zone - no dimension for the insect is given in these sources; the upper bound is the 100 mm hinge width of the abstraction. print_scale_mm chosen as the hinge band inside a 25-80 mm finger segment. No print evidence: the demonstrator is a hand-laid elastomer/GFRP/TPU-film laminate, so both evidence lists are empty; sealing an internal lumen in one FDM pass is the main open risk, with a bonded twin-wall or PneuNet-style folded channel as fallback. No instructions found in the fetched text.
