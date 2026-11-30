---
id: blk_three_state_ionic_stiffness_ladder
name: Three-state ionic stiffness ladder
organism: Holothuroidea (sea-cucumber dermis, chiefly Stichopus chloronotus and Holothuria
  leucospilota); the same ionic control in echinoid and asteroid catch tissue
structure: Dermal collagen-proteoglycan matrix bathed in an interstitial ion solution,
  with Ca2+-releasing vacuole cells and神经secretory-like cells in the meshwork; there
  is no muscle in the switching path.
function: Gives the body wall three addressable states - soft for squeezing and eviscerating,
  standard at rest, stiff for defence - chosen by the chemistry of the water around
  the tissue rather than by contraction.
mechanism: Removing Ca2+ from artificial sea water gives soft, normal ionic composition
  gives standard, and raising K+ gives the stiffest state while lowering the energy
  dissipation ratio; a rise in external K+ triggers vacuole cells to release Ca2+
  into the matrix. The standard state is not midway between the other two, so the
  ladder is discrete and non-linear. Motokawa attributes all of it to a change in
  weak non-covalent bonding between extracellular macromolecules, expressed mainly
  as a change in viscosity.
bio_scale_mm:
- 2.0
- 60.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- hydraulic
- passive
parameters:
- name: discrete stiffness states
  min: 3
  max: 3
  unit: count
  note: soft / standard / stiff three-state model
