---
id: blk_printed_polyamide_undercut_clasp_lamella
name: Printed polyamide undercut clasp lamella
organism: none - removable partial denture clasp arm (lamella that springs over an
  undercut)
structure: A thin resilient arm printed in one piece with a denture base from gingiva-coloured
  polyamide filament, running up over a convexity and ending in a tip that sits below
  it - a plastic replacement for the usual wire clasp.
function: Holds the prosthesis in place by elastic retention rather than metal, and
  in the case report the printed part showed acceptable fit and sufficient retention
  as a temporary treatment.
mechanism: 'The arm is a cantilever lamella: engagement loads it in bending and it
  deflects until the retentive tip clears the high line, then springs back and hooks.
  Retention is set by arm length, thickness and how far the tip passes the high line
  - the same lever as a snap ribbon, but held in static deflection instead of cycling.'
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- Non-metal clasp removable partial denture printed by fused filament fabrication
  (FFF) in gingiva-coloured polyamide, Spintzyk 2021
other_print_evidence: []
actuation:
- passive
parameters:
- name: arm_length_mm
  min: null
  max: null
  unit: mm
  note: Not in the abstract; governs deflection at the tip for a given undercut depth.
- name: arm_thickness_mm
  min: null
  max: null
  unit: mm
  note: Not in the abstract; the retention lever, quadratic in stiffness.
- name: undercut_engagement_mm
  min: null
  max: null
  unit: mm
  note: Not in the abstract; how far the tip sits past the high line.
- name: retention_force_N
  min: null
  max: null
  unit: N
  note: The abstract claims 'sufficient retention' with no number - this card adds
    a printed build, not a measured snap force.
- name: material
  min: null
  max: null
  unit: 'enum: polyamide_filament'
  note: FFF polyamide, not TPU/PETG/PLA; the case report notes a fully digital workflow
    with intraoral scanning.
references:
- doi: 10.3390/ijerph18168241
  arxiv: null
  title: '3D Printing of Polyamide to Fabricate a Non-Metal Clasp Removable Partial
    Denture via Fused Filament Fabrication: A Case Report'
  year: 2021
  resolved: true
tags:
- lock
- capture
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'OFF-CLASS for this seed and included deliberately as a marginal card: the
  mechanism is retention, not brushing or wiping, and there is no cleaning measurement.
  It survives the class gate only because ''FDM evidence decides'' and this is the
  one hit in the seed that prints a load-bearing resilient LAMELLA and says FFF. Per
  the batch rule on the four snap mechanisms: this is none of them (no snap-through,
  no bistable dome, no origami coil), and it does add a printed build, but NO measured
  snap or peel force - the abstract says only ''acceptable fit and sufficient retention'',
  so treat the card as a pointer, not a template source. Candidate use in the library:
  the clip that holds a swappable bristle or scraper pad onto a fingertip. OVERLAP:
  nearest existing bricks are tip_bistable (snap family) and pad_bristle''s mounting
  problem; the polyamide grade is outside the TPU/PETG/PLA envelope, which is why
  confidence is low - a TPU 95A version of the same arm is the printable brick, untested
  by this source. Abstract only; no full text available for this hit.'
provenance:
  query: printed brush bristles fused deposition
  seed: w010
  source: openalex
  worker: w010
  batch: 4
---

# Printed polyamide undercut clasp lamella

Organism: none - removable partial denture clasp arm (lamella that springs over an undercut).

Structure. A thin resilient arm printed in one piece with a denture base from gingiva-coloured polyamide filament, running up over a convexity and ending in a tip that sits below it - a plastic replacement for the usual wire clasp.

Function. Holds the prosthesis in place by elastic retention rather than metal, and in the case report the printed part showed acceptable fit and sufficient retention as a temporary treatment.

Mechanism. The arm is a cantilever lamella: engagement loads it in bending and it deflects until the retentive tip clears the high line, then springs back and hooks. Retention is set by arm length, thickness and how far the tip passes the high line - the same lever as a snap ribbon, but held in static deflection instead of cycling.

Scale: organism 8 to 20 mm; proposed brick 15 to 40 mm.

FDM evidence:
- Non-metal clasp removable partial denture printed by fused filament fabrication (FFF) in gingiva-coloured polyamide, Spintzyk 2021

References:
- 3D Printing of Polyamide to Fabricate a Non-Metal Clasp Removable Partial Denture via Fused Filament Fabrication: A Case Report (2021), doi:10.3390/ijerph18168241

Notes. OFF-CLASS for this seed and included deliberately as a marginal card: the mechanism is retention, not brushing or wiping, and there is no cleaning measurement. It survives the class gate only because 'FDM evidence decides' and this is the one hit in the seed that prints a load-bearing resilient LAMELLA and says FFF. Per the batch rule on the four snap mechanisms: this is none of them (no snap-through, no bistable dome, no origami coil), and it does add a printed build, but NO measured snap or peel force - the abstract says only 'acceptable fit and sufficient retention', so treat the card as a pointer, not a template source. Candidate use in the library: the clip that holds a swappable bristle or scraper pad onto a fingertip. OVERLAP: nearest existing bricks are tip_bistable (snap family) and pad_bristle's mounting problem; the polyamide grade is outside the TPU/PETG/PLA envelope, which is why confidence is low - a TPU 95A version of the same arm is the printable brick, untested by this source. Abstract only; no full text available for this hit.
