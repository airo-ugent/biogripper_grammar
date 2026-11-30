---
id: blk_concave_dimple_tips_for_liquid_bridges
name: Concave dimple tips for liquid bridges
organism: Tree frogs and rock frogs (Hylidae, Rhacophoridae; nanoscale concavities
  reported on Staurois parvus keratin nanopillars)
structure: The tip of each keratin nanopillar carries a small concave depression instead
  of being flat or mushroom-capped. Replicas reproduce it as a dished or pitted top
  on the fibril, either by moulding the concave directly or by making nanopits on
  top of PDMS micropillars after removing the sacrificial nanoparticle phase.
function: It helps the pad hold an array of tiny liquid bridges against the surface
  and adds a suction-like contribution once the load is fairly high, which is what
  lets the animal stick on humid and wet substrates.
mechanism: A recessed tip pools interfacial liquid, so many small menisci form instead
  of one large continuous one; the meniscus array resists normal pull-off while the
  surrounding channels stay open to the atmosphere and still drain the bulk fluid.
  Capillary bridges between the pits and the substrate, not a sealed vacuum volume,
  carry the extra load, and the pitted-top replica is reported to reach a large multiple
  of the wet adhesion of a real toe pad.
bio_scale_mm:
- 0.0004
- 0.01
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Polycaprolactone nanorods with concave tops replicated from an anodic-aluminium-oxide
  template (moulding; no filament process stated), Shi 2021
- PDMS composite micropillars with nanopits on the pillar top, made by embedding polystyrene
  nanoparticles in PDMS and then removing them (moulding; no filament process stated);
  reported in Shi 2021 as the same group's earlier work
actuation:
- passive
- host_jaw
parameters:
- name: tip feature diameter
  min: 0.0003
  max: 0.0004
  unit: mm
  note: the bio fibril the dimple sits on is 300-400 nm; an FDM dimple has to be 0.5-1.5
    mm across
- name: dimple depth
  min: null
  max: null
  unit: mm
  note: not quantified in the fetched text; propose about a third of the tip diameter
- name: pillar top diameter
  min: 0.02
  max: 2.0
  unit: mm
  note: 20 um moulded tops; 1-2 mm printable
- name: pillar height
  min: 0.005
  max: 6.0
  unit: mm
  note: 5 um in the replicas
- name: pit areal fraction of the tip
  min: null
  max: null
  unit: '-'
  note: not reported; it is how much liquid the tip can hold per unit contact area
- name: loading force
  min: 1
  max: 5
  unit: mN
  note: the concavities are said to matter at relatively large loading force, so the
    effect is load-gated
references:
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction
  year: 2021
  resolved: true
- doi: null
  arxiv: '2204.12491'
  title: Role of Hydrodynamic Drainage in Adhesion to Wet Surfaces
  year: 2022
  resolved: true
tags:
- adhere
- capture
- wipe
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'OVERLAP: opposite curvature to the existing mushroom family (blk_beetle_mushroom_shaped_fibrillar_pad,
  blk_necked_mushroom_contact_tilt_tolerance, blk_low_friction_shearing_mushroom_array)
  - mushroom caps push stress to the centre in dry contact, concave tips hold liquid
  bridges in wet contact, so this is a wet-only companion, and it also sits beside
  blk_mucus_channel_fluid_reservoir_pad. DOUBT: the strength claim in the source reads
  ''about 36.5 times wet adhesion of a tree frog''s toe pad'' for the nanopitted composite
  micropillars; the wording is ambiguous about what the multiple is relative to and
  I have not inflated it into a parameter. DOUBT: a dished top is at the edge of FDM
  - a 0.4 mm nozzle cannot dish a 1 mm post; it needs a secondary cut, a mould over
  the printed face, or printed sacrificial tips. bio_scale_mm here is the fibril-to-cell
  span because no larger functional unit is sized in the fetched text.'
provenance:
  query: tree frog adhesion
  seed: g004
  source: arxiv
  worker: g004
  batch: 3
---

# Concave dimple tips for liquid bridges

Organism: Tree frogs and rock frogs (Hylidae, Rhacophoridae; nanoscale concavities reported on Staurois parvus keratin nanopillars).

Structure. The tip of each keratin nanopillar carries a small concave depression instead of being flat or mushroom-capped. Replicas reproduce it as a dished or pitted top on the fibril, either by moulding the concave directly or by making nanopits on top of PDMS micropillars after removing the sacrificial nanoparticle phase.

Function. It helps the pad hold an array of tiny liquid bridges against the surface and adds a suction-like contribution once the load is fairly high, which is what lets the animal stick on humid and wet substrates.

Mechanism. A recessed tip pools interfacial liquid, so many small menisci form instead of one large continuous one; the meniscus array resists normal pull-off while the surrounding channels stay open to the atmosphere and still drain the bulk fluid. Capillary bridges between the pits and the substrate, not a sealed vacuum volume, carry the extra load, and the pitted-top replica is reported to reach a large multiple of the wet adhesion of a real toe pad.

Scale: organism 0.0004 to 0.01 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Polycaprolactone nanorods with concave tops replicated from an anodic-aluminium-oxide template (moulding; no filament process stated), Shi 2021
- PDMS composite micropillars with nanopits on the pillar top, made by embedding polystyrene nanoparticles in PDMS and then removing them (moulding; no filament process stated); reported in Shi 2021 as the same group's earlier work

References:
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction (2021), doi:10.1116/6.0000747
- Role of Hydrodynamic Drainage in Adhesion to Wet Surfaces (2022), arXiv:2204.12491

Notes. OVERLAP: opposite curvature to the existing mushroom family (blk_beetle_mushroom_shaped_fibrillar_pad, blk_necked_mushroom_contact_tilt_tolerance, blk_low_friction_shearing_mushroom_array) - mushroom caps push stress to the centre in dry contact, concave tips hold liquid bridges in wet contact, so this is a wet-only companion, and it also sits beside blk_mucus_channel_fluid_reservoir_pad. DOUBT: the strength claim in the source reads 'about 36.5 times wet adhesion of a tree frog's toe pad' for the nanopitted composite micropillars; the wording is ambiguous about what the multiple is relative to and I have not inflated it into a parameter. DOUBT: a dished top is at the edge of FDM - a 0.4 mm nozzle cannot dish a 1 mm post; it needs a secondary cut, a mould over the printed face, or printed sacrificial tips. bio_scale_mm here is the fibril-to-cell span because no larger functional unit is sized in the fetched text.
