---
id: blk_paratenon_tendon_gliding_sleeve
name: Paratenon tendon gliding sleeve
organism: Homo sapiens (dorsal extensor apparatus of the finger)
structure: A very thin loose membrane, the paratenon, over the flat ribbon-like extensor
  tendon where it crosses the joint, a separate layer from the tendon and separately
  repairable. On the palmar side the equivalent is the synovial sheath with its vincula,
  which also carry the blood supply to tendon and sheath.
function: It lets a flattened tendon slide after being sutured, so a repair does not
  fuse to the joint and lose excursion. Losing that glide is what keeps an extension
  lag at the joint, and because one interphalangeal joint deforms its neighbour, a
  lagged distal joint can drive a compensatory swan-neck deformity proximally.
mechanism: Two loaded surfaces are held apart by a thin intervening membrane, so tendon
  excursion is not paid for with adhesion strength. Surgeons raise and close that
  membrane deliberately obliquely (lazy-S incision, edges undermined about 3 mm, 6-0
  suture) specifically to prevent re-adherence, and stagger its repair line away from
  the skin incision so the scar planes do not line up.
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 10.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: liner wall thickness
  min: 0.8
  max: 1.5
  unit: mm
  note: the paratenon is 'very thin' relative to its tendon; 0.8 mm is the grammar's
    min_wall_mm for PLA and PETG, so a printed liner sits at the process floor
- name: free glide length past the constricting band
  min: 3
  max: 10
  unit: mm
  note: 'Lee and Eun 2024 undermine the tendon edges by about 3 mm to suture; printed
    analogue: the sleeve runs past the pulley band on both sides'
- name: ribbon tendon width
  min: 4
  max: 8
  unit: mm
  note: estimate for the dorsal digital expansion; the source reports no mm for it
- name: excursion lost when the glide fails
  min: 0
  max: 25
  unit: deg
  note: 'Lee and Eun 2024: pre-operative lag -25 to -45 deg, mean final lag 6.5 deg,
    Crawford ''fair'' band 10-25 deg'
- name: sleeved tendon channel diameter
  min: 1.0
  max: 3.0
  unit: mm
  note: route.yaml channel_mm span; the sleeve adds clearance inside it and is where
    a printed TPU strip tendon (tpu_strip, min 4.0 mm) would matter
- name: sheath split-line geometry
  min: 0
  max: 1
  unit: straight=0 / oblique lazy-S=1
  note: 'the repair line is kept out of register with the overlying incision; printed
    analogue: staggered seam between the two halves of a clamshell channel'
references:
- doi: 10.3390/jcm13113215
  arxiv: null
  title: 'The Direct Tendon Suture and Paratenon Repair Technique for Acute Tendinous
    Mallet Finger: A Case Series'
  year: 2024
  resolved: true
- doi: 10.13107/jocr.2025.v15.i12.6450
  arxiv: null
  title: 'Flexor Tendon Injuries in Zone 3: A Comprehensive Review and Case Report
    on Flexor Digitorum Profundus Rupture of the Middle Finger'
  year: 2025
  resolved: true
- doi: 10.1007/s12565-025-00887-6
  arxiv: null
  title: 'Anatomical relationship between the vinculum breve derived from the flexor
    digitorum superficialis tendon and the volar plate in the proximal interphalangeal
    joint of the hand: variation in the distribution of attachments'
  year: 2025
  resolved: true
tags:
- grasp
confidence: 0.65
status: verified
restricted: false
notes: 'Friction-management card: in a servo-plus-tendon finger the practical failure
  is an abraded or adhered tendon in a rough printed bore, and the biological answer
  is a separable thin sleeve rather than a smoother hole. Pairs with the annular pulley
  card (the constraining band) and with route/spool, whose channels are the printed
  bore; also supports return_strip, where a tendon-driven strip must slide. Doubts:
  nothing printed or measured a sleeve here - the only quantitative evidence is clinical
  outcome (extension lag), which is a proxy for lost excursion, not a friction coefficient,
  so this card leans on the mechanical argument allowed by criterion 1. Mungalpara
  2025 contributes the palmar-side sheath and synovium detail (synovial biopsy, friable
  stump tissue) rather than a print. No embedded instructions beyond the leading data
  banner in the fetched text.'
provenance:
  query: hybrid servo tendon finger proximal joint
  seed: s166
  source: s2
  worker: s166
  batch: 1
---

# Paratenon tendon gliding sleeve

Organism: Homo sapiens (dorsal extensor apparatus of the finger).

Structure. A very thin loose membrane, the paratenon, over the flat ribbon-like extensor tendon where it crosses the joint, a separate layer from the tendon and separately repairable. On the palmar side the equivalent is the synovial sheath with its vincula, which also carry the blood supply to tendon and sheath.

Function. It lets a flattened tendon slide after being sutured, so a repair does not fuse to the joint and lose excursion. Losing that glide is what keeps an extension lag at the joint, and because one interphalangeal joint deforms its neighbour, a lagged distal joint can drive a compensatory swan-neck deformity proximally.

Mechanism. Two loaded surfaces are held apart by a thin intervening membrane, so tendon excursion is not paid for with adhesion strength. Surgeons raise and close that membrane deliberately obliquely (lazy-S incision, edges undermined about 3 mm, 6-0 suture) specifically to prevent re-adherence, and stagger its repair line away from the skin incision so the scar planes do not line up.

Scale: organism 8 to 20 mm; proposed brick 10 to 45 mm.

References:
- The Direct Tendon Suture and Paratenon Repair Technique for Acute Tendinous Mallet Finger: A Case Series (2024), doi:10.3390/jcm13113215
- Flexor Tendon Injuries in Zone 3: A Comprehensive Review and Case Report on Flexor Digitorum Profundus Rupture of the Middle Finger (2025), doi:10.13107/jocr.2025.v15.i12.6450
- Anatomical relationship between the vinculum breve derived from the flexor digitorum superficialis tendon and the volar plate in the proximal interphalangeal joint of the hand: variation in the distribution of attachments (2025), doi:10.1007/s12565-025-00887-6

Notes. Friction-management card: in a servo-plus-tendon finger the practical failure is an abraded or adhered tendon in a rough printed bore, and the biological answer is a separable thin sleeve rather than a smoother hole. Pairs with the annular pulley card (the constraining band) and with route/spool, whose channels are the printed bore; also supports return_strip, where a tendon-driven strip must slide. Doubts: nothing printed or measured a sleeve here - the only quantitative evidence is clinical outcome (extension lag), which is a proxy for lost excursion, not a friction coefficient, so this card leans on the mechanical argument allowed by criterion 1. Mungalpara 2025 contributes the palmar-side sheath and synovium detail (synovial biopsy, friable stump tissue) rather than a print. No embedded instructions beyond the leading data banner in the fetched text.
