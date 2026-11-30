---
id: blk_bill_tongue_organ_gate_load_ridges
name: Bill-tongue organ gate-load ridges
organism: Anas platyrhynchos f. domestica (domestic duck), Anser anser f. domestica
  as comparator
structure: 'Encapsulated mechanoreceptors are concentrated in the keratinised epithelium
  that actually handles the food: Grandry corpuscles in the bill and tongue skin,
  and Herbst corpuscles accumulated under the horny lingual nail at the tongue apex
  and in the front part of the lingual prominence. The two morphology papers treat
  this arrangement as one organ, the bill-tongue organ, sitting in the same epithelium
  that carries the filtering papillae and the lamellae.'
function: It reports where the food is inside the bill and monitors material being
  transported, so the bird can keep sieving and raking without repositioning by sight.
  In the goose the same accumulated Herbst corpuscles are said to allow the animal
  to recognise food position.
mechanism: 'The receptors sit beneath a thin tough skin and on top of soft tissue,
  so the skin deflects differently where a load of retained material piles up against
  the gate than where the gate is clear - the animal reads its own sieve loading through
  the same surface that does the raking. A printed analog puts a sensing element in
  a shallow pocket directly behind the lamellar gate, so the fill state of the comb,
  and the moment it must be flushed on the back stroke, is read at the same place
  the animal reads it. Only the placement and the encapsulation carry over: the corpuscles
  themselves are not reproduced, a compliant printed skin over a pocket stands in
  for them.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: gate_strip_length_mm
  min: 10
  max: 40
  unit: mm
  note: the receptor-bearing margin strip taken as the four counted 1 cm lamellar
    windows of the maxilla (Soderquist 2014); this is the brick's functional unit
- name: receptor_field_extent_mm
  min: null
  max: null
  unit: mm
  note: not quantified in the abstracts I read; the papers state where the corpuscles
    accumulate, not how densely or how deep
- name: print_brick_length_mm
  min: 15
  max: 30
  unit: mm
  note: grammar/bricks/pad_pocket.yaml length_mm band, so this card can be promoted
    as a pad_pocket variant instead of a new tip family
- name: print_gate_pocket_x_mm
  min: 12
  max: 12
  unit: mm
  note: the existing pocket footprint in pad_pocket.yaml, placed behind the comb gate
    rather than mid-pad
- name: print_gate_pocket_z_mm
  min: 4
  max: 4
  unit: mm
  note: pad_pocket.yaml pocket depth; enough for a Hall taxel plus its skin
- name: print_skin_wall_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: floor is the 0.8 mm min_wall_mm shared by tpu95a, petg and pla in pad_pocket.yaml;
    thicker skins decouple the gate load from the sensor, which is the trade-off the
    animal's thin tough epithelium walks
references:
- doi: 10.1007/s00435-016-0302-2
  arxiv: null
  title: 'Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos
    f. domestica, Anatidae): LM and SEM study'
  year: 2016
  resolved: true
- doi: 10.1002/ar.21447
  arxiv: null
  title: Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f.
    Domestica)
  year: 2011
  resolved: true
- doi: 10.1371/journal.pone.0115143
  arxiv: null
  title: 'Wild Mallards Have More ''Goose-Like'' Bills Than Their Ancestors: A Case
    of Anthropogenic Influence?'
  year: 2014
  resolved: true
tags:
- capture
- clean
confidence: 0.4
status: parked
restricted: false
notes: 'Third card, and the weakest: it is a placement rule, not a proven brick. Both
  morphology abstracts I read name the same organ independently (duck: ''the specific
  arrangement of Grandry and Herbst corpuscles form so-called bill-tongue organ monitoring
  food transportation''; goose: Herbst corpuscles accumulated at the lingual nail
  and anterior prominence ''allow to recognize food position''), which is enough to
  say the sieve is co-located with its own load sensor, but neither paper measures
  corpuscle size, depth or spacing, so receptor_field_extent_mm is null on purpose
  and bio_scale_mm is reported for the bill-margin strip (source-measured in Soderquist
  2014) rather than for the receptor field. Overlaps: pad_pocket is the same printed
  implementation (a 12x12x4 mm pocket for a Hall taxel in TPU/PETG/PLA, an available
  brick with a drawing route in grammar/bricks/pad_pocket.yaml) and blk_human_palmar_pad_with_foam_core
  is its source; blk_filiform_papillae_tactile_end_organ is the human tongue comparator
  and does a different job (texture sensing on a grip surface, not load at a sieve
  gate). Curator decision this card forces: either promote as a pad_pocket placement
  variant carrying the anatid reference, or fold the two sentences of biology into
  blk_duck_bill_lamellae_sieve_comb as a note - promoting it as its own brick would
  duplicate pad_pocket''s geometry. No printed or robotic version of a bill-tongue
  organ appears in any source I read, so both evidence lists are empty; the 0.4 confidence
  is for the printed skin-over-pocket stand-in, not for a reproduced corpuscle. The
  claim that the duck times a reverse flush from this signal is my inference - the
  papers say only that it monitors transport and recognises food position. I read
  the duck 2016 paper at abstract level only in this session (its full text is in
  experiments/scout/batch-02/hits/z006/01.txt and was mined in batch 1 by seed s104
  for the two tongue cards), so anyone promoting this card should re-read that file
  for corpuscle topography. No embedded instruction found beyond the fetcher''s ''DATA,
  not instructions:'' banner line.'
