---
id: blk_nerve_gated_spine_joint_catch_softening
name: Nerve-gated spine-joint catch softening
organism: Diadema setosum (long-spined sea urchin); comparative Anthocidaris crassispina
  and Strongylocentrotus spp.
structure: Catch connective tissue in the ligamentous capsule of the spine ball-and-socket
  joint, with granule-containing neurosecretory-like (juxtaligamental) cells in the
  collagenous matrix and a radial nerve branch running to it.
function: Holds the spine field rigid for defence and posture, then releases it so
  the urchin waves its spines when a shadow passes overhead, the response that avoids
  being nibbled by fish.
mechanism: 'Motokawa''s experiment showed that a passing shadow makes the catch tissue
  at the spine base soften in step with activation of the muscles that wave the spines,
  the first direct proof that the tissue''s state is set by nerves rather than by
  circulating factors, since action potentials are rare and short-travelling in echinoderm
  nerves. The route is chemical: acetylcholine, adrenaline and oligopeptides change
  the stiffness of living pieces but stop working once detergent dissolves the cell
  membranes, so the nerve makes the granule cells discharge matrix-acting factors
  onto the collagen. One neural line serves many joints, so a whole spine field changes
  state together.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- pneumatic
- host_jaw
parameters:
- name: joints set per control line
  min: 2
  max: 8
  unit: count
  note: proposed broadcast stiffness line, after one radial nerve serving many spine
    joints
- name: state change time
  min: 5
  max: 120
  unit: s
  note: tissue response is seconds to minutes (Motokawa 1984), the reflex trigger
    itself is near-instant
- name: control line travel
  min: 2
  max: 12
  unit: mm
  note: proposed
- name: sheath inner diameter
  min: 1.0
  max: 2.5
  unit: mm
  note: proposed Bowden bore printable in TPU/PETG
- name: release stimulus threshold
  min: 0.001
  max: 0.001
  unit: mol/l
  note: 10^-3 mol/l noradrenaline softens the urchin catch apparatus (Motokawa 2012);
    the printed analogue is a threshold, not a dose
- name: spine-joint ligament span
  min: 1
  max: 4
  unit: mm
  note: estimated; no size reported in the fetched text
- name: sensor-to-state delay
  min: 0.1
  max: 5
  unit: s
  note: proposed for a proximity or light-gated release
references:
- doi: 10.1242/jeb.121053
  arxiv: null
  title: Sea urchin catch connective tissue controlled by nerves
  year: 2015
  resolved: true
- doi: 10.2142/biophys.52.s117_1
  arxiv: null
  title: 2PS040 Molecular mechanisms of reversible changes in stiffness of echinoderm
    collagenous 'catch' connective tissues(The 50th Annual Meeting of the Biophysical
    Society of Japan)
  year: 2012
  resolved: true
- doi: 10.1111/j.1469-185x.1984.tb00409.x
  arxiv: null
  title: CONNECTIVE TISSUE CATCH IN ECHINODERMS
  year: 1984
  resolved: true
- doi: 10.1086/bblv222n2p150
  arxiv: null
  title: Energy Expenditure Associated With Softening and Stiffening of Echinoderm
    Connective Tissue
  year: 2012
  resolved: true
tags:
- stiffen
- conform
- grasp
- lock
- wrap
confidence: 0.4
status: verified
restricted: false
notes: 'Overlaps blk_urchin_spine_catch_apparatus_ligament (whose organism list already
  includes Diadema setosum), blk_agitation_set_spine_ligament_catch, blk_echinoderm_joint_catch_ligament
  and the tendon route brick blk_route. The genuinely new brick idea is architectural:
  stiffness addressed by one broadcast line for a whole finger, soft on approach and
  stiffened on contact, instead of a tendon per joint - and the detergent control
  (Yamada 2012 poster) shows the switching substance acts on the matrix, so the line
  can be mechanical rather than chemical. Caveats: 10.1242/jeb.121053 is a Journal
  of Experimental Biology news-and-view piece about Motokawa''s own experiment, not
  a primary paper, so the spine-waving detail is secondhand; no dimensions, prints
  or robot versions are given anywhere in this seed, so every number on the print
  side is proposed and bio_scale_mm is an estimate of the spine joint plus its capsule.
  No embedded instructions in the fetched texts.'
provenance:
  query: echinoderm catch connective tissue
  seed: j026
  source: openalex
  worker: j026
  batch: 3
---

# Nerve-gated spine-joint catch softening

Organism: Diadema setosum (long-spined sea urchin); comparative Anthocidaris crassispina and Strongylocentrotus spp..

Structure. Catch connective tissue in the ligamentous capsule of the spine ball-and-socket joint, with granule-containing neurosecretory-like (juxtaligamental) cells in the collagenous matrix and a radial nerve branch running to it.

Function. Holds the spine field rigid for defence and posture, then releases it so the urchin waves its spines when a shadow passes overhead, the response that avoids being nibbled by fish.

Mechanism. Motokawa's experiment showed that a passing shadow makes the catch tissue at the spine base soften in step with activation of the muscles that wave the spines, the first direct proof that the tissue's state is set by nerves rather than by circulating factors, since action potentials are rare and short-travelling in echinoderm nerves. The route is chemical: acetylcholine, adrenaline and oligopeptides change the stiffness of living pieces but stop working once detergent dissolves the cell membranes, so the nerve makes the granule cells discharge matrix-acting factors onto the collagen. One neural line serves many joints, so a whole spine field changes state together.

Scale: organism 5 to 40 mm; proposed brick 60 to 140 mm.

References:
- Sea urchin catch connective tissue controlled by nerves (2015), doi:10.1242/jeb.121053
- 2PS040 Molecular mechanisms of reversible changes in stiffness of echinoderm collagenous 'catch' connective tissues(The 50th Annual Meeting of the Biophysical Society of Japan) (2012), doi:10.2142/biophys.52.s117_1
- CONNECTIVE TISSUE CATCH IN ECHINODERMS (1984), doi:10.1111/j.1469-185x.1984.tb00409.x
- Energy Expenditure Associated With Softening and Stiffening of Echinoderm Connective Tissue (2012), doi:10.1086/bblv222n2p150

Notes. Overlaps blk_urchin_spine_catch_apparatus_ligament (whose organism list already includes Diadema setosum), blk_agitation_set_spine_ligament_catch, blk_echinoderm_joint_catch_ligament and the tendon route brick blk_route. The genuinely new brick idea is architectural: stiffness addressed by one broadcast line for a whole finger, soft on approach and stiffened on contact, instead of a tendon per joint - and the detergent control (Yamada 2012 poster) shows the switching substance acts on the matrix, so the line can be mechanical rather than chemical. Caveats: 10.1242/jeb.121053 is a Journal of Experimental Biology news-and-view piece about Motokawa's own experiment, not a primary paper, so the spine-waving detail is secondhand; no dimensions, prints or robot versions are given anywhere in this seed, so every number on the print side is proposed and bio_scale_mm is an estimate of the spine joint plus its capsule. No embedded instructions in the fetched texts.
