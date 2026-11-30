---
id: blk_dragonfly_nodus_one_way_vein_hinge
name: Dragonfly nodus one-way vein hinge
organism: 'Odonata: Epiprocta (dragonflies, Libellulidae as the family in this hit
  set), Zygoptera damselflies as the comparator'
structure: 'A vein-joint low on the leading edge where the longitudinal veins meet:
  the cuticle is soft (resilin-filled) on one face of the joint only, dorsally or
  ventrally, while the opposite face and the adjoining vein walls stay hard. Dragonfly
  joints are single-sided, damselfly joints double-sided (resilin on both faces).'
function: It lets the small anterior cell area twist against the rest of the wing
  on each stroke and springs back afterwards, so the wing deforms asymmetrically between
  down- and upstroke without breaking the load path of the vein network.
mechanism: 'Putting the soft phase on one face moves the neutral surface off-centre,
  so rotation toward the soft face has low rotational stiffness and rotation toward
  the hard face is much stiffer: the joint is a one-way hinge. Donoughe''s mechanical
  tests on intact wings show joints with more resilin have lower rotational stiffness
  and deform more under the same load, so soft-phase content is the stiffness dial
  and sidedness is the asymmetry dial.'
bio_scale_mm:
- 0.3
- 2.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Open-nodus, closed-nodus and rigid vein-structure wing models fabricated for wind-tunnel
  visualisation, process unstated in the abstract - Zhang 2018
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: soft-face sidedness
  min: null
  max: null
  unit: state
  note: single-sided (dragonfly, one-way) vs double-sided (damselfly, symmetric);
    template switch, from Donoughe 2011
- name: soft layer fraction of joint depth
  min: 0.1
  max: 0.4
  unit: fraction
  note: proposed; source gives the trend (more resilin = softer) not a number
- name: hinge web thickness
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed print value, TPU web
- name: knuckle diameter
  min: 6
  max: 20
  unit: mm
  note: proposed; hard phase in PETG or PLA over the same web
- name: segment length
  min: 12
  max: 45
  unit: mm
  note: proposed link length for a segment brick
- name: easy flex direction
  min: null
  max: null
  unit: sign
  note: which face carries the soft insert sets the yield direction of the printed
    hinge
- name: soft phase hardness
  min: 60
  max: 95
  unit: Shore A
  note: proposed TPU range standing in for resilin
- name: nodus joints per finger
  min: 1
  max: 4
  unit: count
  note: proposed; a chain of one-way hinges curls one way and locks the other
references:
- doi: 10.1002/jmor.10992
  arxiv: null
  title: Resilin in dragonfly and damselfly wings and its implications for wing flexibility
  year: 2011
  resolved: true
- doi: 10.1038/s41598-018-24237-x
  arxiv: null
  title: Deformation behavior of dragonfly-inspired nodus structured wing in gliding
    flight through experimental visualization approach
  year: 2018
  resolved: true
tags:
- conform
- wipe
- scrape
- brush
confidence: 0.8
status: parked
restricted: false
notes: 'Overlap: blk_resilin_biased_one_way_vein_hinge (Dermaptera hindwing veins)
  is the same principle in another taxon; this card adds the comparative Odonata evidence
  and the two independent design knobs from Donoughe 2011 (sidedness sets asymmetry,
  soft-phase amount sets rotational stiffness), plus a print-in-place two-material
  realisation. Also adjacent to blk_insect_dicondylic_two_axis_hinge, blk_ladybird_resilin_wing_fold_hinge
  and blk_arthropod_arthrodial_membrane_hinge. bio_scale_mm is NOT reported by the
  sources I could read (abstracts only, no full text): 0.3-2.0 mm is my inference
  for the nodus joint region on a dragonfly wing of tens of mm span, so the curator
  should re-check it against the Rajabi figures. print_scale_mm chosen as a finger-link
  hinge in the library''s 5-150 mm brick window. FDM evidence deliberately empty:
  Zhang 2018 says ''fabricated'' without naming a process, so nothing here qualifies
  as fused-filament evidence. Title-only Crossref hits I did not list as references
  because no abstract was in the tool result, worth fetching: 10.1016/j.actbio.2017.07.034
  (dragonfly wing nodus as a one-way hinge causing asymmetric wing deformation, 67
  cited-by - the primary source for this card''s function), 10.1016/j.asd.2018.01.003
  (nodus micro-morphology across four Libellulidae species), 10.5162/eurosensors2025/w7.2.4
  (FEA of nodus-driven flexibility for MAV).'
provenance:
  query: dragonfly wing nodus flexibility
  seed: b013
  source: crossref
  worker: b013
  batch: 3
---

# Dragonfly nodus one-way vein hinge

Organism: Odonata: Epiprocta (dragonflies, Libellulidae as the family in this hit set), Zygoptera damselflies as the comparator.

Structure. A vein-joint low on the leading edge where the longitudinal veins meet: the cuticle is soft (resilin-filled) on one face of the joint only, dorsally or ventrally, while the opposite face and the adjoining vein walls stay hard. Dragonfly joints are single-sided, damselfly joints double-sided (resilin on both faces).

Function. It lets the small anterior cell area twist against the rest of the wing on each stroke and springs back afterwards, so the wing deforms asymmetrically between down- and upstroke without breaking the load path of the vein network.

Mechanism. Putting the soft phase on one face moves the neutral surface off-centre, so rotation toward the soft face has low rotational stiffness and rotation toward the hard face is much stiffer: the joint is a one-way hinge. Donoughe's mechanical tests on intact wings show joints with more resilin have lower rotational stiffness and deform more under the same load, so soft-phase content is the stiffness dial and sidedness is the asymmetry dial.

Scale: organism 0.3 to 2 mm; proposed brick 12 to 45 mm.

Other print evidence (not FDM):
- Open-nodus, closed-nodus and rigid vein-structure wing models fabricated for wind-tunnel visualisation, process unstated in the abstract - Zhang 2018

References:
- Resilin in dragonfly and damselfly wings and its implications for wing flexibility (2011), doi:10.1002/jmor.10992
- Deformation behavior of dragonfly-inspired nodus structured wing in gliding flight through experimental visualization approach (2018), doi:10.1038/s41598-018-24237-x

Notes. Overlap: blk_resilin_biased_one_way_vein_hinge (Dermaptera hindwing veins) is the same principle in another taxon; this card adds the comparative Odonata evidence and the two independent design knobs from Donoughe 2011 (sidedness sets asymmetry, soft-phase amount sets rotational stiffness), plus a print-in-place two-material realisation. Also adjacent to blk_insect_dicondylic_two_axis_hinge, blk_ladybird_resilin_wing_fold_hinge and blk_arthropod_arthrodial_membrane_hinge. bio_scale_mm is NOT reported by the sources I could read (abstracts only, no full text): 0.3-2.0 mm is my inference for the nodus joint region on a dragonfly wing of tens of mm span, so the curator should re-check it against the Rajabi figures. print_scale_mm chosen as a finger-link hinge in the library's 5-150 mm brick window. FDM evidence deliberately empty: Zhang 2018 says 'fabricated' without naming a process, so nothing here qualifies as fused-filament evidence. Title-only Crossref hits I did not list as references because no abstract was in the tool result, worth fetching: 10.1016/j.actbio.2017.07.034 (dragonfly wing nodus as a one-way hinge causing asymmetric wing deformation, 67 cited-by - the primary source for this card's function), 10.1016/j.asd.2018.01.003 (nodus micro-morphology across four Libellulidae species), 10.5162/eurosensors2025/w7.2.4 (FEA of nodus-driven flexibility for MAV).
