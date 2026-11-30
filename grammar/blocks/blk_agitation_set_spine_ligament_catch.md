---
id: blk_agitation_set_spine_ligament_catch
name: Agitation-set spine ligament catch
organism: Strongylocentrotus franciscanus (red sea urchin)
structure: The tensile ligaments around a spine joint, tested with surrounding muscle
  and nervous tissue stripped away, so the remaining material is a plain collagenous
  extracellular matrix.
function: Braces a spine against deflection after the animal works it into the set
  state, and holds that brace with no continuing muscle activity.
mechanism: 'Mechanical agitation induces catch: the tensile stiffness of the ligament
  rises by nearly an order of magnitude toward that of vertebrate tendon. Setting
  needs extracellular Ca2+ and is prevented by the transglutaminase inhibitors cadaverine
  and putrescine, so the proposed basis is Ca-dependent enzymatic crosslinking of
  collagen fibrils. Once set, deflection through more than about 10 deg damages the
  catch, which makes the locked state a strain-limited state.'
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: stiffness_ratio_x
  min: 8.0
  max: 10.0
  unit: x
  note: Nearly an order of magnitude from Diab and Gilly 1984, measured on isolated
    ligament with muscle and nerve removed.
- name: lock_window_deg
  min: 0.0
  max: 10.0
  unit: deg
  note: 'Sourced damage limit: a set catch is ruined by deflection beyond about 10
    deg, so the printed stroke amplitude must stay inside this window.'
- name: set_stroke_amplitude_deg
  min: 2.0
  max: 8.0
  unit: deg
  note: 'PROPOSED: cyclic working stroke that compacts the plug and sets the lock;
    capped below the 10 deg damage limit.'
- name: cycles_to_set
  min: null
  max: null
  unit: count
  note: 'NOT REPORTED: the abstract says catch is induced by mechanical agitation
    but gives no cycle count, amplitude or frequency. Must be measured on a coupon
    before this becomes a template axis.'
- name: plug_compaction_pct
  min: 5.0
  max: 20.0
  unit: '%'
  note: 'PROPOSED: void closure of a printed-chip or bead plug that the cyclic stroke
    must reach before the sleeve jams.'
- name: chip_size_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: 'PROPOSED: size of infill chips or a printed discrete packing standing in
    for the fibril network; sized for a 0.4 mm nozzle and a 30-80 mm sleeve.'
- name: sleeve_wall_mm
  min: 1.2
  max: 3.2
  unit: mm
  note: 'PROPOSED: three to eight perimeters at 0.4 mm nozzle; the sleeve must carry
    the locked tension without ballooning.'
- name: release_overtravel_deg
  min: 10.0
  max: 25.0
  unit: deg
  note: 'PROPOSED: deliberate release path (a back-stroke, tilt or tendon pull) that
    exceeds the set window; in the animal that same over-travel is damage, so the
    print needs an intended relief the tissue lacks.'
references:
- doi: 10.1242/jeb.111.1.155
  arxiv: null
  title: Mechanical Properties and Control of Nonmuscular Catch in Spine Ligaments
    of the Sea Urchin, Strongylocentrotus Franciscanus
  year: 1984
  resolved: true
- doi: 10.1242/jeb.103.1.1
  arxiv: null
  title: Fine Structure and Mechanical Properties of the Catch Apparatus of the Sea-Urchin
    Spine, A Collagenous Connective Tissue with Muscle-Like Holding Capacity
  year: 1983
  resolved: true
tags:
- lock
- stiffen
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'The load-bearing idea is that the disturbance load itself sets the lock: cyclic
  agitation stiffens the ligament, so a wiping or brushing stroke could densify a
  printed chip plug and jam it, holding a pad flush with zero holding power. That
  is the self-setting counterpart to jamming_string (blk_beaded_string), which needs
  a tendon pulled and held. Overlaps the stiffness-switching class of this batch (seeds
  s033 to s035, s040 to s047) - if a layer- or granular-jamming card is promoted,
  this one is probably a merge into it rather than a new brick, and the only distinct
  payload is the strain window (set inside 10 deg, release past it). Doubt: the setting
  chemistry (Ca2+, transglutaminase crosslinking of collagen fibrils) is not mechanical
  and cannot print, and the agitation-set effect is stated only in one 1984 abstract,
  so the physical basis of the abstraction is thinner than for the bead-jamming brick.
  No print evidence of any kind in this seed. bio_scale_mm is my inference of spine-joint
  ligament size for a large urchin, not a reported dimension. A related title, ''Mechanical
  Properties of the Isolated Catch Apparatus of the Sea Urchin Spine Joint: Muscle
  Fibers Do Not Contribute to Passive Stiffness Changes'' (doi 10.2307/3593098, Takemae
  and Motokawa 2005), came back in this seed with an empty abstract, so it is NOT
  cited above; it would only reinforce the no-muscle-contribution claim.'
provenance:
  query: sea urchin spine catch apparatus
  seed: s018
  source: crossref
  worker: s018
  batch: 1
---

# Agitation-set spine ligament catch

Organism: Strongylocentrotus franciscanus (red sea urchin).

Structure. The tensile ligaments around a spine joint, tested with surrounding muscle and nervous tissue stripped away, so the remaining material is a plain collagenous extracellular matrix.

Function. Braces a spine against deflection after the animal works it into the set state, and holds that brace with no continuing muscle activity.

Mechanism. Mechanical agitation induces catch: the tensile stiffness of the ligament rises by nearly an order of magnitude toward that of vertebrate tendon. Setting needs extracellular Ca2+ and is prevented by the transglutaminase inhibitors cadaverine and putrescine, so the proposed basis is Ca-dependent enzymatic crosslinking of collagen fibrils. Once set, deflection through more than about 10 deg damages the catch, which makes the locked state a strain-limited state.

Scale: organism 3 to 15 mm; proposed brick 30 to 80 mm.

References:
- Mechanical Properties and Control of Nonmuscular Catch in Spine Ligaments of the Sea Urchin, Strongylocentrotus Franciscanus (1984), doi:10.1242/jeb.111.1.155
- Fine Structure and Mechanical Properties of the Catch Apparatus of the Sea-Urchin Spine, A Collagenous Connective Tissue with Muscle-Like Holding Capacity (1983), doi:10.1242/jeb.103.1.1

Notes. The load-bearing idea is that the disturbance load itself sets the lock: cyclic agitation stiffens the ligament, so a wiping or brushing stroke could densify a printed chip plug and jam it, holding a pad flush with zero holding power. That is the self-setting counterpart to jamming_string (blk_beaded_string), which needs a tendon pulled and held. Overlaps the stiffness-switching class of this batch (seeds s033 to s035, s040 to s047) - if a layer- or granular-jamming card is promoted, this one is probably a merge into it rather than a new brick, and the only distinct payload is the strain window (set inside 10 deg, release past it). Doubt: the setting chemistry (Ca2+, transglutaminase crosslinking of collagen fibrils) is not mechanical and cannot print, and the agitation-set effect is stated only in one 1984 abstract, so the physical basis of the abstraction is thinner than for the bead-jamming brick. No print evidence of any kind in this seed. bio_scale_mm is my inference of spine-joint ligament size for a large urchin, not a reported dimension. A related title, 'Mechanical Properties of the Isolated Catch Apparatus of the Sea Urchin Spine Joint: Muscle Fibers Do Not Contribute to Passive Stiffness Changes' (doi 10.2307/3593098, Takemae and Motokawa 2005), came back in this seed with an empty abstract, so it is NOT cited above; it would only reinforce the no-muscle-contribution claim.
