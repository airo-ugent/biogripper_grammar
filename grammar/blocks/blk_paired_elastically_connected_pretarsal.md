---
id: blk_paired_elastically_connected_pretarsal
name: Paired elastically connected pretarsal claws
organism: Insecta and Araneae pretarsi (paired claws joined by a flexible membrane)
structure: Two slender, curved, thin-walled claw shells that arise side by side from
  the pretarsus and are joined near their bases by compliant cuticle (the arthrodial
  membrane) rather than being rooted in one rigid block.
function: Produces dependable grip on random, craterous textures during locomotion,
  where the foot cannot guarantee that a single point lands in a favourable pit; the
  pair keeps at least one claw engaged while the other is deflected.
mechanism: Numerical simulation of elastically connected shells on a randomly generated
  craterous surface shows a solitary claw is not optimal because its travel over the
  irregularities is unstable - it is alternately wedged and thrown clear. With two
  or three claws sharing an elastic connection, the compliant link redistributes load
  so contacts that are geometrically favourable survive and unfavourable ones yield,
  and the optimum claw number comes out between two and three with a slight preference
  for two.
bio_scale_mm:
- 0.05
- 0.6
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: claws per contact unit
  min: 2
  max: 3
  unit: '-'
  note: modelled optimum on craterous random terrain, slight preference for two
- name: elastic coupling compliance
  min: null
  max: null
  unit: null
  note: 'the paper''s key variable: the basal link must be compliant, not rigid; no
    stiffness value in the text I hold'
- name: basal membrane thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: proposed print proxy for the elastic cuticle - vary wall thickness in one
    monolithic TPU part
- name: centre-to-centre claw spacing
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed; should sit near the spacing of the target asperities so both claws
    can find holds
- name: divergence angle between paired claws
  min: 10
  max: 40
  unit: deg
  note: proposed splay so that one claw always points into a crater under yaw error
- name: substrate crater radius
  min: null
  max: null
  unit: null
  note: the model's terrain is a numerically generated random surface; no amplitude
    figures in the portion I read
references:
- doi: 10.26599/frict.2025.9440991
  arxiv: null
  title: 'Why insect pretarsi are equipped with two claws: Elastically connected claws
    and their interlocking dynamics with the rough substrate'
  year: 2025
  resolved: true
- doi: 10.1038/srep26219
  arxiv: null
  title: The synergy between the insect-inspired claws and adhesive pads increases
    the attachment ability on various rough surfaces
  year: 2016
  resolved: true
tags:
- adhere
- lock
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'NEW: gives the pairing rule (2-3 hooks per compliant island, elastically coupled)
  that a single hook array would miss, and it is the mechanical reason to print the
  claw bases out of one soft web instead of a rigid plate. Acts as the compliant-mount
  analogue of the hook card: pairs with a wrist/mount brick because the elastic link
  is what tolerates misalignment. Evidence caveats: Gorb, Kovalev and Filippov is
  a numerical model only (movable digital automata on a random surface), so nothing
  was built or printed - both evidence lists are empty and confidence is for the printed
  geometry, not for a demonstrated device. The scraped ''full text'' for this hit
  was the journal webpage shell plus the abstract and reference stub, so no model
  parameters (asperity size, stiffness values) were recoverable; the two-claw optimum
  and the instability of a solitary claw are quoted from its abstract. The hits record
  dates this 2024, the page itself cites Friction 2025, 13(1): 9440991 (published
  online 9 December 2024), so I used 2025. bio_scale_mm and the geometry ranges other
  than claw count are estimates flagged as proposed.'
provenance:
  query: insect claw interlocking rough surface attachment
  seed: s114
  source: s2
  worker: s114
  batch: 1
---

# Paired elastically connected pretarsal claws

Organism: Insecta and Araneae pretarsi (paired claws joined by a flexible membrane).

Structure. Two slender, curved, thin-walled claw shells that arise side by side from the pretarsus and are joined near their bases by compliant cuticle (the arthrodial membrane) rather than being rooted in one rigid block.

Function. Produces dependable grip on random, craterous textures during locomotion, where the foot cannot guarantee that a single point lands in a favourable pit; the pair keeps at least one claw engaged while the other is deflected.

Mechanism. Numerical simulation of elastically connected shells on a randomly generated craterous surface shows a solitary claw is not optimal because its travel over the irregularities is unstable - it is alternately wedged and thrown clear. With two or three claws sharing an elastic connection, the compliant link redistributes load so contacts that are geometrically favourable survive and unfavourable ones yield, and the optimum claw number comes out between two and three with a slight preference for two.

Scale: organism 0.05 to 0.6 mm; proposed brick 10 to 30 mm.

References:
- Why insect pretarsi are equipped with two claws: Elastically connected claws and their interlocking dynamics with the rough substrate (2025), doi:10.26599/frict.2025.9440991
- The synergy between the insect-inspired claws and adhesive pads increases the attachment ability on various rough surfaces (2016), doi:10.1038/srep26219

Notes. NEW: gives the pairing rule (2-3 hooks per compliant island, elastically coupled) that a single hook array would miss, and it is the mechanical reason to print the claw bases out of one soft web instead of a rigid plate. Acts as the compliant-mount analogue of the hook card: pairs with a wrist/mount brick because the elastic link is what tolerates misalignment. Evidence caveats: Gorb, Kovalev and Filippov is a numerical model only (movable digital automata on a random surface), so nothing was built or printed - both evidence lists are empty and confidence is for the printed geometry, not for a demonstrated device. The scraped 'full text' for this hit was the journal webpage shell plus the abstract and reference stub, so no model parameters (asperity size, stiffness values) were recoverable; the two-claw optimum and the instability of a solitary claw are quoted from its abstract. The hits record dates this 2024, the page itself cites Friction 2025, 13(1): 9440991 (published online 9 December 2024), so I used 2025. bio_scale_mm and the geometry ranges other than claw count are estimates flagged as proposed.
