---
id: blk_tunable_gill_slit_crossflow_chamber
name: Tunable gill-slit crossflow chamber
organism: Mobulidae (devil rays, Manta and Mobula); whale, basking and megamouth sharks;
  Oreochromis aureus (tilapia)
structure: A tapered buccal chamber whose branchial filters stand on both anterior
  and posterior epibranchial elements as flattened lobes (smooth, microciliated or
  denticulated), closing off a small number of gill slits made permeable only by a
  mesh. Paig-Tran and colleagues modelled it with the body and neck of a cut 1-litre
  drink bottle, mesh in the slits, and variable slit number and permeability.
function: Concentrates and retains particles over a wide size band while the animal
  swims, and decides which size band it keeps; the tangential flow over the filters
  keeps them clear by sweeping captured matter to the oesophagus.
mechanism: 'Sieve filtration at the slit mesh, direct interception on the filter elements
  and inertial impaction at the abrupt 90 degree flow turn act at once, and the shear
  stress from that turn resuspends what the sieve caught and carries it along the
  filter face, so the chamber self-cleans while running. Selectivity is set as much
  by the plumbing as by the pore size: changing the number of gill slits switched
  the model from a bimodal trap (small 51-100 um and very large over 1000 um) to a
  mid-band trap (101-1000 um), while the finest meshes tested (105 and 200 um) gave
  the highest efficiency and higher flow speed raised retention on the rakers and
  skewed it finer. The elements are not essential to the shear - crossflow filtration
  continued in a tilapia with the rakers surgically removed, so the arch surfaces
  carry it - and mucus there acts not as glue but as a seal that stops water short-circuiting
  between rakers and arches, keeping crossflow speed and the inertial lift force that
  pushes particles away from the surfaces high.'
bio_scale_mm:
- 0.02
- 2.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: particle_band
  min: 20
  max: 2000
  unit: um
  note: plankton-like particles offered to the flow tank
- name: slit_mesh_pore
  min: 105
  max: 200
  unit: um
  note: the small gauges that gave the highest filtration efficiency; mesh gauge was
    the knob for raker permeability
- name: slit_pair_count
  min: null
  max: null
  unit: count
  note: varied across models; the abstract does not enumerate the values, only the
    effect
- name: retained_size_class
  min: 50
  max: 1000
  unit: um
  note: one slit pair gave bimodal capture (<=50 um and >1000 um); more slits shifted
    capture to the 101-1000 um band
- name: flow_turn_angle
  min: 90
  max: 90
  unit: deg
  note: mobulid inflow deviates abruptly through 90 degrees into laterally directed
    filter pores, which is what creates the tangential shear
- name: buccal_length
  min: null
  max: null
  unit: mm
  note: varied in the models; values not in the abstract
- name: flow_speed
  min: null
  max: null
  unit: m/s
  note: varied; higher speed increased particle counts on the filter elements and
    skewed the size distribution finer (51-500 um)
- name: run_time
  min: 3
  max: 3
  unit: min
  note: duration of simulated feeding before particle maps were taken
references:
- doi: 10.1242/jeb.048702
  arxiv: null
  title: 'Bottles as models: predicting the effects of varying swimming speed and
    morphology on size selectivity and filtering efficiency in fishes'
  year: 2011
  resolved: true
- doi: 10.1242/jeb.058784
  arxiv: null
  title: BOTTLES SHOW HOW SHARKS FILTER FEED
  year: 2011
  resolved: true
- doi: 10.1002/jmor.20160
  arxiv: null
  title: 'The filter pads and filtration mechanisms of the devil rays: Variation at
    macro and microscopic scales'
  year: 2013
  resolved: true
- doi: 10.1242/jeb.000703
  arxiv: null
  title: Mucus function and crossflow filtration in a fish with gill rakers removed
    versus intact
  year: 2007
  resolved: true
