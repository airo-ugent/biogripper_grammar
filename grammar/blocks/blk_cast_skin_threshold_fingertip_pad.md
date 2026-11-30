---
id: blk_cast_skin_threshold_fingertip_pad
name: Cast-skin threshold fingertip pad
organism: 'Mammalia glabrous fingertip pad (human/primate pad: compliant skin over
  embedded receptors)'
structure: A thin-film force-sensing resistor bedded on a rigid printed backplate
  and covered by a moulded silicone skin that continues over the fingertip, with 0.2
  mm copper sensor wires led out through PTFE tubing inside the finger.
function: Tells the hand when the tip is loaded, on all five fingertips. Because the
  soft covering damps the load differently depending on where the tip is indented,
  the ORCA design reads contact present or absent rather than a force magnitude.
mechanism: Load spreads laterally through the elastomer layer before it reaches the
  sensing element, and the irregular compliant surface means the signal cannot be
  converted to a force without also knowing the indentation locus, so the sensor is
  used as a switch in a voltage divider. The rigid backplate keeps the sensitive element
  out of the contact path and gives the skin a defined thickness.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 12.0
- 24.0
fdm_evidence:
- ORCA fingertip tactile backplate carrying the force-sensing resistor, FDM-printed
  PLA, Christoph 2025
other_print_evidence:
- Silicone-moulded skin cast over the ORCA fingertips and palm, elastomeric casting
  rather than filament, Christoph 2025
actuation:
- passive
parameters:
- name: sensing fingertips per hand
  min: 5
  max: 5
  unit: count
  note: one element per tip, binary output
- name: sensor wire diameter
  min: 0.2
  max: 0.2
  unit: mm
  note: copper, routed through internal PTFE tubing in finger and palm
- name: divider supply voltage
  min: 5
  max: 5
  unit: V
  note: analogue read on an Arduino Nano Every
- name: skin layer thickness
  min: null
  max: null
  unit: mm
  note: not stated in the source; propose a 1-3 mm moulded or cast skin, since the
    paper shows that a thicker soft skin costs you the force magnitude and leaves
    only contact detection
references:
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
confidence: 0.8
status: parked
restricted: false
notes: 'Overlap: the pad_pocket brick in the library already holds a Hall taxel in
  a printed pocket, and blk_sensorised_soft_fingertip_dome, blk_shear_reading_elastomeric_skin_pad
  and blk_modulus_graded_fingertip_skin_stack cover soft sensorised tips; this card
  adds the one explicitly FDM-documented instance in the seed (PLA backplate plus
  silicone cast skin) and the design warning that a thick compliant skin forces a
  binary reading. That warning matters for this gripper''s wiping and scraping jobs,
  where shear, not normal contact, is the useful signal, so a printable template should
  offer a thin or shear-reading skin variant. The silicone skin itself is a casting,
  not a print, so it belongs in other_print_evidence. bio_scale_mm and print_scale_mm
  are inferred from human fingertip size, not reported by the source.'
provenance:
  query: ORCA hand tendon
  seed: v004
  source: arxiv
  worker: v004
  batch: 2
---

# Cast-skin threshold fingertip pad

Organism: Mammalia glabrous fingertip pad (human/primate pad: compliant skin over embedded receptors).

Structure. A thin-film force-sensing resistor bedded on a rigid printed backplate and covered by a moulded silicone skin that continues over the fingertip, with 0.2 mm copper sensor wires led out through PTFE tubing inside the finger.

Function. Tells the hand when the tip is loaded, on all five fingertips. Because the soft covering damps the load differently depending on where the tip is indented, the ORCA design reads contact present or absent rather than a force magnitude.

Mechanism. Load spreads laterally through the elastomer layer before it reaches the sensing element, and the irregular compliant surface means the signal cannot be converted to a force without also knowing the indentation locus, so the sensor is used as a switch in a voltage divider. The rigid backplate keeps the sensitive element out of the contact path and gives the skin a defined thickness.

Scale: organism 10 to 20 mm; proposed brick 12 to 24 mm.

FDM evidence:
- ORCA fingertip tactile backplate carrying the force-sensing resistor, FDM-printed PLA, Christoph 2025

Other print evidence (not FDM):
- Silicone-moulded skin cast over the ORCA fingertips and palm, elastomeric casting rather than filament, Christoph 2025

References:
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259

Notes. Overlap: the pad_pocket brick in the library already holds a Hall taxel in a printed pocket, and blk_sensorised_soft_fingertip_dome, blk_shear_reading_elastomeric_skin_pad and blk_modulus_graded_fingertip_skin_stack cover soft sensorised tips; this card adds the one explicitly FDM-documented instance in the seed (PLA backplate plus silicone cast skin) and the design warning that a thick compliant skin forces a binary reading. That warning matters for this gripper's wiping and scraping jobs, where shear, not normal contact, is the useful signal, so a printable template should offer a thin or shear-reading skin variant. The silicone skin itself is a casting, not a print, so it belongs in other_print_evidence. bio_scale_mm and print_scale_mm are inferred from human fingertip size, not reported by the source.
