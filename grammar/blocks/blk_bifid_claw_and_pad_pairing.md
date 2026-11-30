---
id: blk_bifid_claw_and_pad_pairing
name: Bifid claw and pad pairing
organism: Coccinellidae (11 ladybird species, incl. Harmonia axyridis, Coccinella
  septempunctata, Chnootriba elaterii)
structure: Each tarsus pairs a soft hairy pad, whose tenent setae sit in a highly
  compliant resilin-rich cuticle on tarsomeres 1 and 2, with a pair of pretarsal claws.
  In the species whose elytra are furred with microtrichia the males have dimorphic,
  deeply cleft or bifid claws with a wide basal tooth, while species with smooth waxy
  elytra put the investment into enlarged discoidal setae and show little or no claw
  dimorphism.
function: It keeps a male attached to a curved counterpart that may be either smooth
  and waxy or covered in fine hairs, during mating, and the same dual device serves
  normal walking on both plant and mineral surfaces.
mechanism: 'The two channels are complementary and the animal weights them by the
  counterpart''s topography: the compliant pad makes molecular contact where there
  are no asperities, while the split claw lets a filament slide into the cleft and
  jam against the wide basal tooth so hairs, fibres and edges are held by interlock
  and resisted back-out. Attachment force measured on beetles depends on sex, substrate
  wettability and substrate geometry together, so neither channel works alone on a
  mixed surface. For a brick this is an interchangeable-face rule: a furred or looped
  counter-surface calls for a hooked, cleft-tooth element, a smooth one for a soft
  disc face, and the two can share one fingertip.'
bio_scale_mm:
- 0.3
- 0.3
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: counter-surface hair sampling window
  min: 0.3
  max: 0.3
  unit: mm
  note: elytral setae density counted in a 300 um x 300 um square; the only absolute
    length the paper reports for this device
- name: pad area share of a tarsomere
  min: 30
  max: 40
  unit: '%'
  note: male disco-setae coverage, fore- and midleg
- name: counter-surface water contact angle
  min: 90.6
  max: 92.4
  unit: deg
  note: female Harmonia elytra; the smooth-waxy end of the pairing rule
- name: claw cleft depth
  min: null
  max: null
  unit: null
  note: described as a deep cleft separating a wide basal tooth from the distal claw;
    no measurement in the text I received
- name: printed hook cleft width
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed to catch loop pile and 0.2-1 mm fibres; no source value
- name: printed pad-and-hook area ratio
  min: 30
  max: 70
  unit: '%'
  note: proposed span of the bio rule 'hairy counterpart - more claw, smooth counterpart
    - more pad'
references:
- doi: 10.1002/jmor.70041
  arxiv: null
  title: Sexual Dimorphism of Tarsal Attachment Devices and Their Relation to Mating
    in Coccinellidae
  year: 2025
  resolved: true
- doi: 10.1016/j.jinsphys.2025.104835
  arxiv: null
  title: Sexual dimorphism of tarsal structures and attachment forces in Diabrotica
    virgifera virgifera LeConte (Coleoptera, Chrysomelidae, Galerucinae).
  year: 2025
  resolved: true
tags:
- grasp
- lock
- adhere
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: blk_claw_seta_hybrid_tarsal_tip, blk_claw_rim_with_soft_pad_synergy,
  blk_beetle_claw_spiny_interlocking_grip and blk_squirrel_claw_asperity_hook_lock
  already cover claws-plus-pad tips, and pad_microspine plus the hooks-on-fabric class
  cover the hook side. The new content is the selection rule itself, quantified across
  11 species and tied to the counterpart surface (bifid dimorphic claws where the
  surface is furred, enlarged discs where it is smooth, and pad dimorphism only in
  larger species), which is what makes it usable as a template chooser rather than
  another tip geometry. It also carries a size trade-off worth keeping: in small species
  claw dimorphism alone suffices, in large species the hairy pad does the work. bio_scale_mm
  set to 0.3 mm, the reported counting window, because the part of Saitta 2025 I received
  gives no absolute claw or tarsomere length; disclose before promotion. print_scale_mm
  15-40 mm chosen as a fingertip carrying both a pad face and a cleft hook; my proposal,
  nothing printed in the sources. Highest confidence of the five because the cleft
  hook is trivially printable in PLA or PETG and works by interlock rather than by
  a fluid film, but that is friction and capture, not adhesion, so the class''s FDM
  evidence requirement is still unmet here.'
provenance:
  query: beetle tarsal setae wet adhesion
  seed: g012
  source: s2
  worker: g012
  batch: 3
---

# Bifid claw and pad pairing

Organism: Coccinellidae (11 ladybird species, incl. Harmonia axyridis, Coccinella septempunctata, Chnootriba elaterii).

Structure. Each tarsus pairs a soft hairy pad, whose tenent setae sit in a highly compliant resilin-rich cuticle on tarsomeres 1 and 2, with a pair of pretarsal claws. In the species whose elytra are furred with microtrichia the males have dimorphic, deeply cleft or bifid claws with a wide basal tooth, while species with smooth waxy elytra put the investment into enlarged discoidal setae and show little or no claw dimorphism.

Function. It keeps a male attached to a curved counterpart that may be either smooth and waxy or covered in fine hairs, during mating, and the same dual device serves normal walking on both plant and mineral surfaces.

Mechanism. The two channels are complementary and the animal weights them by the counterpart's topography: the compliant pad makes molecular contact where there are no asperities, while the split claw lets a filament slide into the cleft and jam against the wide basal tooth so hairs, fibres and edges are held by interlock and resisted back-out. Attachment force measured on beetles depends on sex, substrate wettability and substrate geometry together, so neither channel works alone on a mixed surface. For a brick this is an interchangeable-face rule: a furred or looped counter-surface calls for a hooked, cleft-tooth element, a smooth one for a soft disc face, and the two can share one fingertip.

Scale: organism 0.3 to 0.3 mm; proposed brick 15 to 40 mm.

References:
- Sexual Dimorphism of Tarsal Attachment Devices and Their Relation to Mating in Coccinellidae (2025), doi:10.1002/jmor.70041
- Sexual dimorphism of tarsal structures and attachment forces in Diabrotica virgifera virgifera LeConte (Coleoptera, Chrysomelidae, Galerucinae). (2025), doi:10.1016/j.jinsphys.2025.104835

Notes. Overlap: blk_claw_seta_hybrid_tarsal_tip, blk_claw_rim_with_soft_pad_synergy, blk_beetle_claw_spiny_interlocking_grip and blk_squirrel_claw_asperity_hook_lock already cover claws-plus-pad tips, and pad_microspine plus the hooks-on-fabric class cover the hook side. The new content is the selection rule itself, quantified across 11 species and tied to the counterpart surface (bifid dimorphic claws where the surface is furred, enlarged discs where it is smooth, and pad dimorphism only in larger species), which is what makes it usable as a template chooser rather than another tip geometry. It also carries a size trade-off worth keeping: in small species claw dimorphism alone suffices, in large species the hairy pad does the work. bio_scale_mm set to 0.3 mm, the reported counting window, because the part of Saitta 2025 I received gives no absolute claw or tarsomere length; disclose before promotion. print_scale_mm 15-40 mm chosen as a fingertip carrying both a pad face and a cleft hook; my proposal, nothing printed in the sources. Highest confidence of the five because the cleft hook is trivially printable in PLA or PETG and works by interlock rather than by a fluid film, but that is friction and capture, not adhesion, so the class's FDM evidence requirement is still unmet here.
