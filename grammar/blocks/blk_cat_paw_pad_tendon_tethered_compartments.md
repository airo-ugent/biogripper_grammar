---
id: blk_cat_paw_pad_tendon_tethered_compartments
name: Cat paw pad tendon-tethered compartments
organism: Felis catus (domestic cat) and Neofelis nebulosa (clouded leopard)
structure: 'Digital, metacarpal and metatarsal pads: a cornified stratified squamous
  epidermis over a supple subepidermal fat deposit that is partitioned by collagen
  fibres and extensively anchored to the underlying muscle tendon sheaths. Branching
  suspensory ligaments tie the pad to those tendons: in the pes the metatarsal pad
  ligament rises from the deep flexor tendon and sends 3-4 small branches through
  the dermal fat to the pad epidermis, while in the cat manus four equal superficial
  flexor tendons form the manica flexoria, from which the ligament reaches the subcutis
  and epidermis.'
function: Gives a soft, thick, high-friction contact surface that moulds to bark and
  other irregular substrates during climbing, and lets the pad contract to conform
  to whatever it is pressed against.
mechanism: 'Each flexor tendon pulls on the septa that subdivide the pad fat, so the
  pad is pre-tensioned through its own subcutis: when the tendon loads, the septal
  network tightens and the pad contracts and conforms to the substrate rather than
  simply squashing outward. Because the fat is sealed inside individual compartments
  it cannot flow away from the contact zone, so local thickness and grip survive high
  local pressure. Stiffness therefore rises with tendon tension and is highest where
  the pad is loaded, from one passive structure.'
bio_scale_mm:
- 10.0
- 45.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: suspensory ligament branches into pad
  min: 3
  max: 4
  unit: count
  note: source-reported for the pes metatarsal pad suspensory ligament (cat and clouded
    leopard)
- name: pad footprint (printed fingertip patch)
  min: 20
  max: 45
  unit: mm
  note: proposed; matches an existing tip brick on the gripper
- name: pad core thickness
  min: 3
  max: 10
  unit: mm
  note: design range; source reports no absolute dimensions
- name: septal compartment size
  min: 1
  max: 6
  unit: mm
  note: design range imitating the fat compartments; source gives no measurement
- name: septal wall thickness
  min: 0.4
  max: 1.6
  unit: mm
  note: FDM-resolvable; sets how much the walls pre-tension the core
- name: tendon anchor spacing along pad
  min: 3
  max: 12
  unit: mm
  note: design range; governs which region conforms first
- name: anchor depth below contact face
  min: 1
  max: 8
  unit: mm
  note: ligaments attach near the epidermis in biology; shallow anchors bulge the
    face
- name: outer skin thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: the cornified epidermis analogue; constrains the core laterally
references:
- doi: 10.1002/ar.20930
  arxiv: null
  title: Comparative Analysis of Paw Pad Structure in the Clouded Leopard (Neofelis
    nebulosa) and Domestic Cat (Felis catus)
  year: 2009
  resolved: true
tags:
- conform
- grasp
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: partial with blk_beaded_string / jamming_string (tension-triggered
  stiffening) and with the pad_plain and pad_pocket tips; differs because conforming
  and stiffening come from a sealed compartmentalised core tied to a tendon, not from
  layer or particle jamming, and because the same tendon that grips also reshapes
  the pad. bio_scale_mm [10,45] is my estimate for a digital pad up to the whole pad
  complex - the abstract reports anatomy and the 3-4 ligament branches but no dimensions;
  only the branch count is source-reported. print_scale_mm 20-45 mm chosen so the
  part swaps onto an existing tip interface. No printed version in this seed''s hits,
  so both evidence lists are empty; the mechanical argument for printability is a
  monolithic TPU pad with internal walls printed as one piece. Highest-value card
  of the seed for the conforming-pads class.'
provenance:
  query: cat paw pad mechanics
  seed: s054
  source: crossref
  worker: s054
  batch: 1
---

# Cat paw pad tendon-tethered compartments

Organism: Felis catus (domestic cat) and Neofelis nebulosa (clouded leopard).

Structure. Digital, metacarpal and metatarsal pads: a cornified stratified squamous epidermis over a supple subepidermal fat deposit that is partitioned by collagen fibres and extensively anchored to the underlying muscle tendon sheaths. Branching suspensory ligaments tie the pad to those tendons: in the pes the metatarsal pad ligament rises from the deep flexor tendon and sends 3-4 small branches through the dermal fat to the pad epidermis, while in the cat manus four equal superficial flexor tendons form the manica flexoria, from which the ligament reaches the subcutis and epidermis.

Function. Gives a soft, thick, high-friction contact surface that moulds to bark and other irregular substrates during climbing, and lets the pad contract to conform to whatever it is pressed against.

Mechanism. Each flexor tendon pulls on the septa that subdivide the pad fat, so the pad is pre-tensioned through its own subcutis: when the tendon loads, the septal network tightens and the pad contracts and conforms to the substrate rather than simply squashing outward. Because the fat is sealed inside individual compartments it cannot flow away from the contact zone, so local thickness and grip survive high local pressure. Stiffness therefore rises with tendon tension and is highest where the pad is loaded, from one passive structure.

Scale: organism 10 to 45 mm; proposed brick 20 to 45 mm.

References:
- Comparative Analysis of Paw Pad Structure in the Clouded Leopard (Neofelis nebulosa) and Domestic Cat (Felis catus) (2009), doi:10.1002/ar.20930

Notes. Overlap: partial with blk_beaded_string / jamming_string (tension-triggered stiffening) and with the pad_plain and pad_pocket tips; differs because conforming and stiffening come from a sealed compartmentalised core tied to a tendon, not from layer or particle jamming, and because the same tendon that grips also reshapes the pad. bio_scale_mm [10,45] is my estimate for a digital pad up to the whole pad complex - the abstract reports anatomy and the 3-4 ligament branches but no dimensions; only the branch count is source-reported. print_scale_mm 20-45 mm chosen so the part swaps onto an existing tip interface. No printed version in this seed's hits, so both evidence lists are empty; the mechanical argument for printability is a monolithic TPU pad with internal walls printed as one piece. Highest-value card of the seed for the conforming-pads class.
