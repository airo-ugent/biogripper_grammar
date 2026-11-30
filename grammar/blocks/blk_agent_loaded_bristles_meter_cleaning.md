---
id: blk_agent_loaded_bristles_meter_cleaning
name: Agent-loaded bristles meter cleaning medium
organism: None reported for the bristles (fluoride-infused polymer bristles); substrate
  is Bos taurus (bovine incisor enamel)
structure: Bristles whose bulk polymer carries a dissolved agent through their volume,
  rather than merely holding a wetted slurry on their surface; in a print this is
  a loaded bristle field over a reservoir core.
function: 'Delivers the agent at the contact as the brush works, and the rubbing itself
  leaves more of it behind: fluoride atomic percentage rose only with the infused
  bristles, while microhardness rose with both bristle types.'
mechanism: Sliding contact at about 2 N over 5 min leaches agent from the loaded bristle
  wall into the interface, so dosing is coupled to the wiping motion instead of to
  a bath. Independently, the mechanical scrub compacts and burnishes the surface,
  raising Vickers microhardness and shifting the Ca/P ratio on demineralised enamel
  - so part of the 'cleaning' gain is the brush action, not the chemistry.
bio_scale_mm:
- 5.0
- 5.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence:
- bristle-like filaments printed by FDM in PLA, conductive and iron-loaded filament
  (Kamata 2023), which is the only printability evidence for a loaded bristle field
  in this seed; no agent-loaded printed bristles were made
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: normal load
  min: 1.9
  max: 2.1
  unit: N
  note: 2.0 +/- 0.1 N brushing force (Liu 2024)
- name: contact time per site
  min: 5
  max: 5
  unit: min
  note: brushing duration before re-measurement (Liu 2024)
- name: treated window
  min: 5
  max: 5
  unit: mm
  note: buccal enamel windows cut 5 mm x 5 mm (Liu 2024)
- name: agent loading route
  min: null
  max: null
  unit: null
  note: sodium fluoride infused through the bristle bulk versus a regular bristle
    with the same slurry; loading fraction and bristle polymer not quantified (Liu
    2024)
- name: surface state before wiping
  min: null
  max: null
  unit: null
  note: 96 h in demineralising solution versus deionised water; the loaded bristles
    were judged on both (Liu 2024)
- name: released-agent signal
  min: null
  max: null
  unit: null
  note: fluoride atomic percentage by EDS rose significantly only with infused bristles;
    Vickers microhardness rose with both (Liu 2024). No absolute values in the abstract
references:
- doi: 10.3390/dj12050142
  arxiv: null
  title: Enamel Remineralisation with a Novel Sodium Fluoride-Infused Bristle Toothbrush
  year: 2024
  resolved: true
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects
  year: 2023
  resolved: true
tags:
- brush
- clean
- wipe
- capture
confidence: 0.55
status: rejected
restricted: false
notes: 'Direct hit on the gripper brief''s ''carrying cleaning media'': the bristle
  field itself is the reservoir and the dosing is gated by the wiping motion. Overlaps
  blk_bill_tip_wringing_of_loaded_grooves (hummingbird grooves that hold and wring
  out a fluid film at the tip), blk_mucus_channel_fluid_reservoir_pad and blk_needle_array_carrier_for_foam_pads
  (mechanical carrier of a pad rather than a chemical carrier). New: agent held in
  the bristle bulk, plus the finding that scrubbing alone raises surface hardness,
  which means a wiping brick has a mechanical effect worth claiming separately from
  the soap. Weakness: Liu 2024 used commercial infused nylon bristles, nothing was
  printed, so a printed version needs a loaded TPU or a reservoir-under-bristle construction
  that no source in this seed demonstrates - hence the low confidence. bio_scale_mm
  is the 5 mm x 5 mm enamel window the source reports (equal min and max, not an organism''s
  functional unit); print_scale_mm is my choice for a fingertip brush-and-reservoir
  brick.'
provenance:
  query: 3D printed brush bristles
  seed: p017
  source: openalex
  worker: p017
  batch: 3
---

# Agent-loaded bristles meter cleaning medium

Organism: None reported for the bristles (fluoride-infused polymer bristles); substrate is Bos taurus (bovine incisor enamel).

Structure. Bristles whose bulk polymer carries a dissolved agent through their volume, rather than merely holding a wetted slurry on their surface; in a print this is a loaded bristle field over a reservoir core.

Function. Delivers the agent at the contact as the brush works, and the rubbing itself leaves more of it behind: fluoride atomic percentage rose only with the infused bristles, while microhardness rose with both bristle types.

Mechanism. Sliding contact at about 2 N over 5 min leaches agent from the loaded bristle wall into the interface, so dosing is coupled to the wiping motion instead of to a bath. Independently, the mechanical scrub compacts and burnishes the surface, raising Vickers microhardness and shifting the Ca/P ratio on demineralised enamel - so part of the 'cleaning' gain is the brush action, not the chemistry.

Scale: organism 5 to 5 mm; proposed brick 15 to 50 mm.

FDM evidence:
- bristle-like filaments printed by FDM in PLA, conductive and iron-loaded filament (Kamata 2023), which is the only printability evidence for a loaded bristle field in this seed; no agent-loaded printed bristles were made

References:
- Enamel Remineralisation with a Novel Sodium Fluoride-Infused Bristle Toothbrush (2024), doi:10.3390/dj12050142
- Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects (2023), doi:10.1145/3586182.3615823

Notes. Direct hit on the gripper brief's 'carrying cleaning media': the bristle field itself is the reservoir and the dosing is gated by the wiping motion. Overlaps blk_bill_tip_wringing_of_loaded_grooves (hummingbird grooves that hold and wring out a fluid film at the tip), blk_mucus_channel_fluid_reservoir_pad and blk_needle_array_carrier_for_foam_pads (mechanical carrier of a pad rather than a chemical carrier). New: agent held in the bristle bulk, plus the finding that scrubbing alone raises surface hardness, which means a wiping brick has a mechanical effect worth claiming separately from the soap. Weakness: Liu 2024 used commercial infused nylon bristles, nothing was printed, so a printed version needs a loaded TPU or a reservoir-under-bristle construction that no source in this seed demonstrates - hence the low confidence. bio_scale_mm is the 5 mm x 5 mm enamel window the source reports (equal min and max, not an organism's functional unit); print_scale_mm is my choice for a fingertip brush-and-reservoir brick.
