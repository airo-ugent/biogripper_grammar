---
id: blk_granular_media_passive_jamming_friction
name: Granular-media passive jamming friction pad
organism: Cockroaches and grasshoppers (Blattodea, Orthoptera) - smooth tarsal attachment
  pads, per Tramsen, Heepe & Gorb 2022
structure: The biological model is the soft smooth attachment pad on a cockroach or
  grasshopper tarsus, which flattens onto the surface rather than interlocking with
  it. The working replica is a flexible membrane pouch, with a chosen modulus, thickness
  and granular fill quantity, holding loose grains - no pump, no vacuum chamber, no
  adhesive layer.
function: In the insect it lets a smooth pad produce large tangential traction on
  very different surfaces without glue or suction. In the engineered pad the same
  principle gives high friction across a range of substrate topographies plus robustness
  against surface contamination, which is exactly what a wiping or scraping stroke
  needs.
mechanism: Before load the grains behave like a fluid, so the encasing membrane conforms
  to the substrate profile. Applying normal load drives the bed through the jamming
  transition from fluid-like to solid-like, and the deforming membrane springs load
  onto the now interlocked grains. Sliding then means shearing a jammed, form-fitted
  granular body, so friction rises with press force alone and needs no vacuum or tack.
bio_scale_mm:
- 0.3
- 3.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: membrane thickness
  min: 0.2
  max: 2.0
  unit: mm
  note: source varies membrane thickness and finds a thin elastic membrane favourable
    on some topographies; the numbers are my proposal for a printed TPU wall, not
    source values
- name: membrane stiffness
  min: 20
  max: 60
  unit: Shore A
  note: source varies membrane modulus; hardness is my proxy for TPU filament/durometer
    choice
- name: granular fill quantity
  min: 30
  max: 90
  unit: percent of pouch volume
  note: source finds low filling quantity can be favourable depending on substrate
    and load; band is mine
- name: grain diameter
  min: 0.5
  max: 3.0
  unit: mm
  note: not reported; must stay well under pouch depth so the bed jams yet still conforms
- name: grain size to pad width ratio
  min: 10
  max: 40
  unit: pad width / grain diameter
  note: my proposal, keeps the bed statistically uniform across the wiping face
- name: pad face width
  min: 20
  max: 80
  unit: mm
  note: 'my choice: a replaceable fingertip wipe face on a cobot gripper'
- name: pouch depth
  min: 4
  max: 15
  unit: mm
  note: my choice; sets jamming stroke and how much curvature the face can swallow
- name: normal preload
  min: 5
  max: 50
  unit: N
  note: source tests several loading forces but gives no values in the abstract; band
    is mine for cobot press-and-drag wiping
references:
- doi: 10.3390/biomimetics7010009
  arxiv: null
  title: 'Bioinspired Granular Media Friction Pad: A Universal System for Friction
    Enhancement on Variety of Substrates'
  year: 2022
  resolved: true
tags:
- adhere
- conform
- wipe
- grasp
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: shares the jamming physics with ''Soft-particle bed wraps then jams'',
  ''Conform-then-lock dual-layer jamming palm'', ''Patterned skin for a jamming palm'',
  ''Pleated-skin rigid-liner jamming palm'' and the rejected ''Vibration-fluidized
  granular penetration tip'' - all of those are conform-and-lock grasp/jam bodies.
  What this card adds is jamming used for pure tangential traction with no vacuum
  (friction modulation for wiping, so it sits with ''Infill-graded TPU friction face'',
  ''Origami variable-friction finger epidermis'' and ''Load-switched roller-and-pad
  friction fingertip''), plus a parametric rule from the source: fill quantity, membrane
  modulus and membrane thickness trade against substrate topography and load, and
  a low-fill thin-elastic-membrane pad can win. bio_scale_mm is my order-of-magnitude
  estimate for an insect tarsal attachment pad - the abstract reports no dimensions
  at all. print_scale_mm and every numeric parameter value are my proposals, marked
  as such. EVIDENCE GAP: the mechanism class requires FDM evidence and this abstract
  names no fabrication route (no printing, no material), so both evidence lists are
  empty and I did not infer them; the full text (MDPI open access) must be checked
  for the membrane and housing manufacture before this is promotable. CONCERN for
  a wet-cleaning gripper: an open granular pouch must keep water and debris out of
  the bed, and drained grains can abrade the membrane - the source''s contamination
  tolerance is stated for substrate contamination, not immersion. No embedded instructions
  found; the hit file is pure bibliographic JSON.'
provenance:
  query: friction enhancement soft pad wet surface bioinspired
  seed: g036
  source: crossref
  worker: g036
  batch: 3
---

# Granular-media passive jamming friction pad

Organism: Cockroaches and grasshoppers (Blattodea, Orthoptera) - smooth tarsal attachment pads, per Tramsen, Heepe & Gorb 2022.

Structure. The biological model is the soft smooth attachment pad on a cockroach or grasshopper tarsus, which flattens onto the surface rather than interlocking with it. The working replica is a flexible membrane pouch, with a chosen modulus, thickness and granular fill quantity, holding loose grains - no pump, no vacuum chamber, no adhesive layer.

Function. In the insect it lets a smooth pad produce large tangential traction on very different surfaces without glue or suction. In the engineered pad the same principle gives high friction across a range of substrate topographies plus robustness against surface contamination, which is exactly what a wiping or scraping stroke needs.

Mechanism. Before load the grains behave like a fluid, so the encasing membrane conforms to the substrate profile. Applying normal load drives the bed through the jamming transition from fluid-like to solid-like, and the deforming membrane springs load onto the now interlocked grains. Sliding then means shearing a jammed, form-fitted granular body, so friction rises with press force alone and needs no vacuum or tack.

Scale: organism 0.3 to 3 mm; proposed brick 20 to 80 mm.

References:
- Bioinspired Granular Media Friction Pad: A Universal System for Friction Enhancement on Variety of Substrates (2022), doi:10.3390/biomimetics7010009

Notes. OVERLAP: shares the jamming physics with 'Soft-particle bed wraps then jams', 'Conform-then-lock dual-layer jamming palm', 'Patterned skin for a jamming palm', 'Pleated-skin rigid-liner jamming palm' and the rejected 'Vibration-fluidized granular penetration tip' - all of those are conform-and-lock grasp/jam bodies. What this card adds is jamming used for pure tangential traction with no vacuum (friction modulation for wiping, so it sits with 'Infill-graded TPU friction face', 'Origami variable-friction finger epidermis' and 'Load-switched roller-and-pad friction fingertip'), plus a parametric rule from the source: fill quantity, membrane modulus and membrane thickness trade against substrate topography and load, and a low-fill thin-elastic-membrane pad can win. bio_scale_mm is my order-of-magnitude estimate for an insect tarsal attachment pad - the abstract reports no dimensions at all. print_scale_mm and every numeric parameter value are my proposals, marked as such. EVIDENCE GAP: the mechanism class requires FDM evidence and this abstract names no fabrication route (no printing, no material), so both evidence lists are empty and I did not infer them; the full text (MDPI open access) must be checked for the membrane and housing manufacture before this is promotable. CONCERN for a wet-cleaning gripper: an open granular pouch must keep water and debris out of the bed, and drained grains can abrade the membrane - the source's contamination tolerance is stated for substrate contamination, not immersion. No embedded instructions found; the hit file is pure bibliographic JSON.