- name: state transition time
  min: 10
  max: 300
  unit: s
  note: '''seconds or minutes'' under nervous control (Motokawa 1984)'
- name: detent stroke per state
  min: 2
  max: 8
  unit: mm
  note: proposed; replaces the ion step with cam or valve positions
- name: state spacing non-linearity
  min: 1.5
  max: 4
  unit: ratio
  note: proposed; source states the standard-state parameters are not intermediate,
    so steps must be unequal
- name: Ca2+ removal for soft state
  min: 0
  max: 100
  unit: '%'
  note: 'source: Ca2+-free ASW softens; no concentration value in the fetched text'
- name: K+ elevation for stiff state
  min: null
  max: null
  unit: mol/l
  note: source says 'elevated K+' without a number
- name: energy cost ratio stiff:standard
  min: 1.4
  max: 1.6
  unit: ratio
  note: O2 consumption of the stiff state is about 1.5x standard in all three tissue
    types (Motokawa 2012)
- name: dissipation-ratio change
  min: null
  max: null
  unit: ratio
  note: 'direction only: raising K+ or adding tensilin reduces the energy dissipation
    ratio'
references:
- doi: 10.3390/md21030140
  arxiv: null
  title: Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners
    in Catch Connective Tissue of Echinoderms
  year: 2023
  resolved: true
- doi: 10.1111/j.1469-185x.1984.tb00409.x
  arxiv: null
  title: CONNECTIVE TISSUE CATCH IN ECHINODERMS
  year: 1984
  resolved: true
- doi: 10.1201/9781003079224-20
  arxiv: null
  title: 'Dynamic connective tissues: The echinoderm paradigm'
  year: 2020
  resolved: true
- doi: 10.1086/bblv222n2p150
  arxiv: null
  title: Energy Expenditure Associated With Softening and Stiffening of Echinoderm
    Connective Tissue
  year: 2012
  resolved: true
- doi: 10.2142/biophys.53.s139_1
  arxiv: null
  title: 1P200 A novel protein factor softening echinoderm collagenous catch connective
    tissues(12.Cell biology,Poster,The 51st Annual Meeting of the Biophysical Society
    of Japan)
  year: 2013
  resolved: true
tags:
- stiffen
- conform
- lock
- reach
confidence: 0.3
status: verified
restricted: false
notes: 'The softener side is a distinct molecule: a novel dermal protein factor (softenin)
  that softens cell-free dermal pieces already in the standard state (Yamada 2013
  poster), so both ladder steps are driven by matrix-acting factors, not by cells.
  Overlaps blk_gear_shifted_stepped_stiffness_spring_seat and blk_regional_stiffening_patches_select_joints
  in intent and blk_sea_cucumber_dermis_stress_relaxation in biology; the new content
  is the three-state, non-intermediate ladder and the fact that the addressable input
  is chemistry (Ca2+ out, K+ up). For a printed brick the ion channel becomes either
  a two-fluid select valve on a compliant sleeve or three unequal detents on one tendon
  cam; both stay inside the tendon/servo class. No printed or robotic version in any
  source, so evidence lists are empty and print_scale_mm plus most parameters are
  proposed. bio_scale_mm is an estimate: no dimensions are reported. The 2014 Biophysical
  Journal hit (10.1016/j.bpj.2013.11.4044) and the 2021 chapter hit came with abstracts
  that do not bear on this card and are not cited; no embedded instructions were found
  in fetched texts.'
provenance:
  query: echinoderm catch connective tissue
  seed: j026
  source: openalex
  worker: j026
  batch: 3
---

# Three-state ionic stiffness ladder

Organism: Holothuroidea (sea-cucumber dermis, chiefly Stichopus chloronotus and Holothuria leucospilota); the same ionic control in echinoid and asteroid catch tissue.

Structure. Dermal collagen-proteoglycan matrix bathed in an interstitial ion solution, with Ca2+-releasing vacuole cells and神经secretory-like cells in the meshwork; there is no muscle in the switching path.

Function. Gives the body wall three addressable states - soft for squeezing and eviscerating, standard at rest, stiff for defence - chosen by the chemistry of the water around the tissue rather than by contraction.

Mechanism. Removing Ca2+ from artificial sea water gives soft, normal ionic composition gives standard, and raising K+ gives the stiffest state while lowering the energy dissipation ratio; a rise in external K+ triggers vacuole cells to release Ca2+ into the matrix. The standard state is not midway between the other two, so the ladder is discrete and non-linear. Motokawa attributes all of it to a change in weak non-covalent bonding between extracellular macromolecules, expressed mainly as a change in viscosity.

Scale: organism 2 to 60 mm; proposed brick 30 to 90 mm.

References:
- Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners in Catch Connective Tissue of Echinoderms (2023), doi:10.3390/md21030140
- CONNECTIVE TISSUE CATCH IN ECHINODERMS (1984), doi:10.1111/j.1469-185x.1984.tb00409.x
- Dynamic connective tissues: The echinoderm paradigm (2020), doi:10.1201/9781003079224-20
- Energy Expenditure Associated With Softening and Stiffening of Echinoderm Connective Tissue (2012), doi:10.1086/bblv222n2p150
- 1P200 A novel protein factor softening echinoderm collagenous catch connective tissues(12.Cell biology,Poster,The 51st Annual Meeting of the Biophysical Society of Japan) (2013), doi:10.2142/biophys.53.s139_1

Notes. The softener side is a distinct molecule: a novel dermal protein factor (softenin) that softens cell-free dermal pieces already in the standard state (Yamada 2013 poster), so both ladder steps are driven by matrix-acting factors, not by cells. Overlaps blk_gear_shifted_stepped_stiffness_spring_seat and blk_regional_stiffening_patches_select_joints in intent and blk_sea_cucumber_dermis_stress_relaxation in biology; the new content is the three-state, non-intermediate ladder and the fact that the addressable input is chemistry (Ca2+ out, K+ up). For a printed brick the ion channel becomes either a two-fluid select valve on a compliant sleeve or three unequal detents on one tendon cam; both stay inside the tendon/servo class. No printed or robotic version in any source, so evidence lists are empty and print_scale_mm plus most parameters are proposed. bio_scale_mm is an estimate: no dimensions are reported. The 2014 Biophysical Journal hit (10.1016/j.bpj.2013.11.4044) and the 2021 chapter hit came with abstracts that do not bear on this card and are not cited; no embedded instructions were found in fetched texts.
