---
id: blk_dual_dactyl_seam_pry_and_peel
name: Dual-dactyl seam pry and peel
organism: Necora puber (velvet swimming crab); same species prying limpets from rock
structure: The two slender curved dactyli are driven edge-first into an existing seam,
  between the valves of a large mussel, or under the marginal edge of an item cemented
  flat to a surface, a limpet on rock, after which the jaws work as levers rather
  than as a pinch.
function: 'It frees an item that lies flat against or inside something else when crushing
  is impossible: large mussels are sprung open along the commissure, and limpets too
  big to crush are pried off the substratum instead.'
mechanism: A thin wedge turns closing force into an opening normal force at the tip;
  once a gap exists the load is applied as a peeling moment along the seam, which
  needs far less force than a uniform pull because only a line of contact is broken
  at a time. The animal attacks both ends alternately and re-orients after each run
  of attempts, moving the insertion point until the crack propagates, and it is resistance
  to leverage, not strength alone, that sets what can be detached.
bio_scale_mm:
- 3.0
- 27.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- tendon
- servo
parameters:
- name: blade tip thickness
  min: 0.8
  max: 3
  unit: mm
  note: proposed; must slip under a cloth edge laid on a surface
- name: blade width
  min: 3
  max: 10
  unit: mm
  note: proposed
- name: insertable gap
  min: 0.5
  max: 5
  unit: mm
  note: proposed; the valve-seam and shell-margin analogue
- name: lever arm from knuckle
  min: 15
  max: 45
  unit: mm
  note: proposed
- name: rake angle of the insertion edge
  min: 10
  max: 30
  unit: deg
  note: proposed; low angle eases insertion, high angle resists cam-out
- name: peel angle applied
  min: 20
  max: 70
  unit: deg
  note: proposed; the sources alternate ends rather than report an angle
- name: prey shell length beyond crushing
  min: 41
  max: 60
  unit: mm
  note: size refuge above 41 mm shell length against a 27 mm-cheliped crab, i.e. the
    pry-not-crush regime
- name: cheliped height for the switch
  min: 10
  max: 27
  unit: mm
  note: crabs over 10 mm cheliped height crush small limpets, the rest are prised
references:
- doi: 10.3354/meps025063
  arxiv: null
  title: Handling methods used by the velvet swimming crab Liocarcinus puber when
    feeding on molluscs and shore crabs
  year: 1985
  resolved: true
- doi: 10.3354/meps08777
  arxiv: null
  title: Preferential feeding by the crab Necora puber on differing sizes of the intertidal
    limpet Patella vulgata
  year: 2010
  resolved: true
tags:
- scrape
- reach
- capture
- grasp
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Proposed brick: paired thin blades formed into the fingertip that get under
  the edge of a cloth or sponge pad stuck to a curved surface by water or detergent
  and lever it clear so the grip zones can take the media off, and the same blades
  enter a seam or corner a pad cannot reach. Overlap: blk_nail_backed_slanted_peeling_lip
  and the tip_nail_scoop family, blk_substrate_anvil_wedge_grasp_of_limp_sheets, blk_one_way_compliant_fingertip_edge,
  blk_primate_fingernail_leading_edge; this card adds the paired-blade seam-insertion
  geometry and the quantitative crush-versus-pry switch. No printed version in either
  source, and the limpet numbers come from Silva 2010, which was available at abstract
  level only (no text_file in the hit set). Confidence is capped by thin-edge durability:
  a 0.8 mm PETG edge prints but snaps in a pry, a TPU one blunts.'
provenance:
  query: crab claw grasping soft prey
  seed: m016
  source: openalex
  worker: m016
  batch: 3
---

# Dual-dactyl seam pry and peel

Organism: Necora puber (velvet swimming crab); same species prying limpets from rock.

Structure. The two slender curved dactyli are driven edge-first into an existing seam, between the valves of a large mussel, or under the marginal edge of an item cemented flat to a surface, a limpet on rock, after which the jaws work as levers rather than as a pinch.

Function. It frees an item that lies flat against or inside something else when crushing is impossible: large mussels are sprung open along the commissure, and limpets too big to crush are pried off the substratum instead.

Mechanism. A thin wedge turns closing force into an opening normal force at the tip; once a gap exists the load is applied as a peeling moment along the seam, which needs far less force than a uniform pull because only a line of contact is broken at a time. The animal attacks both ends alternately and re-orients after each run of attempts, moving the insertion point until the crack propagates, and it is resistance to leverage, not strength alone, that sets what can be detached.

Scale: organism 3 to 27 mm; proposed brick 45 to 80 mm.

References:
- Handling methods used by the velvet swimming crab Liocarcinus puber when feeding on molluscs and shore crabs (1985), doi:10.3354/meps025063
- Preferential feeding by the crab Necora puber on differing sizes of the intertidal limpet Patella vulgata (2010), doi:10.3354/meps08777

Notes. Proposed brick: paired thin blades formed into the fingertip that get under the edge of a cloth or sponge pad stuck to a curved surface by water or detergent and lever it clear so the grip zones can take the media off, and the same blades enter a seam or corner a pad cannot reach. Overlap: blk_nail_backed_slanted_peeling_lip and the tip_nail_scoop family, blk_substrate_anvil_wedge_grasp_of_limp_sheets, blk_one_way_compliant_fingertip_edge, blk_primate_fingernail_leading_edge; this card adds the paired-blade seam-insertion geometry and the quantitative crush-versus-pry switch. No printed version in either source, and the limpet numbers come from Silva 2010, which was available at abstract level only (no text_file in the hit set). Confidence is capped by thin-edge durability: a 0.8 mm PETG edge prints but snaps in a pry, a TPU one blunts.
