---
id: blk_print_frozen_bilayer_pre_strain_snap
name: Print-frozen bilayer pre-strain snap tile
organism: None (engineered FFF-printed prestressed bilayer; this seed returned no
  biological source)
structure: A tile or strip made of two printed polymer layers that cool and shrink
  by different amounts, so bending moments freeze into the part while it is still
  on the bed. Martin et al. printed such switchable-multistable squares as single
  pieces in PLA, and made PETG squares as the comparative material.
function: With nothing attached to it the tile rests in more than one curved shape
  and stays there for free, or, in the monostable regime, snaps back to one favoured
  shape after being pushed over. The authors sorted their printed squares into those
  two regimes with a hot-water bath.
mechanism: Differential shrinkage between the two layers stores pre-strain in the
  printed part, and the size of that mismatch sets the energy landscape. The paper's
  criterion is that the tile stays bistable while the pre-strain difference between
  the bilayers is smaller than the energy needed to snap it into a given state; larger
  mismatches make it self-snap back instead. Because PLA is a shape-memory polymer,
  the encoded states are switched by heating above the glass transition, and filament
  colour tracked the outcome through its melting behaviour.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence:
- Switchable multistable bilayer squares with print-stored pre-strain, PLA in eight
  filament colours (PETG printed for the same design and stayed monostable), Martin
  2024
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: pre-strain mismatch between the two layers relative to snap energy
  min: null
  max: null
  unit: ratio
  note: 'the decisive dial: below the snap energy the state is bistable, above it
    the tile self-snaps back to a favoured state (criterion from the abstract, no
    numbers given)'
- name: material
  min: null
  max: null
  unit: null
  note: PLA gave bistability; PETG showed the shape-memory effect but no bistability
    at the print parameters used - directly relevant to a PETG brick family
- name: filament colour as proxy for thermal behaviour
  min: null
  max: null
  unit: null
  note: eight colours printed; colours with lower melting temperature tended to be
    bistable (crystallinity by XRD, thermal peaks by DSC, melt rheology, TGA)
- name: switching temperature
  min: null
  max: null
  unit: degC
  note: states activated above the glass transition; a hot-water bath demonstrated
    it, Tg values not in the abstract
- name: FFF print parameters that set frozen-in shrinkage
  min: null
  max: null
  unit: null
  note: abstract calls the print-parameter set decisive but does not enumerate it;
    must be recovered from the full text before a template is cut
- name: bilayer thickness ratio
  min: null
  max: null
  unit: null
  note: not quantified in the abstract; a printed template should sweep it together
    with the print orientation of each layer
- name: tile edge length
  min: 40
  max: 100
  unit: mm
  note: 'my proposal, not the source''s specimen size (unstated in the abstract):
    40 mm reads as a fingertip pad, 100 mm as a wrist or palm plate'
references:
- doi: 10.1115/1.4064142
  arxiv: null
  title: Effect of Filament Color and Fused Deposition Modeling/Fused Filament Fabrication
    Process on the Development of Bistability in Switchable Bistable Squares
  year: 2024
  resolved: true
- doi: 10.1115/detc2019-97872
  arxiv: null
  title: 'Additive Manufacturing of a Bistable Mechanism Using Fused Deposition Modeling:
    Experimental and Theoretical Characterization'
  year: 2019
  resolved: true
tags:
- lock
- conform
- stiffen
confidence: 0.65
status: verified
restricted: false
notes: 'No organism, so bio_scale_mm carries the printed-specimen scale rather than
  an anatomical measurement; the source''s square size is not in the abstract. Overlaps
  in mechanism family with blk_printed_pre_coiled_bilayer_strip and blk_pre_stretched_bilayer_self_coiling,
  whose pre-strain is applied by stretching or by a moulded bimorph: what this card
  adds for the ''TPU and PETG compliant elements'' class is pre-strain injected by
  the printer itself, with no second material, no adhesive step and no post-processing,
  plus a hard material result (PLA yes / PETG no at their parameters, colour- and
  Tm-dependent). The monostable self-snapping half of the same mechanism is what the
  library''s return_strip brick wants, so a curator could split this card along that
  boundary; I kept one card because the source treats the regimes as points on one
  pre-strain axis. Overlaps tip_bistable and blk_bistable_snap_through_wrist_orientation
  in function but differs in how the curvature is produced. Bench check needed before
  trusting the TPU case: the abstract covers PLA and PETG only, so nothing here says
  a soft TPU bilayer can hold a snap barrier. Only abstracts were available for this
  seed; I found no embedded instructions in any of them.'
provenance:
  query: fused deposition bistable mechanism prestressed strip
  seed: t020
  source: crossref
  worker: t020
  batch: 2
---

# Print-frozen bilayer pre-strain snap tile

Organism: None (engineered FFF-printed prestressed bilayer; this seed returned no biological source).

Structure. A tile or strip made of two printed polymer layers that cool and shrink by different amounts, so bending moments freeze into the part while it is still on the bed. Martin et al. printed such switchable-multistable squares as single pieces in PLA, and made PETG squares as the comparative material.

Function. With nothing attached to it the tile rests in more than one curved shape and stays there for free, or, in the monostable regime, snaps back to one favoured shape after being pushed over. The authors sorted their printed squares into those two regimes with a hot-water bath.

Mechanism. Differential shrinkage between the two layers stores pre-strain in the printed part, and the size of that mismatch sets the energy landscape. The paper's criterion is that the tile stays bistable while the pre-strain difference between the bilayers is smaller than the energy needed to snap it into a given state; larger mismatches make it self-snap back instead. Because PLA is a shape-memory polymer, the encoded states are switched by heating above the glass transition, and filament colour tracked the outcome through its melting behaviour.

Scale: organism 40 to 100 mm; proposed brick 40 to 100 mm.

FDM evidence:
- Switchable multistable bilayer squares with print-stored pre-strain, PLA in eight filament colours (PETG printed for the same design and stayed monostable), Martin 2024

References:
- Effect of Filament Color and Fused Deposition Modeling/Fused Filament Fabrication Process on the Development of Bistability in Switchable Bistable Squares (2024), doi:10.1115/1.4064142
- Additive Manufacturing of a Bistable Mechanism Using Fused Deposition Modeling: Experimental and Theoretical Characterization (2019), doi:10.1115/detc2019-97872

Notes. No organism, so bio_scale_mm carries the printed-specimen scale rather than an anatomical measurement; the source's square size is not in the abstract. Overlaps in mechanism family with blk_printed_pre_coiled_bilayer_strip and blk_pre_stretched_bilayer_self_coiling, whose pre-strain is applied by stretching or by a moulded bimorph: what this card adds for the 'TPU and PETG compliant elements' class is pre-strain injected by the printer itself, with no second material, no adhesive step and no post-processing, plus a hard material result (PLA yes / PETG no at their parameters, colour- and Tm-dependent). The monostable self-snapping half of the same mechanism is what the library's return_strip brick wants, so a curator could split this card along that boundary; I kept one card because the source treats the regimes as points on one pre-strain axis. Overlaps tip_bistable and blk_bistable_snap_through_wrist_orientation in function but differs in how the curvature is produced. Bench check needed before trusting the TPU case: the abstract covers PLA and PETG only, so nothing here says a soft TPU bilayer can hold a snap barrier. Only abstracts were available for this seed; I found no embedded instructions in any of them.
