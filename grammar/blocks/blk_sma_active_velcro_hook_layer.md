---
id: blk_sma_active_velcro_hook_layer
name: SMA active Velcro hook layer
organism: none (shape-memory-alloy active hook-and-loop fastening layer; the paper's
  biological model is 'micro active hooks found in some species of plants and animals'
  with no taxon named)
structure: A thin layer whose hooks are made from shape memory alloy wire rather than
  moulded polymer, mounted as a fastening skin over a compliant supported layer, with
  a thermoelectric element driving current through the wires.
function: 'Attaches a wearable or soft-robotic layer while letting its effective stiffness
  be set in use: stiff hooks hold the supported layer''s shape under load, soft hooks
  let it conform and release. A gripper analogue is a cloth that locks while wiping
  and sheds on command.'
mechanism: Resistive (Lenz-Joule) heating moves the SMA wire through its transformation,
  changing hook modulus and shape so the engagement force of the hook-and-loop pair
  is tuned rather than fixed. Holding force is a function of hook temperature, areal
  density and hook count, so stiffness is programmed electrically instead of geometrically.
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- other
parameters:
- name: hook_wire_diameter_mm
  min: null
  max: null
  unit: mm
  note: not reported in the fetched text; SMA wire diameter sets both stiffness and
    Joule-heating rate
- name: hook_density
  min: null
  max: null
  unit: per cm^2
  note: the paper's second experimental variable (effects of density on resisting
    force); no value in the fetched text
- name: hook_count
  min: null
  max: null
  unit: count
  note: third experimental variable; force scales with number of active hooks
- name: activation_temperature_C
  min: null
  max: null
  unit: C
  note: temperature was measured but not stated in the fetched abstract/landing page
- name: layer_thickness_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed for a thin stiffness-controllable layer over a printed pad
references:
- doi: 10.1109/iciafs.2016.7946574
  arxiv: null
  title: A Bio-Inspired electro-active Velcro mechanism using Shape Memory Alloy for
    wearable and stiffness controllable layers
  year: 2016
  resolved: true
tags:
- lock
- adhere
- stiffen
- wrap
confidence: 0.25
status: verified
restricted: false
notes: 'The text_file for this hit was the King''s College London repository landing
  page (abstract plus citation metadata), so there are no figures, no numeric results
  and no fabrication detail beyond ''active hooks fabricated using Shape Memory Alloy
  wires'' heated by ''Lenz-Joule heating via thermo-electric manipulation''. Reported
  qualitatively: attachment resisting force profile in dynamic displacement depends
  on active SMA Velcro temperature, density and number. No print process at all, hence
  empty evidence lists. print_scale_mm [25, 60] chosen as a finger-length strip rather
  than a fingertip patch, because the use-case is a layer that spans and supports
  a soft body. bio_scale_mm [1, 5] is a proposed single-wire-hook span; the source
  gives no dimensions. Overlap: pad_microspine and pad_core both hold hooks/spines
  in a compliant pad, but neither has tunable engagement force; this card is the only
  one in the seed where hook stiffness is a runtime control. A FDM-only analogue (TPU
  hooks with an embedded resistive trace, or a printed shape-memory filament) is my
  speculation and is untested in this source, which is why confidence for a 5-150
  mm TPU/PETG/PLA print is low. Year: ICIAfS 2016 proceedings per the seed record;
  IEEE lists e-publication 2017-06-15.'
provenance:
  query: burr-inspired hooks attachment fabric
  seed: h008
  source: openalex
  worker: h008
  batch: 4
---

# SMA active Velcro hook layer

Organism: none (shape-memory-alloy active hook-and-loop fastening layer; the paper's biological model is 'micro active hooks found in some species of plants and animals' with no taxon named).

Structure. A thin layer whose hooks are made from shape memory alloy wire rather than moulded polymer, mounted as a fastening skin over a compliant supported layer, with a thermoelectric element driving current through the wires.

Function. Attaches a wearable or soft-robotic layer while letting its effective stiffness be set in use: stiff hooks hold the supported layer's shape under load, soft hooks let it conform and release. A gripper analogue is a cloth that locks while wiping and sheds on command.

Mechanism. Resistive (Lenz-Joule) heating moves the SMA wire through its transformation, changing hook modulus and shape so the engagement force of the hook-and-loop pair is tuned rather than fixed. Holding force is a function of hook temperature, areal density and hook count, so stiffness is programmed electrically instead of geometrically.

Scale: organism 1 to 5 mm; proposed brick 25 to 60 mm.

References:
- A Bio-Inspired electro-active Velcro mechanism using Shape Memory Alloy for wearable and stiffness controllable layers (2016), doi:10.1109/iciafs.2016.7946574

Notes. The text_file for this hit was the King's College London repository landing page (abstract plus citation metadata), so there are no figures, no numeric results and no fabrication detail beyond 'active hooks fabricated using Shape Memory Alloy wires' heated by 'Lenz-Joule heating via thermo-electric manipulation'. Reported qualitatively: attachment resisting force profile in dynamic displacement depends on active SMA Velcro temperature, density and number. No print process at all, hence empty evidence lists. print_scale_mm [25, 60] chosen as a finger-length strip rather than a fingertip patch, because the use-case is a layer that spans and supports a soft body. bio_scale_mm [1, 5] is a proposed single-wire-hook span; the source gives no dimensions. Overlap: pad_microspine and pad_core both hold hooks/spines in a compliant pad, but neither has tunable engagement force; this card is the only one in the seed where hook stiffness is a runtime control. A FDM-only analogue (TPU hooks with an embedded resistive trace, or a printed shape-memory filament) is my speculation and is untested in this source, which is why confidence for a 5-150 mm TPU/PETG/PLA print is low. Year: ICIAfS 2016 proceedings per the seed record; IEEE lists e-publication 2017-06-15.