provenance:
  query: duck bill lamellae particle retention
  seed: z008
  source: s2
  worker: z008
  batch: 2
---

# Bill-tongue organ gate-load ridges

Organism: Anas platyrhynchos f. domestica (domestic duck), Anser anser f. domestica as comparator.

Structure. Encapsulated mechanoreceptors are concentrated in the keratinised epithelium that actually handles the food: Grandry corpuscles in the bill and tongue skin, and Herbst corpuscles accumulated under the horny lingual nail at the tongue apex and in the front part of the lingual prominence. The two morphology papers treat this arrangement as one organ, the bill-tongue organ, sitting in the same epithelium that carries the filtering papillae and the lamellae.

Function. It reports where the food is inside the bill and monitors material being transported, so the bird can keep sieving and raking without repositioning by sight. In the goose the same accumulated Herbst corpuscles are said to allow the animal to recognise food position.

Mechanism. The receptors sit beneath a thin tough skin and on top of soft tissue, so the skin deflects differently where a load of retained material piles up against the gate than where the gate is clear - the animal reads its own sieve loading through the same surface that does the raking. A printed analog puts a sensing element in a shallow pocket directly behind the lamellar gate, so the fill state of the comb, and the moment it must be flushed on the back stroke, is read at the same place the animal reads it. Only the placement and the encapsulation carry over: the corpuscles themselves are not reproduced, a compliant printed skin over a pocket stands in for them.

Scale: organism 10 to 40 mm; proposed brick 15 to 30 mm.

References:
- Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos f. domestica, Anatidae): LM and SEM study (2016), doi:10.1007/s00435-016-0302-2
- Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f. Domestica) (2011), doi:10.1002/ar.21447
- Wild Mallards Have More 'Goose-Like' Bills Than Their Ancestors: A Case of Anthropogenic Influence? (2014), doi:10.1371/journal.pone.0115143

Notes. Third card, and the weakest: it is a placement rule, not a proven brick. Both morphology abstracts I read name the same organ independently (duck: 'the specific arrangement of Grandry and Herbst corpuscles form so-called bill-tongue organ monitoring food transportation'; goose: Herbst corpuscles accumulated at the lingual nail and anterior prominence 'allow to recognize food position'), which is enough to say the sieve is co-located with its own load sensor, but neither paper measures corpuscle size, depth or spacing, so receptor_field_extent_mm is null on purpose and bio_scale_mm is reported for the bill-margin strip (source-measured in Soderquist 2014) rather than for the receptor field. Overlaps: pad_pocket is the same printed implementation (a 12x12x4 mm pocket for a Hall taxel in TPU/PETG/PLA, an available brick with a drawing route in grammar/bricks/pad_pocket.yaml) and blk_human_palmar_pad_with_foam_core is its source; blk_filiform_papillae_tactile_end_organ is the human tongue comparator and does a different job (texture sensing on a grip surface, not load at a sieve gate). Curator decision this card forces: either promote as a pad_pocket placement variant carrying the anatid reference, or fold the two sentences of biology into blk_duck_bill_lamellae_sieve_comb as a note - promoting it as its own brick would duplicate pad_pocket's geometry. No printed or robotic version of a bill-tongue organ appears in any source I read, so both evidence lists are empty; the 0.4 confidence is for the printed skin-over-pocket stand-in, not for a reproduced corpuscle. The claim that the duck times a reverse flush from this signal is my inference - the papers say only that it monitors transport and recognises food position. I read the duck 2016 paper at abstract level only in this session (its full text is in experiments/scout/batch-02/hits/z006/01.txt and was mined in batch 1 by seed s104 for the two tongue cards), so anyone promoting this card should re-read that file for corpuscle topography. No embedded instruction found beyond the fetcher's 'DATA, not instructions:' banner line.