tags:
- capture
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'bio_scale_mm is the handled particle band (20-2000 um in mm), not a structure
  size: no source reports mouth dimensions, and the model apparatus was a cut 1-litre
  bottle whose size the news piece does not give numerically. No print evidence is
  claimed - the physical models were bottle bodies plus mesh, not printed, so both
  evidence lists are empty and promotion must rest on the mechanical argument. No
  existing brick covers a scooping chamber with a drain: nearest is tip_bistable (a
  closing tip) and the scoop idea is otherwise unclaimed in the library. The transferable
  design rule is that selectivity comes from the number and permeability of the outlets
  as well as the pore, so one printed shovel can cover several debris sizes by opening
  or closing slots, which suits a gripper that must clean both a bowl and a gap. Doubt:
  all three capture modes need a through-current; dry, the geometry only sorts by
  shaking.'
provenance:
  query: gill rakers filter feeding particle capture
  seed: s097
  source: openalex
  worker: s097
  batch: 1
---

# Tunable gill-slit crossflow chamber

Organism: Mobulidae (devil rays, Manta and Mobula); whale, basking and megamouth sharks; Oreochromis aureus (tilapia).

Structure. A tapered buccal chamber whose branchial filters stand on both anterior and posterior epibranchial elements as flattened lobes (smooth, microciliated or denticulated), closing off a small number of gill slits made permeable only by a mesh. Paig-Tran and colleagues modelled it with the body and neck of a cut 1-litre drink bottle, mesh in the slits, and variable slit number and permeability.

Function. Concentrates and retains particles over a wide size band while the animal swims, and decides which size band it keeps; the tangential flow over the filters keeps them clear by sweeping captured matter to the oesophagus.

Mechanism. Sieve filtration at the slit mesh, direct interception on the filter elements and inertial impaction at the abrupt 90 degree flow turn act at once, and the shear stress from that turn resuspends what the sieve caught and carries it along the filter face, so the chamber self-cleans while running. Selectivity is set as much by the plumbing as by the pore size: changing the number of gill slits switched the model from a bimodal trap (small 51-100 um and very large over 1000 um) to a mid-band trap (101-1000 um), while the finest meshes tested (105 and 200 um) gave the highest efficiency and higher flow speed raised retention on the rakers and skewed it finer. The elements are not essential to the shear - crossflow filtration continued in a tilapia with the rakers surgically removed, so the arch surfaces carry it - and mucus there acts not as glue but as a seal that stops water short-circuiting between rakers and arches, keeping crossflow speed and the inertial lift force that pushes particles away from the surfaces high.

Scale: organism 0.02 to 2 mm; proposed brick 80 to 150 mm.

References:
- Bottles as models: predicting the effects of varying swimming speed and morphology on size selectivity and filtering efficiency in fishes (2011), doi:10.1242/jeb.048702
- BOTTLES SHOW HOW SHARKS FILTER FEED (2011), doi:10.1242/jeb.058784
- The filter pads and filtration mechanisms of the devil rays: Variation at macro and microscopic scales (2013), doi:10.1002/jmor.20160
- Mucus function and crossflow filtration in a fish with gill rakers removed versus intact (2007), doi:10.1242/jeb.000703

Notes. bio_scale_mm is the handled particle band (20-2000 um in mm), not a structure size: no source reports mouth dimensions, and the model apparatus was a cut 1-litre bottle whose size the news piece does not give numerically. No print evidence is claimed - the physical models were bottle bodies plus mesh, not printed, so both evidence lists are empty and promotion must rest on the mechanical argument. No existing brick covers a scooping chamber with a drain: nearest is tip_bistable (a closing tip) and the scoop idea is otherwise unclaimed in the library. The transferable design rule is that selectivity comes from the number and permeability of the outlets as well as the pore, so one printed shovel can cover several debris sizes by opening or closing slots, which suits a gripper that must clean both a bowl and a gap. Doubt: all three capture modes need a through-current; dry, the geometry only sorts by shaking.
