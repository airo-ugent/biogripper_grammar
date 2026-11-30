---
id: blk_fungal_sporangiola_hook_chain
name: Fungal sporangiola hook chain
organism: Unguispora grylli (amphibious kickxellalean fungus), claw-bearing sporangiola
  in the cricket proventriculus
structure: The sporangiola (a spore-body unit) carries claw-like appendages. After
  the host ingests them, the upper half of the sporangiola disappears in the gut and
  the claws are transformed into bottle-opener-like hooks arranged vertically in chains
  with hollowed-out centres, the chains carrying denticles along the hook edges.
function: It anchors the fungus to the inner surface of the foregut (proventriculus)
  of Gryllidae crickets, so it is not swept on into the hindgut or passed out with
  faeces. The same structures act as attachment devices in the free-living saprophytic
  phase.
mechanism: 'Fine hairs on the gut lining are pushed through the open ring of a hook
  and jam in the gaps between the denticles, so the fibre is captured by entanglement
  rather than by point penetration. Pull along the chain tightens the entanglement
  because the fibre must pass the denticles to escape, so the anchor is directional:
  free one way, locked the other. Chaining many open hooks in series over one fibre
  gives cumulative holding with no muscle and no adhesive involved.'
bio_scale_mm:
- 0.005
- 0.05
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: ring_inner_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: hollow centre a fibre is pushed through; scaled up by ~1000 from the biological
    hook, no size reported
- name: entry_slot_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: the bottle-opener throat; narrower than ring_inner so the fibre must stretch
    to enter and springs back to trap it
- name: denticle_gap_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: spacing of the denticles the fibre sticks between; unreported
- name: hook_pitch_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: vertical spacing along the chain
- name: chain_length_mm
  min: 20.0
  max: 60.0
  unit: mm
  note: printable strip; more hooks in series should raise pull-out force, which is
    the measurement to make
- name: wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed ring wall for TPU so the throat can open under a loop and close again
references:
- doi: 10.47371/mycosci.2025.01.001
  arxiv: null
  title: Unguispora grylli, a new species of amphibious fungi associated with crickets
    (Gryllidae), transforms attachment structures of sporangiola in the host gut.
  year: 2025
  resolved: true
tags:
- capture
- lock
- brush
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'The fetched text_file for this hit is a J-STAGE landing page: abstract, author
  block and citation furniture only, no size or force measurements, so every number
  above is a proposal and bio_scale_mm [0.005, 0.05] is my estimate of sporangiola
  scale (microscopic, cellular) rather than a reported figure. Host hairs are described
  only as ''fine hairs''. Value for the class: the open-ring / bottle-opener geometry
  is the shape that actually snags a terry-cloth LOOP (a loop must be distorted through
  a throat, not pierced), which point hooks do poorly, and it is purely passive, so
  it is cheap to test as a 25-60 mm TPU strip in peel and pull-out. Overlap: pad_microspine
  (independently sprung hook cassette, squirrel claw asperity hook lock) - the difference
  is an escaping-direction-dependent trap formed by a chain of open rings with denticles,
  which no library brick has; pad_bristle only shares the array idea. No print evidence
  in the source. Confidence 0.5: geometry prints in TPU with supports, but the holding
  mechanism relies on the throat springing closed, untested at FDM resolution.'
provenance:
  query: mite claw attachment host hair
  seed: h014
  source: s2
  worker: h014
  batch: 4
---

# Fungal sporangiola hook chain

Organism: Unguispora grylli (amphibious kickxellalean fungus), claw-bearing sporangiola in the cricket proventriculus.

Structure. The sporangiola (a spore-body unit) carries claw-like appendages. After the host ingests them, the upper half of the sporangiola disappears in the gut and the claws are transformed into bottle-opener-like hooks arranged vertically in chains with hollowed-out centres, the chains carrying denticles along the hook edges.

Function. It anchors the fungus to the inner surface of the foregut (proventriculus) of Gryllidae crickets, so it is not swept on into the hindgut or passed out with faeces. The same structures act as attachment devices in the free-living saprophytic phase.

Mechanism. Fine hairs on the gut lining are pushed through the open ring of a hook and jam in the gaps between the denticles, so the fibre is captured by entanglement rather than by point penetration. Pull along the chain tightens the entanglement because the fibre must pass the denticles to escape, so the anchor is directional: free one way, locked the other. Chaining many open hooks in series over one fibre gives cumulative holding with no muscle and no adhesive involved.

Scale: organism 0.005 to 0.05 mm; proposed brick 25 to 60 mm.

References:
- Unguispora grylli, a new species of amphibious fungi associated with crickets (Gryllidae), transforms attachment structures of sporangiola in the host gut. (2025), doi:10.47371/mycosci.2025.01.001

Notes. The fetched text_file for this hit is a J-STAGE landing page: abstract, author block and citation furniture only, no size or force measurements, so every number above is a proposal and bio_scale_mm [0.005, 0.05] is my estimate of sporangiola scale (microscopic, cellular) rather than a reported figure. Host hairs are described only as 'fine hairs'. Value for the class: the open-ring / bottle-opener geometry is the shape that actually snags a terry-cloth LOOP (a loop must be distorted through a throat, not pierced), which point hooks do poorly, and it is purely passive, so it is cheap to test as a 25-60 mm TPU strip in peel and pull-out. Overlap: pad_microspine (independently sprung hook cassette, squirrel claw asperity hook lock) - the difference is an escaping-direction-dependent trap formed by a chain of open rings with denticles, which no library brick has; pad_bristle only shares the array idea. No print evidence in the source. Confidence 0.5: geometry prints in TPU with supports, but the holding mechanism relies on the throat springing closed, untested at FDM resolution.
