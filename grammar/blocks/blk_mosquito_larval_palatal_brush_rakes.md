---
id: blk_mosquito_larval_palatal_brush_rakes
name: Mosquito larval palatal brush rakes
organism: Culicidae (mosquito) 4th-instar larva
structure: Two lateral palatal brushes that sit folded inside the head capsule, a
  maxilla whose front carries a comb of short lanceolate setae (laciniarastrum) plus
  a row of spicules, and long aciculate setae branching from head, thorax and abdomen.
  Behind them a toothed plate, the dorsomentum, has one prominent middle tooth with
  nine regular teeth either side.
function: 'Sweeping and straining: the rake rows catch fine plant and animal particles
  suspended in the water or resting on the bottom and hand them to the grinding mouthparts
  (Ross 1947). Predaceous genera replace the rake with sharp-toothed grasping parts.'
mechanism: Each rake is an angled row of multi-branched setae, so adjacent rows overlap
  into a sieve with graded aperture. The setae are stiff enough to hold spacing in
  flow yet slender enough to bend and release the caught material, and the 19-tooth
  plate behind the brush closes the array so solids pass and water drains.
bio_scale_mm:
- 1.02
- 1.25
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: head capsule length
  min: 1.02
  max: 1.02
  unit: mm
  note: 4th-instar holotype, Miyagi 2022; sizes the biological carrier of the brush
    array
- name: head capsule width
  min: 1.25
  max: 1.25
  unit: mm
  note: same specimen
- name: setal branch count
  min: 3
  max: 17
  unit: branches per seta
  note: 'aciculate larval setae: 3-4 (13-V) up to 17 (13-T), Miyagi 2022'
- name: dorsomentum tooth count
  min: 19
  max: 19
  unit: teeth
  note: 1 prominent middle + 9 either side
- name: mandible ventral teeth
  min: 3
  max: 3
  unit: teeth
  note: plus one large apical tooth
- name: printed bristle diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed FDM value; no printed analogue in these sources
- name: printed bristle pitch
  min: 1.2
  max: 3.0
  unit: mm
  note: proposed, about 2.5-3x bristle diameter so the sieve stays open
- name: rake row count
  min: 2
  max: 4
  unit: rows
  note: proposed; source gives overlapping rake rows but no count
references:
- doi: 10.7601/mez.73.7
  arxiv: null
  title: 'Description of a new mosquito species, Topomyia (Suaymyia) puehensis, (Diptera:
    Culicidae) from Sarawak, Malaysia'
  year: 2022
  resolved: true
- doi: 10.21900/j.inhs.v24.195
  arxiv: null
  title: The Mosquitoes of Illinois (Diptera, Culicidae)
  year: 1947
  resolved: true
tags:
- brush
- capture
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: same family as existing tip brick pad_bristle (insect grooming setae
  and combs, status template). Adds counted geometry (3-17 setal branches, 19-tooth
  plate) but NO printed evidence, so it does not strengthen pad_bristle with a print
  reference. Doubts: our sources describe the arrangement and feeding role, not the
  sweeping kinematics; the straining mechanism above is a reading of ''strain, scoop,
  and ingest'' (Ross 1947) plus setal geometry. print_scale_mm chosen as a fingertip
  brush patch on a concave wiping face, roughly 20-35x the 1.02-1.25 mm head capsule
  that carries the biological array, because FDM cannot print 0.05 mm setae - the
  sieve pitch, not the organism, sets the floor. Seed caveat: this is NOT the antennal
  cleaning comb the query asked for; no hit in s092 describes one.'
provenance:
  query: mosquito antenna cleaning comb
  seed: s092
  source: openalex
  worker: s092
  batch: 1
---

# Mosquito larval palatal brush rakes

Organism: Culicidae (mosquito) 4th-instar larva.

Structure. Two lateral palatal brushes that sit folded inside the head capsule, a maxilla whose front carries a comb of short lanceolate setae (laciniarastrum) plus a row of spicules, and long aciculate setae branching from head, thorax and abdomen. Behind them a toothed plate, the dorsomentum, has one prominent middle tooth with nine regular teeth either side.

Function. Sweeping and straining: the rake rows catch fine plant and animal particles suspended in the water or resting on the bottom and hand them to the grinding mouthparts (Ross 1947). Predaceous genera replace the rake with sharp-toothed grasping parts.

Mechanism. Each rake is an angled row of multi-branched setae, so adjacent rows overlap into a sieve with graded aperture. The setae are stiff enough to hold spacing in flow yet slender enough to bend and release the caught material, and the 19-tooth plate behind the brush closes the array so solids pass and water drains.

Scale: organism 1.02 to 1.25 mm; proposed brick 20 to 45 mm.

References:
- Description of a new mosquito species, Topomyia (Suaymyia) puehensis, (Diptera: Culicidae) from Sarawak, Malaysia (2022), doi:10.7601/mez.73.7
- The Mosquitoes of Illinois (Diptera, Culicidae) (1947), doi:10.21900/j.inhs.v24.195

Notes. Overlap: same family as existing tip brick pad_bristle (insect grooming setae and combs, status template). Adds counted geometry (3-17 setal branches, 19-tooth plate) but NO printed evidence, so it does not strengthen pad_bristle with a print reference. Doubts: our sources describe the arrangement and feeding role, not the sweeping kinematics; the straining mechanism above is a reading of 'strain, scoop, and ingest' (Ross 1947) plus setal geometry. print_scale_mm chosen as a fingertip brush patch on a concave wiping face, roughly 20-35x the 1.02-1.25 mm head capsule that carries the biological array, because FDM cannot print 0.05 mm setae - the sieve pitch, not the organism, sets the floor. Seed caveat: this is NOT the antennal cleaning comb the query asked for; no hit in s092 describes one.
