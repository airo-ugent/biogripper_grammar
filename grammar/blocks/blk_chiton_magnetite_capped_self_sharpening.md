---
id: blk_chiton_magnetite_capped_self_sharpening
name: Chiton magnetite-capped self-sharpening tooth
organism: Acanthopleura hirtosa (Australian chiton, Polyplacophora)
structure: 'One curved tooth that is not one material: biogenic magnetite caps the
  cusp, a calcium apatite core fills the interior, and ferrihydrite and goethite sit
  as bands between and around the magnetite, with a thin iron-oxyhydroxide layer on
  the outer posterior face. Mature teeth are reported to have material properties
  equivalent to the hardest structural ceramics.'
function: It cuts and abrades rock-scoured food without dulling or shattering, giving
  the animal an edge that stays sharp through a lifetime of rasping. The load-bearing
  part of the tooth is protected where contact pressure is highest while the rest
  of the tooth stays cheaper to build.
mechanism: Hardness is graded into a single part instead of bonded on, so the wear-facing
  cusp carries the stiff phase and the core carries a tougher, less hard one. The
  source names the teeth self-sharpening and attributes abrasion and load resistance
  to the mineral cap, which fits the two zones wearing at different rates so the edge
  re-forms as the core recedes behind the cap - that differential-wear step is my
  inference, the paper does not measure wear. Because the hard phase is deposited
  inside an organic framework rather than grown as a solid ceramic, cracks meeting
  the softer interior are blunted, which is how a brittle cap survives impact loads.
bio_scale_mm:
- 0.04
- 0.15
print_scale_mm:
- 6.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: mineral zones per tooth
  min: 2
  max: 3
  unit: count
  note: source reports magnetite, goethite and calcium apatite in mature teeth, with
    an apatite core
- name: hard-cap fraction of section
  min: 0.1
  max: 0.5
  unit: fraction
  note: cap covers the cusp; no area fraction reported, proposed
- name: wear-face skin thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: printed hard shell or insert wall; source calls its posterior layer thin without
    a number
- name: tip radius
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed; images are 300 nm resolution and give no radius
- name: blade element width
  min: 6
  max: 25
  unit: mm
  note: proposal for one scraper tip element
- name: core recession per job
  min: 0.1
  max: 1.0
  unit: mm
  note: differential wear needed for self-sharpening; unmeasured in any source here
references:
- doi: null
  arxiv: '1902.09637'
  title: Quantum magnetic imaging of iron biomineralisation in teeth of the chiton
    Acanthopleura hirtosa
  year: 2019
  resolved: true
tags:
- scrape
- clean
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: no existing brick covers a graded or two-zone hardness tip; nearest
  relatives are the stiffness-switching class (variation of hardness within one part)
  and pad_plain/pad_bristle as the substrate this tip would mount on. SIBLING SEEDS:
  s067/s068 limpet radula work is the classic hematite/goethite cap case and probably
  the better reference for this brick. PROVENANCE CAUTION: this is a microscopy methods
  paper; the hardness, abrasion-resistance and self-sharpening claims are quoted with
  citations to earlier work (their ref 4 and 8), not measured here, and no modulus,
  hardness number or force appears anywhere in the fetched text. SCALES: bio range
  read off the whole-tooth figure panels against 20 and 40 um bars; the paper states
  no tooth dimension. print_scale_mm is my proposal for a replaceable scraper blade
  tip, sized so a 2-zone tip survives a bolt-on to a fingertip. PRINTABILITY ARGUMENT
  (criterion 1): a continuous modulus gradient is not an FDM outcome, so the card
  is written as the two-zone version, which prints - a PETG or PLA wear insert snapped,
  dovetailed or glued into a TPU 95A body, or a single TPU part with a much denser
  infill skin at the edge; both need only 5-25 mm parts. DOUBT: without measured wear
  rates the self-sharpening claim cannot be verified in a coupon test, so the template
  should be scored by edge-retention after N strokes rather than by initial sharpness.'
provenance:
  query: radula
  seed: s069
  source: arxiv
  worker: s069
  batch: 1
---

# Chiton magnetite-capped self-sharpening tooth

Organism: Acanthopleura hirtosa (Australian chiton, Polyplacophora).

Structure. One curved tooth that is not one material: biogenic magnetite caps the cusp, a calcium apatite core fills the interior, and ferrihydrite and goethite sit as bands between and around the magnetite, with a thin iron-oxyhydroxide layer on the outer posterior face. Mature teeth are reported to have material properties equivalent to the hardest structural ceramics.

Function. It cuts and abrades rock-scoured food without dulling or shattering, giving the animal an edge that stays sharp through a lifetime of rasping. The load-bearing part of the tooth is protected where contact pressure is highest while the rest of the tooth stays cheaper to build.

Mechanism. Hardness is graded into a single part instead of bonded on, so the wear-facing cusp carries the stiff phase and the core carries a tougher, less hard one. The source names the teeth self-sharpening and attributes abrasion and load resistance to the mineral cap, which fits the two zones wearing at different rates so the edge re-forms as the core recedes behind the cap - that differential-wear step is my inference, the paper does not measure wear. Because the hard phase is deposited inside an organic framework rather than grown as a solid ceramic, cracks meeting the softer interior are blunted, which is how a brittle cap survives impact loads.

Scale: organism 0.04 to 0.15 mm; proposed brick 6 to 25 mm.

References:
- Quantum magnetic imaging of iron biomineralisation in teeth of the chiton Acanthopleura hirtosa (2019), arXiv:1902.09637

Notes. OVERLAP: no existing brick covers a graded or two-zone hardness tip; nearest relatives are the stiffness-switching class (variation of hardness within one part) and pad_plain/pad_bristle as the substrate this tip would mount on. SIBLING SEEDS: s067/s068 limpet radula work is the classic hematite/goethite cap case and probably the better reference for this brick. PROVENANCE CAUTION: this is a microscopy methods paper; the hardness, abrasion-resistance and self-sharpening claims are quoted with citations to earlier work (their ref 4 and 8), not measured here, and no modulus, hardness number or force appears anywhere in the fetched text. SCALES: bio range read off the whole-tooth figure panels against 20 and 40 um bars; the paper states no tooth dimension. print_scale_mm is my proposal for a replaceable scraper blade tip, sized so a 2-zone tip survives a bolt-on to a fingertip. PRINTABILITY ARGUMENT (criterion 1): a continuous modulus gradient is not an FDM outcome, so the card is written as the two-zone version, which prints - a PETG or PLA wear insert snapped, dovetailed or glued into a TPU 95A body, or a single TPU part with a much denser infill skin at the edge; both need only 5-25 mm parts. DOUBT: without measured wear rates the self-sharpening claim cannot be verified in a coupon test, so the template should be scored by edge-retention after N strokes rather than by initial sharpness.
