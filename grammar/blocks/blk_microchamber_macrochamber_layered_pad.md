---
id: blk_microchamber_macrochamber_layered_pad
name: Microchamber-macrochamber layered pad
organism: Homo sapiens (human heel fat pad, superficial and deep layers)
structure: 'The pad is split into two chambers of different cell size: a superficial
  ''microchamber'' layer of small spiral chambers whose fibroelastic whorls anchor
  into the dermis, over a deep ''macrochamber'' layer of large chambers anchored to
  the calcaneus. Both layers are adipose held inside whorls of fibroelastic tissue,
  and the two differ mainly in how much wall there is per unit of fat.'
function: The two layers share the step differently. Across a 55-person age study
  and a loading study, the deep macrochamber carried most of the thickness change
  in young adults, while in middle-aged and elderly subjects the macrochamber barely
  moved and the microchamber took a larger share; long-term non-weight-bearing (bedridden
  over a year, n=13) shrank every layer. So the stack is what gives the cushion its
  stroke, and the fine layer is the part left working when the thick layer goes slack.
mechanism: Small chambers mean more wall per unit volume, hence a stiffer, more damped
  skin over a compliant core; under a flat indenter the core flattens first and the
  fine skin keeps the surface conforming, so a single print gets a fine, damped outer
  response and a coarse, high-travel inner one instead of a compromise durometer.
  Ageing and unloading move the load from one layer to the other, which is what the
  load-induced thickness-change ratio between layers is measuring. Clinically, focal
  rupture of the septae destroys the lobular structure, so the layers have to stay
  sealed to keep working.
bio_scale_mm:
- 10.0
- 20.5
print_scale_mm:
- 6.0
- 12.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: total_pad_thickness
  min: 11.8
  max: 20.5
  unit: mm
  note: 'bio extremes reported in the hits: 11.81 mm loaded healthy to 20.45 mm unloaded
    (radiographs, Chang 2022). Only the total is quantified; the layer split is not'
- name: layer_thickness_ratio_skin_to_core
  min: null
  max: null
  unit: '-'
  note: NOT IN THE SOURCES - the ultrasound studies measure both layers but the fetched
    texts give no absolute per-layer mm. Sweep it yourself; the existence of two functionally
    distinct layers is the finding, not their proportions
- name: print_total_pad_height
  min: 6
  max: 12
  unit: mm
  note: print proposal for a cobot fingertip inlay that still gives 30-40% travel
    like the bio pad
- name: print_skin_layer_height
  min: 1.5
  max: 3
  unit: mm
  note: 'print proposal: fine layer thin enough that the printed wall pitch stays
    resolvable over two or three cells across the pad face'
- name: print_core_layer_height
  min: 4
  max: 9
  unit: mm
  note: 'print proposal: the coarse layer holding the stroke'
- name: print_fine_cell_pitch
  min: 0.8
  max: 3
  unit: mm
  note: 'print proposal: floor is about two extrusion widths (0.8 mm nozzle) below
    which FDM walls smear; spiral/whorl layout is the geometric analogue of the bio
    microchambers'
- name: print_coarse_cell_pitch
  min: 4
  max: 12
  unit: mm
  note: 'print proposal: keep roughly a 1:4 pitch ratio between layers so the two
    responses stay separated rather than merging into one lattice'
- name: load_share_shift
  min: null
  max: null
  unit: '%'
  note: 'the reported quantity is a percentage change and a ratio between layers under
    load (Maemichi 2024, Maemichi 2026) rather than an absolute; the test to copy
    is: measure each layer''s thinning separately at 0/50/100% of a fixed load'
references:
- doi: 10.1016/j.clinbiomech.2024.106294
  arxiv: null
  title: Changes in functional characteristics of heel fat pad with age
  year: 2024
  resolved: true
- doi: 10.1002/jfa2.70157
  arxiv: null
  title: Effect of Long‐Term Non‐Weight Bearing on the Morphology and Function of
    the Heel Fat Pad
  year: 2026
  resolved: true
- doi: 10.5005/jp-journals-10040-1246
  arxiv: null
  title: 'Different Measurement Methods of Heel Pad Thickness and their Clinical Implications:
    A Narrative Review'
  year: 2022
  resolved: true
- doi: 10.1080/03009740600905398
  arxiv: null
  title: Ultrasonography and magnetic resonance imaging of heel fat pad inflammatory‐oedematous
    lesions in rheumatoid arthritis
  year: 2006
  resolved: true
