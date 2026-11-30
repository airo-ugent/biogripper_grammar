---
id: blk_heterocoelous_saddle_neck_joint
name: Heterocoelous saddle neck joint
organism: Struthio camelus (ostrich) and other birds; articulated cervicals of Andalgalornis
  steulleti
structure: Each cervical centrum ends in a saddle-shaped heterocoelous articular face
  that mates with the reciprocally curved face of the next vertebra, and the pair
  is backed dorsally by a cranial and a caudal set of gliding zygapophyseal facets
  at the base of the neural arch. A cartilage end-cap and a synovial capsule with
  real inter-vertebral spacing sit between the two bony faces.
function: It lets the neck bend far in the dorsoventral and the mediolateral planes
  at every single joint while each joint still carries axial load, and it blocks rotation
  of one vertebra on the next so head aim stays repeatable. In the ostrich it gives
  12 to 25.6 degrees of dorsal and up to 15.6 degrees of ventral excursion per joint
  with all tissues intact.
mechanism: 'Because the saddle is convex one way and concave the other, the two faces
  can only separate by sliding along the saddle, which is why the joint bends in two
  planes yet resists rotation; Tambussi and colleagues describe exactly this combination,
  a saddle-shaped intercorporalis face plus two dorsal sliding surfaces, giving large
  dorsoventral movement with rotation prevented. Excursion is capped by how far the
  paired zygapophyses still overlap, formalised as the ONP50 rule, never less than
  50 percent of the zygapophyseal articular surface length, against 100 percent overlap
  in the neutral pose. Cobley and colleagues showed this bony cap is the optimistic
  end: sequential removal of long dorsal, long ventral and lateral muscle groups,
  then the single-segment muscles, then the ligamentum elasticum each raised measured
  ROM, and wet cartilage, dried cartilage and excised cartilage changed it again,
  so the working stop is set by soft clearance inside the capsule, not by bone alone.'
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 18.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: dorsal excursion per joint, all tissues intact
  min: 12
  max: 25.6
  unit: deg
  note: 'ostrich C3-C15: 12-19 anterior, 19.6-25.6 in C7-C11, 13-15 in C12-C15 (Cobley
    2013)'
- name: ventral excursion per joint
  min: 0
  max: 15.6
  unit: deg
  note: max 15.6 at joint 7; C12-C15 cannot ventroflex past 0 deg with tissues intact
    (Cobley 2013)
- name: lateral excursion per joint
  min: 5
  max: 10
  unit: deg
  note: reported as more than 10 deg for C5-C10 and less than 5 deg at the base of
    the neck (Cobley 2013)
- name: zygapophyseal overlap at the stop
  min: 50
  max: 100
  unit: percent of facet length
  note: ONP50 stop against the ONP neutral pose; Cobley 2013 rejects ONP50 as a stand-alone
    ROM predictor
- name: compliant interposition layer between centra
  min: null
  max: null
  unit: mm
  note: the cartilage end-cap was tested wet, dried and excised and each changed joint
    ROM; no thickness in the fetched text, but this is the printed-disc parameter,
    a TPU cap between PETG centra
- name: joints in the bending stack
  min: 11
  max: 25
  unit: count
  note: ostrich measured C3-C15, Andalgalornis 13 neck vertebrae, birds 9-25 cervicals
    (Cobley 2013; Tambussi 2012; Mallo 2021)
- name: centrum elongation index I2
  min: null
  max: null
  unit: ratio
  note: I2 equals centrum length over cranial articular width, defined and tabulated
    by Tambussi 2012; the table values fall outside the fetched 20k characters
references:
- doi: 10.1371/journal.pone.0072187
  arxiv: null
  title: 'Inter-Vertebral Flexibility of the Ostrich Neck: Implications for Estimating
    Sauropod Neck Flexibility'
  year: 2013
  resolved: true
- doi: 10.1371/journal.pone.0037701
  arxiv: null
  title: Flexibility along the Neck of the Neogene Terror Bird Andalgalornis steulleti
    (Aves Phorusrhacidae)
  year: 2012
  resolved: true
