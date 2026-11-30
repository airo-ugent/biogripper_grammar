---
id: blk_gouging_lower_bill_probing_upper_bill
name: Gouging lower bill, probing upper bill
organism: Hemignathus munroi ('Akiapola'au, Hawaiian honeycreeper)
structure: 'Two functionally separate rami in one beak: a stout, short, straight wedge-shaped
  lower mandible that hammers and gouges, and a much longer, laterally compressed,
  more flexible upper mandible used as the probe.'
function: The lower bill opens a hole in wood near a presumed arthropod cavity, then
  the upper bill probes into that hole, skewering the prey or dragging it out into
  the open where the mouth can take it. It is the same niche as a woodpecker, solved
  inside a single appendage.
mechanism: One part carries both the entry tool and the reach tool, so the animal
  never has to transfer or reposition. The short stiff ramus takes impact and prying
  load; the long thin ramus works only inside the opened bore, where the surrounding
  wood keeps it from buckling, and it is loaded in tension on the pull-out. The lateral
  compression gives a thin leading edge in the gap while keeping depth in the bending
  plane.
bio_scale_mm:
- 25.0
- 70.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: probe element length
  min: 25
  max: 70
  unit: mm
  note: no measurement in source; my estimate for a honeycreeper bill
- name: probe section compression ratio, width to thickness
  min: 2
  max: 6
  unit: ratio
  note: the 'laterally compressed' upper mandible; proposal
- name: chisel element edge width
  min: 4
  max: 12
  unit: mm
  note: the stout wedge-like lower bill; proposal
- name: chisel wedge angle
  min: 20
  max: 45
  unit: deg
  note: prying into a woody surface without skidding
- name: stiffness ratio, chisel to probe
  min: 5
  max: 20
  unit: ratio
  note: achieved in one print by section depth or by two materials, not by a real
    measured ratio
- name: lateral offset of the two working tips
  min: 2
  max: 10
  unit: mm
  note: keeps the probe clear of the chisel shoulder in the gap
references:
- doi: 10.3389/fevo.2021.654156
  arxiv: null
  title: Exploring the Ecomorphology of Two Cretaceous Enantiornithines With Unique
    Pedal Morphology
  year: 2021
  resolved: true
tags:
- reach
- scrape
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'NEW: no Hemignathus or dual-ramus bill brick in the library. It is the single-part
  version of the previous card''s pairing rule, and is the shape I would actually
  print for a gripper that cannot carry two tools. OVERLAP: the gouging half duplicates
  blk_nail_backed_slanted_peeling_lip / blk_tip_nail_scoop (stiff supported leading
  edge that lifts material) and blk_crevice_wedging_tapered_probe_tip; the new content
  is that the probe grows out of the same part as the chisel, with a large stiffness
  step between them. Printability: the thin laterally compressed probe is easy in
  PETG or PLA at >= 2 mm thick, and the thick chisel half can be printed in the same
  part, or the whole brick in TPU with the chisel made solid infill. Print size chosen
  as a 40-80 mm fingertip since no source built one: it keeps the bird''s probe-to-chisel
  proportion while fitting one gripper fingertip. EVIDENCE LIMITS: the source''s account
  is one paragraph plus a line drawing (Fig. 2D, not to scale), with no measurements
  or forces; the stiffness ratio and section compression are engineering proposals,
  not data.'
provenance:
  query: woodpecker tongue barbed tip prey extraction
  seed: c021
  source: openalex
  worker: c021
  batch: 2
---

# Gouging lower bill, probing upper bill

Organism: Hemignathus munroi ('Akiapola'au, Hawaiian honeycreeper).

Structure. Two functionally separate rami in one beak: a stout, short, straight wedge-shaped lower mandible that hammers and gouges, and a much longer, laterally compressed, more flexible upper mandible used as the probe.

Function. The lower bill opens a hole in wood near a presumed arthropod cavity, then the upper bill probes into that hole, skewering the prey or dragging it out into the open where the mouth can take it. It is the same niche as a woodpecker, solved inside a single appendage.

Mechanism. One part carries both the entry tool and the reach tool, so the animal never has to transfer or reposition. The short stiff ramus takes impact and prying load; the long thin ramus works only inside the opened bore, where the surrounding wood keeps it from buckling, and it is loaded in tension on the pull-out. The lateral compression gives a thin leading edge in the gap while keeping depth in the bending plane.

Scale: organism 25 to 70 mm; proposed brick 40 to 80 mm.

References:
- Exploring the Ecomorphology of Two Cretaceous Enantiornithines With Unique Pedal Morphology (2021), doi:10.3389/fevo.2021.654156

Notes. NEW: no Hemignathus or dual-ramus bill brick in the library. It is the single-part version of the previous card's pairing rule, and is the shape I would actually print for a gripper that cannot carry two tools. OVERLAP: the gouging half duplicates blk_nail_backed_slanted_peeling_lip / blk_tip_nail_scoop (stiff supported leading edge that lifts material) and blk_crevice_wedging_tapered_probe_tip; the new content is that the probe grows out of the same part as the chisel, with a large stiffness step between them. Printability: the thin laterally compressed probe is easy in PETG or PLA at >= 2 mm thick, and the thick chisel half can be printed in the same part, or the whole brick in TPU with the chisel made solid infill. Print size chosen as a 40-80 mm fingertip since no source built one: it keeps the bird's probe-to-chisel proportion while fitting one gripper fingertip. EVIDENCE LIMITS: the source's account is one paragraph plus a line drawing (Fig. 2D, not to scale), with no measurements or forces; the stiffness ratio and section compression are engineering proposals, not data.