tags:
- conform
- grasp
- wipe
- clean
confidence: 0.6
status: merged
restricted: false
notes: 'OVERLAP: structurally the same family as blk_cat_paw_pad_two_layer_lattice_cushion
  and blk_ostrich_toe_pad_trilayer_stack (layered pad cushions from other animals)
  and blk_heel_pad_closed_cell_septal_mesh (same pad, mesh instead of layers); blk_two_layer_dermis_stiffness_segregation
  is a sea cucumber, different tissue. My delta is (a) the human heel evidence that
  the two layers trade load between them depending on use and age, which is a design
  rule for which layer of a printed pad should be allowed to bottom out, and (b) the
  whorl/spiral layout of the fine layer, which none of the existing pad names mentions.
  DOUBT: no fetched source gives absolute per-layer thicknesses, so the two-layer
  print split in parameters is my proposal, flagged as such - a template built from
  this card must sweep skin:core ratio, not assume it. NOT RUN: Maemichi 2024''s full
  text (hit 06.txt) turned out to be only ICMJE disclosure forms in the fetched 20,000
  characters, with no measurements; everything I attribute to that group comes from
  the abstracts of hits 4, 7 and 8. Print-scale rationale: no printed or robotic version
  exists in these hits, so 6-12 mm total is my proposal, set by the 30-40% compression
  the bio pad shows so the brick still has usable travel on a gripper fingertip.'
provenance:
  query: heel fat pad septa structure
  seed: z001
  source: openalex
  worker: z001
  batch: 2
---

# Microchamber-macrochamber layered pad

Organism: Homo sapiens (human heel fat pad, superficial and deep layers).

Structure. The pad is split into two chambers of different cell size: a superficial 'microchamber' layer of small spiral chambers whose fibroelastic whorls anchor into the dermis, over a deep 'macrochamber' layer of large chambers anchored to the calcaneus. Both layers are adipose held inside whorls of fibroelastic tissue, and the two differ mainly in how much wall there is per unit of fat.

Function. The two layers share the step differently. Across a 55-person age study and a loading study, the deep macrochamber carried most of the thickness change in young adults, while in middle-aged and elderly subjects the macrochamber barely moved and the microchamber took a larger share; long-term non-weight-bearing (bedridden over a year, n=13) shrank every layer. So the stack is what gives the cushion its stroke, and the fine layer is the part left working when the thick layer goes slack.

Mechanism. Small chambers mean more wall per unit volume, hence a stiffer, more damped skin over a compliant core; under a flat indenter the core flattens first and the fine skin keeps the surface conforming, so a single print gets a fine, damped outer response and a coarse, high-travel inner one instead of a compromise durometer. Ageing and unloading move the load from one layer to the other, which is what the load-induced thickness-change ratio between layers is measuring. Clinically, focal rupture of the septae destroys the lobular structure, so the layers have to stay sealed to keep working.

Scale: organism 10 to 20.5 mm; proposed brick 6 to 12 mm.

References:
- Changes in functional characteristics of heel fat pad with age (2024), doi:10.1016/j.clinbiomech.2024.106294
- Effect of Long‐Term Non‐Weight Bearing on the Morphology and Function of the Heel Fat Pad (2026), doi:10.1002/jfa2.70157
- Different Measurement Methods of Heel Pad Thickness and their Clinical Implications: A Narrative Review (2022), doi:10.5005/jp-journals-10040-1246
- Ultrasonography and magnetic resonance imaging of heel fat pad inflammatory‐oedematous lesions in rheumatoid arthritis (2006), doi:10.1080/03009740600905398

Notes. OVERLAP: structurally the same family as blk_cat_paw_pad_two_layer_lattice_cushion and blk_ostrich_toe_pad_trilayer_stack (layered pad cushions from other animals) and blk_heel_pad_closed_cell_septal_mesh (same pad, mesh instead of layers); blk_two_layer_dermis_stiffness_segregation is a sea cucumber, different tissue. My delta is (a) the human heel evidence that the two layers trade load between them depending on use and age, which is a design rule for which layer of a printed pad should be allowed to bottom out, and (b) the whorl/spiral layout of the fine layer, which none of the existing pad names mentions. DOUBT: no fetched source gives absolute per-layer thicknesses, so the two-layer print split in parameters is my proposal, flagged as such - a template built from this card must sweep skin:core ratio, not assume it. NOT RUN: Maemichi 2024's full text (hit 06.txt) turned out to be only ICMJE disclosure forms in the fetched 20,000 characters, with no measurements; everything I attribute to that group comes from the abstracts of hits 4, 7 and 8. Print-scale rationale: no printed or robotic version exists in these hits, so 6-12 mm total is my proposal, set by the 30-40% compression the bio pad shows so the brick still has usable travel on a gripper fingertip.