tags:
- conform
- reach
- stiffen
confidence: 0.72
status: verified
restricted: false
notes: 'Target use: a two-plane self-retained wrist or finger joint brick for the
  wrist and dxl_wrist family, where the pad must stay flush over a convex pipe or
  a concave bowl without an external link. OVERLAP: the same stacked-interlocking-segment
  idea as the promoted vertebra brick (blk_brittle_star_ossicle), but the existing
  card carries neither a doubly curved saddle articulation with two-plane bending
  and blocked rotation, nor a quantified per-joint ROM cap, so this adds new geometry
  and new numbers. FDM: neither source printed or built anything, both are anatomy
  and palaeontology, so both evidence lists are empty by rule; the printability case
  is the plain mechanical argument allowed by criterion 1, namely a convex-concave
  saddle pair printed in one TPU pass with 0.3 to 0.5 mm diametral clearance, captive
  in tension and support-free if the saddle axis stays horizontal. SIZE CAVEAT: the
  fetched texts report angles and counts but no vertebral dimensions, so bio_scale_mm
  is estimated from the 1 cm scale bars on Figs 4 and 5 of Tambussi 2012 for an animal
  stated to be 1.4 m tall and about 40 kg, and is order-of-magnitude only. DESIGN
  CAVEAT from the sources: Tambussi''s angles are goniometer readings on an articulated
  fossil column and Cobley showed soft tissue and cartilage cut ROM below the bony
  limit, so a printed version needs explicit compliant clearance or its stops will
  not reach the angles listed here.'
provenance:
  query: vertebrate neck vertebrae flexibility range
  seed: s155
  source: openalex
  worker: s155
  batch: 1
---

# Heterocoelous saddle neck joint

Organism: Struthio camelus (ostrich) and other birds; articulated cervicals of Andalgalornis steulleti.

Structure. Each cervical centrum ends in a saddle-shaped heterocoelous articular face that mates with the reciprocally curved face of the next vertebra, and the pair is backed dorsally by a cranial and a caudal set of gliding zygapophyseal facets at the base of the neural arch. A cartilage end-cap and a synovial capsule with real inter-vertebral spacing sit between the two bony faces.

Function. It lets the neck bend far in the dorsoventral and the mediolateral planes at every single joint while each joint still carries axial load, and it blocks rotation of one vertebra on the next so head aim stays repeatable. In the ostrich it gives 12 to 25.6 degrees of dorsal and up to 15.6 degrees of ventral excursion per joint with all tissues intact.

Mechanism. Because the saddle is convex one way and concave the other, the two faces can only separate by sliding along the saddle, which is why the joint bends in two planes yet resists rotation; Tambussi and colleagues describe exactly this combination, a saddle-shaped intercorporalis face plus two dorsal sliding surfaces, giving large dorsoventral movement with rotation prevented. Excursion is capped by how far the paired zygapophyses still overlap, formalised as the ONP50 rule, never less than 50 percent of the zygapophyseal articular surface length, against 100 percent overlap in the neutral pose. Cobley and colleagues showed this bony cap is the optimistic end: sequential removal of long dorsal, long ventral and lateral muscle groups, then the single-segment muscles, then the ligamentum elasticum each raised measured ROM, and wet cartilage, dried cartilage and excised cartilage changed it again, so the working stop is set by soft clearance inside the capsule, not by bone alone.

Scale: organism 15 to 45 mm; proposed brick 18 to 40 mm.

References:
- Inter-Vertebral Flexibility of the Ostrich Neck: Implications for Estimating Sauropod Neck Flexibility (2013), doi:10.1371/journal.pone.0072187
- Flexibility along the Neck of the Neogene Terror Bird Andalgalornis steulleti (Aves Phorusrhacidae) (2012), doi:10.1371/journal.pone.0037701

Notes. Target use: a two-plane self-retained wrist or finger joint brick for the wrist and dxl_wrist family, where the pad must stay flush over a convex pipe or a concave bowl without an external link. OVERLAP: the same stacked-interlocking-segment idea as the promoted vertebra brick (blk_brittle_star_ossicle), but the existing card carries neither a doubly curved saddle articulation with two-plane bending and blocked rotation, nor a quantified per-joint ROM cap, so this adds new geometry and new numbers. FDM: neither source printed or built anything, both are anatomy and palaeontology, so both evidence lists are empty by rule; the printability case is the plain mechanical argument allowed by criterion 1, namely a convex-concave saddle pair printed in one TPU pass with 0.3 to 0.5 mm diametral clearance, captive in tension and support-free if the saddle axis stays horizontal. SIZE CAVEAT: the fetched texts report angles and counts but no vertebral dimensions, so bio_scale_mm is estimated from the 1 cm scale bars on Figs 4 and 5 of Tambussi 2012 for an animal stated to be 1.4 m tall and about 40 kg, and is order-of-magnitude only. DESIGN CAVEAT from the sources: Tambussi's angles are goniometer readings on an articulated fossil column and Cobley showed soft tissue and cartilage cut ROM below the bony limit, so a printed version needs explicit compliant clearance or its stops will not reach the angles listed here.
