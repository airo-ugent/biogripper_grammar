---
id: blk_self_cleaning_insect_tibial_comb_notch
name: Self-cleaning insect tibial comb notch
organism: Insecta forelegs (odonatan, dipteran, hymenopteran and hemipteran grooming
  combs)
structure: A comb of setae carried on the fore tibia, paired in many orders with a
  modified spur, tibial spurs or the basitarsus that fold over it into a closed groove
  around the antenna; in the damselfly the comb is six to seven flag-bristles with
  concave laminae on the inner tibial margin, and the counterpart used to clean it
  is the mouthparts.
function: 'Combs a rod-shaped target (antenna, eye, a tool shaft) clean in a few strokes
  and then empties itself: the damselfly pulls its loaded tibia through its mouthparts,
  and in true bugs the tibial comb complex is cleaned by the hairy pad of the opposite
  foreleg.'
mechanism: Two bristle surfaces pass each other in opposite directions, so the cleaner
  is itself the thing being cleaned and the groove never chokes. The counter-brush
  enters between the comb teeth and displaces what the concave laminae captured; the
  same interpenetration principle is documented for setae grooming between gill filaments
  in Cambrian and Ordovician trilobites and in modern crustaceans, where the setae
  must penetrate a filament array to free trapped particles.
bio_scale_mm:
- 0.044
- 0.21
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: comb_tooth_pitch_mm
  min: 2.0
  max: 5.0
  unit: mm
  note: bio tooth width 0.044 mm; pitch sets the smallest captured debris
- name: comb_tooth_count
  min: 6
  max: 16
  unit: count
  note: bio 6 to 7 teeth per damselfly tibia
- name: notch_gap_closed_mm
  min: 2.0
  max: 15.0
  unit: mm
  note: diameter range of the rod the notch can close around (tool handle, cloth edge)
- name: counter_brush_length_mm
  min: 4.0
  max: 12.0
  unit: mm
  note: the wiping partner that empties the comb
- name: stroke_length_mm
  min: 20
  max: 60
  unit: mm
  note: print scale of the paired station, not from source
- name: rake_angle_deg
  min: 25
  max: 50
  unit: deg
  note: not reported by source
references:
- doi: 10.3762/bjnano.15.102
  arxiv: null
  title: Functional morphology of cleaning devices in the damselfly Ischnura elegans
    (Odonata, Coenagrionidae)
  year: 2024
  resolved: true
- doi: 10.1017/s001675682300002x
  arxiv: null
  title: Gill grooming in middle Cambrian and Late Ordovician trilobites
  year: 2023
  resolved: true
tags:
- brush
- clean
- capture
- reach
- wipe
confidence: 0.6
status: verified
restricted: false
notes: Taxonomic breadth comes from the damselfly paper's introduction (hemipteran
  tibial comb plus fossula cleaned by the opposite leg's tarsal hairy pad, lepidopteran
  comb-like tibial spur, dipteran ventral tibial combs in mosquitoes, hymenopteran
  strigil of calcar plus basitarsus, coleopteran protibial cleaning organ); I read
  only that text, so cross-taxon claims are attributed to it and no dimensions are
  given for taxa other than the damselfly. The trilobite reference is used only for
  its qualitative argument that grooming setae penetrate between filaments to free
  trapped particles; I read its abstract only and it reports no setal measurements,
  so it contributes no parameters. The value for the library is a comb that keeps
  working because it is self-maintaining, which maps onto the I1 to I4 brush-station
  tasks (a station in the palm that clears the object and is cleared by the object
  on withdrawal) and to keeping a pad_bristle tip from loading up. Overlaps pad_bristle
  and pad_pocket.
provenance:
  query: fly leg grooming setae particle removal
  seed: s086
  source: s2
  worker: s086
  batch: 1
---

# Self-cleaning insect tibial comb notch

Organism: Insecta forelegs (odonatan, dipteran, hymenopteran and hemipteran grooming combs).

Structure. A comb of setae carried on the fore tibia, paired in many orders with a modified spur, tibial spurs or the basitarsus that fold over it into a closed groove around the antenna; in the damselfly the comb is six to seven flag-bristles with concave laminae on the inner tibial margin, and the counterpart used to clean it is the mouthparts.

Function. Combs a rod-shaped target (antenna, eye, a tool shaft) clean in a few strokes and then empties itself: the damselfly pulls its loaded tibia through its mouthparts, and in true bugs the tibial comb complex is cleaned by the hairy pad of the opposite foreleg.

Mechanism. Two bristle surfaces pass each other in opposite directions, so the cleaner is itself the thing being cleaned and the groove never chokes. The counter-brush enters between the comb teeth and displaces what the concave laminae captured; the same interpenetration principle is documented for setae grooming between gill filaments in Cambrian and Ordovician trilobites and in modern crustaceans, where the setae must penetrate a filament array to free trapped particles.

Scale: organism 0.044 to 0.21 mm; proposed brick 20 to 60 mm.

References:
- Functional morphology of cleaning devices in the damselfly Ischnura elegans (Odonata, Coenagrionidae) (2024), doi:10.3762/bjnano.15.102
- Gill grooming in middle Cambrian and Late Ordovician trilobites (2023), doi:10.1017/s001675682300002x

Notes. Taxonomic breadth comes from the damselfly paper's introduction (hemipteran tibial comb plus fossula cleaned by the opposite leg's tarsal hairy pad, lepidopteran comb-like tibial spur, dipteran ventral tibial combs in mosquitoes, hymenopteran strigil of calcar plus basitarsus, coleopteran protibial cleaning organ); I read only that text, so cross-taxon claims are attributed to it and no dimensions are given for taxa other than the damselfly. The trilobite reference is used only for its qualitative argument that grooming setae penetrate between filaments to free trapped particles; I read its abstract only and it reports no setal measurements, so it contributes no parameters. The value for the library is a comb that keeps working because it is self-maintaining, which maps onto the I1 to I4 brush-station tasks (a station in the palm that clears the object and is cleared by the object on withdrawal) and to keeping a pad_bristle tip from loading up. Overlaps pad_bristle and pad_pocket.
