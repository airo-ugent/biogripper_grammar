---
id: blk_bristled_concave_mandibular_cradle
name: Bristled concave mandibular cradle
organism: Oecophylla smaragdina, Cataglyphis longipedem, Camponotus compressus, Tetraponera
  rufonigra (ant workers, SEM and EDX comparison)
structure: 'Four species carry with visibly different blades: a sickle blade crowded
  with pointed teeth on the predator, a heavily sclerotised shovel blade on the scavenger
  that maintains nest in arid ground, large flat blades on the sugar-collector and
  stout blades on the arboreal forager. Each also has its own arrangement of marginal
  bristles and its own kind of concavity on the inner face.'
function: The dished inner face cradles what the worker carries, the teeth or points
  capture and stop it sliding, and the bristles act on debris and on the surface of
  the load; the source ties each combination to the species' foraging and nesting
  habit.
mechanism: 'Concavity converts a pinch into a form-closed cup that spreads contact
  over a round or soft object, while retrorse points and setae at the rim add one-way
  friction so the load leaves only towards the tip. Zinc and copper enrichment tracks
  duty rather than taxonomy (highest in Tetraponera rufonigra, lowest in Camponotus
  compressus), i.e. the wear allowance is tuned per task. For holding a sponge or
  a folded cloth, this is a shallow dished pad with a fringed rim: the dish locates
  the media and the fringe bites loop pile without needing a hard pinch force.'
bio_scale_mm:
- 0.5
- 2.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: blade_planform_set
  min: 4
  max: 4
  unit: count
  note: falcate with many pointed teeth (Oecophylla smaragdina), shovel and highly
    sclerotised (Cataglyphis longipedem), large flat (Camponotus compressus), stout
    (Tetraponera rufonigra); a template could sweep planform as a discrete family
- name: zinc_content_rank
  min: 1
  max: 4
  unit: rank of 4 species
  note: 'EDX: highest in T. rufonigra, lowest in Cm. compressus, i.e. sclerotisation
    and wear allowance scale with duty, not clade'
- name: concavity_type_and_bristle_arrangement
  min: null
  max: null
  unit: '-'
  note: the source reports both vary with task, without dimensions
- name: cradle_dish_depth_ratio
  min: 0.05
  max: 0.2
  unit: fraction of pad width
  note: PROPOSED print value, no source number; deep enough to locate a sponge, shallow
    enough to release
- name: rim_bristle_length
  min: 1.0
  max: 3.0
  unit: mm
  note: PROPOSED print value; no seta length reported in the abstract
references:
- doi: 10.1101/2021.08.26.457866
  arxiv: null
  title: Comparative analysis of mandible morphology in four ant species with different
    foraging and nesting habits
  year: 2021
  resolved: true
- doi: 10.1038/s41598-023-43944-8
  arxiv: null
  title: Simulated biomechanical performance of morphologically disparate ant mandibles
    under bite loading
  year: 2023
  resolved: true
tags:
- grasp
- capture
- wipe
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: the idea of a cradle is ''Lower-mandible cradle for loose lining''
  (passerines) and the fringe is the ''pad_bristle'' family (insect grooming setae
  and combs, blk_tapered_rooted_hair_bristle_array). What this adds is a carrying
  blade whose concavity and bristle arrangement co-vary with the carried item across
  four ant species, which is the combination cloth holding needs (form closure plus
  one-way friction). Weakest card on evidence: I read only the abstract, which gives
  no dimensions, no tooth counts and no seta measurements, so three of five parameters
  are null or proposed and bio_scale_mm 0.5-2.0 mm is an ESTIMATE. print_scale_mm
  25-60 mm is a dished fingertip pad sized to a sponge block; bristles at 1-3 mm are
  printable in TPU per the library''s existing bristle bricks, not per any source
  here. Klunk 2023 Sci Rep is cited for the shovel-with-narrow-base planform description
  and for the point that ant mandibles are versatile multi-task tools whose shape
  does not predict biting performance.'
provenance:
  query: ant mandible load carrying
  seed: m019
  source: openalex
  worker: m019
  batch: 3
---

# Bristled concave mandibular cradle

Organism: Oecophylla smaragdina, Cataglyphis longipedem, Camponotus compressus, Tetraponera rufonigra (ant workers, SEM and EDX comparison).

Structure. Four species carry with visibly different blades: a sickle blade crowded with pointed teeth on the predator, a heavily sclerotised shovel blade on the scavenger that maintains nest in arid ground, large flat blades on the sugar-collector and stout blades on the arboreal forager. Each also has its own arrangement of marginal bristles and its own kind of concavity on the inner face.

Function. The dished inner face cradles what the worker carries, the teeth or points capture and stop it sliding, and the bristles act on debris and on the surface of the load; the source ties each combination to the species' foraging and nesting habit.

Mechanism. Concavity converts a pinch into a form-closed cup that spreads contact over a round or soft object, while retrorse points and setae at the rim add one-way friction so the load leaves only towards the tip. Zinc and copper enrichment tracks duty rather than taxonomy (highest in Tetraponera rufonigra, lowest in Camponotus compressus), i.e. the wear allowance is tuned per task. For holding a sponge or a folded cloth, this is a shallow dished pad with a fringed rim: the dish locates the media and the fringe bites loop pile without needing a hard pinch force.

Scale: organism 0.5 to 2 mm; proposed brick 25 to 60 mm.

References:
- Comparative analysis of mandible morphology in four ant species with different foraging and nesting habits (2021), doi:10.1101/2021.08.26.457866
- Simulated biomechanical performance of morphologically disparate ant mandibles under bite loading (2023), doi:10.1038/s41598-023-43944-8

Notes. Overlap: the idea of a cradle is 'Lower-mandible cradle for loose lining' (passerines) and the fringe is the 'pad_bristle' family (insect grooming setae and combs, blk_tapered_rooted_hair_bristle_array). What this adds is a carrying blade whose concavity and bristle arrangement co-vary with the carried item across four ant species, which is the combination cloth holding needs (form closure plus one-way friction). Weakest card on evidence: I read only the abstract, which gives no dimensions, no tooth counts and no seta measurements, so three of five parameters are null or proposed and bio_scale_mm 0.5-2.0 mm is an ESTIMATE. print_scale_mm 25-60 mm is a dished fingertip pad sized to a sponge block; bristles at 1-3 mm are printable in TPU per the library's existing bristle bricks, not per any source here. Klunk 2023 Sci Rep is cited for the shovel-with-narrow-base planform description and for the point that ant mandibles are versatile multi-task tools whose shape does not predict biting performance.
