---
id: blk_mimosa_pulvinus_two_flank_turgor_hinge
name: Mimosa pulvinus two-flank turgor hinge
organism: Mimosa pudica L. (sensitive plant, Fabaceae), leaflet and petiole pulvinus
structure: 'A spindle-swollen joint at the base of a leaflet or petiole: a central
  vascular (xylem) bundle embedded in thin-walled parenchyma motor cells, sleeved
  by an epidermis whose oblong cells run across the organ. The motor cells on the
  two flanks of the bundle form opposing volume-changing compartments.'
function: It folds the leaflets and droops the leaf within seconds of touch or shake
  (seismonasty) and re-sets the leaf at night and under gravity, exposing or shielding
  the lamina. The same state change turns the joint from a stiff erect support into
  a soft sagging one.
mechanism: Ions leave the motor cells on one flank, water follows osmotically and
  those cells shrink while the opposite flank takes up water and swells. Total volume
  is nearly conserved and the wall is directionally reinforced, so the two flanks
  differ in length and the joint bends around the xylem bundle, which is axially stiff
  but bendable in cross-section. Sleboda et al. swelled stepwise-dissected pulvini
  osmotically and showed the anisotropy is spread over subcellular, cellular and tissue
  scales; Song et al. imaged the same bend live and named the bendable xylem bundle
  and expandable epidermis as the enabling structures.
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- passive
parameters:
- name: flank chambers per side
  min: 1
  max: 6
  unit: count
  note: proposed; source describes a motor-cell compartment, not a count
- name: core offset from neutral axis
  min: 0.15
  max: 0.45
  unit: fraction of section height
  note: xylem bundle sits off-centre in the pulvinus; proposed print range
- name: motor-chamber wall thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed for TPU
- name: reinforcement angle
  min: 0
  max: 90
  unit: deg
  note: directional cellulose microfibrils (Sleboda 2022); print as straight-line
    infill angle
- name: bend range
  min: 20
  max: 120
  unit: deg
  note: proposed target for one gripper segment
- name: supply pressure
  min: 5
  max: 150
  unit: kPa
  note: proposed; no pressure value in the abstracts read
- name: response time
  min: 1
  max: 30
  unit: s
  note: plant is seconds-scale per the abstracts' rapid-movement claim; printed value
    unknown
references:
- doi: 10.1101/2022.02.28.482281
  arxiv: null
  title: Multiscale structural anisotropy in pulvinus motor organs of the sensitive
    plant Mimosa pudica
  year: 2022
  resolved: true
- doi: 10.1038/srep06466
  arxiv: null
  title: Real-time imaging of pulvinus bending in Mimosa pudica
  year: 2014
  resolved: true
tags:
- conform
- reach
- wrap
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_pulvinus_differential_thickness_leaf_hinge is the same organ
  but a passive differential-thickness hinge; this card is the actively pumped two-flank
  volume-transfer joint with a stiff core. Adjacent to blk_pressure_stiffened_self_supporting_stem
  (turgor stiffening of an axis, not a joint) and blk_swelling_pressurized_nucleus_core_joint
  (vertebrate disc, not plant). No source in this seed printed or robotically built
  any version, so both evidence lists are empty and the confidence reflects an untested
  transfer: the plant osmotic ion pump must be replaced by an external water or air
  pump plus directional valves. bio_scale_mm is my order-of-magnitude estimate, the
  abstracts give no dimensions and the hits file carried no text_file fields, so no
  full text was available. print_scale_mm chosen as one bending segment of a cobot
  finger or wrist, not a whole finger. Main risk is leak-tightness and wet-cycling
  life of a printed TPU chamber rather than the geometry.'
provenance:
  query: Mimosa pudica pulvinus
  seed: b019
  source: crossref
  worker: b019
  batch: 3
---

# Mimosa pulvinus two-flank turgor hinge

Organism: Mimosa pudica L. (sensitive plant, Fabaceae), leaflet and petiole pulvinus.

Structure. A spindle-swollen joint at the base of a leaflet or petiole: a central vascular (xylem) bundle embedded in thin-walled parenchyma motor cells, sleeved by an epidermis whose oblong cells run across the organ. The motor cells on the two flanks of the bundle form opposing volume-changing compartments.

Function. It folds the leaflets and droops the leaf within seconds of touch or shake (seismonasty) and re-sets the leaf at night and under gravity, exposing or shielding the lamina. The same state change turns the joint from a stiff erect support into a soft sagging one.

Mechanism. Ions leave the motor cells on one flank, water follows osmotically and those cells shrink while the opposite flank takes up water and swells. Total volume is nearly conserved and the wall is directionally reinforced, so the two flanks differ in length and the joint bends around the xylem bundle, which is axially stiff but bendable in cross-section. Sleboda et al. swelled stepwise-dissected pulvini osmotically and showed the anisotropy is spread over subcellular, cellular and tissue scales; Song et al. imaged the same bend live and named the bendable xylem bundle and expandable epidermis as the enabling structures.

Scale: organism 0.5 to 4 mm; proposed brick 25 to 70 mm.

References:
- Multiscale structural anisotropy in pulvinus motor organs of the sensitive plant Mimosa pudica (2022), doi:10.1101/2022.02.28.482281
- Real-time imaging of pulvinus bending in Mimosa pudica (2014), doi:10.1038/srep06466

Notes. Overlap: blk_pulvinus_differential_thickness_leaf_hinge is the same organ but a passive differential-thickness hinge; this card is the actively pumped two-flank volume-transfer joint with a stiff core. Adjacent to blk_pressure_stiffened_self_supporting_stem (turgor stiffening of an axis, not a joint) and blk_swelling_pressurized_nucleus_core_joint (vertebrate disc, not plant). No source in this seed printed or robotically built any version, so both evidence lists are empty and the confidence reflects an untested transfer: the plant osmotic ion pump must be replaced by an external water or air pump plus directional valves. bio_scale_mm is my order-of-magnitude estimate, the abstracts give no dimensions and the hits file carried no text_file fields, so no full text was available. print_scale_mm chosen as one bending segment of a cobot finger or wrist, not a whole finger. Main risk is leak-tightness and wet-cycling life of a printed TPU chamber rather than the geometry.
