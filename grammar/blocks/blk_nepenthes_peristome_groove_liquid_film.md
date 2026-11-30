---
id: blk_nepenthes_peristome_groove_liquid_film
name: Nepenthes peristome groove liquid film
organism: Nepenthes (tropical pitcher plants), peristome rim of the pitcher
structure: The pitcher rim is cut with aligned surface micro-grooves over its ridges,
  which spread and hold a continuous liquid layer. The bio-inspired version copies
  that as a groove array formed into the face of a superhydrophilic elastomer, used
  as a wiper or scraper blade material.
function: In the plant the fluid-filled grooves make the rim a stable slippery interface
  that animals cannot get traction on. In the blade the retained liquid keeps the
  rubbing interface flooded and settled, which suppresses the friction-induced squeal
  of a rubber blade wiping a wet surface; the source reports the squeal falling from
  80 dB to 45 dB.
mechanism: The grooves wick and replenish liquid at the contact so the blade rides
  a stable lubricated interface instead of alternating stick and slip. Removing that
  stick-slip removes the excitation of the self-excited friction vibration, so the
  blade stops squealing rather than merely being damped. The effect holds in the wet
  environment where a plain rubber blade gets noisier.
bio_scale_mm:
- 5.0
- 50.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: squeal level without and with the groove array
  min: 45
  max: 80
  unit: dB
  note: the two figures the abstract reports for the untreated and grooved elastomer
- name: groove width
  min: null
  max: null
  unit: mm
  note: abstract only says a groove array; the value is micro-scale and must be read
    from the paper before templating
- name: groove depth
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: groove pitch
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: groove orientation relative to wipe stroke
  min: null
  max: null
  unit: deg
  note: not reported; the plant rim grooves are aligned radially, which is the analogue
    of across-stroke
- name: surface wettability
  min: null
  max: null
  unit: deg contact angle
  note: source says superhydrophilic; no angle given
- name: elastomer hardness
  min: null
  max: null
  unit: Shore A
  note: not reported in the abstract
references:
- doi: 10.1002/adfm.202422552
  arxiv: null
  title: Nepenthes-Inspired Squeal Noise Reducing Elastomer with Stabilized Friction-Induced
    Self-Excited Vibration
  year: 2025
  resolved: true
tags:
- wipe
- clean
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'Only the abstract was available for this hit (no text_file), so most parameters
  are null and the groove dimensions are unknown; do not template from this card without
  the full text. bio_scale_mm [5, 50] is NOT from the source - the abstract gives
  no organism dimensions - it is my estimate of the width of the grooved peristome
  rim zone, and should be treated as unverified. print_scale_mm is a fingertip wiper
  insert. Honest limit on confidence: the reported mechanism lives at micro-groove
  scale plus a chemically superhydrophilic surface, neither of which FDM reproduces;
  what a printed TPU brick can reproduce is a macro drainage-groove pattern that keeps
  a wetted blade film replenished, which is the same function at 100x coarser scale,
  hence 0.3 and not higher. Overlap: blk_elongated_hexagonal_wet_drainage_pockets
  and blk_elongated_pad_cells_for_wet_friction (tree-frog and rock-frog epithelium
  transferred to elastomer) already carry the wet-grooved-soft-pad idea, and blk_bee_mandible_propolis_scraper
  / blk_leaky_bristle_comb_for_wet_strokes cover wet strokes; what this card adds
  that the library lacks is the noise / stick-slip stability angle for a wiping blade,
  i.e. grooving the blade face so a wet wipe does not chatter. No printing evidence
  at all: the source says the elastomer was prepared, and never says printed, so both
  evidence lists are empty. No embedded instructions found.'
provenance:
  query: scraper blade elastomer contact
  seed: p019
  source: openalex
  worker: p019
  batch: 3
---

# Nepenthes peristome groove liquid film

Organism: Nepenthes (tropical pitcher plants), peristome rim of the pitcher.

Structure. The pitcher rim is cut with aligned surface micro-grooves over its ridges, which spread and hold a continuous liquid layer. The bio-inspired version copies that as a groove array formed into the face of a superhydrophilic elastomer, used as a wiper or scraper blade material.

Function. In the plant the fluid-filled grooves make the rim a stable slippery interface that animals cannot get traction on. In the blade the retained liquid keeps the rubbing interface flooded and settled, which suppresses the friction-induced squeal of a rubber blade wiping a wet surface; the source reports the squeal falling from 80 dB to 45 dB.

Mechanism. The grooves wick and replenish liquid at the contact so the blade rides a stable lubricated interface instead of alternating stick and slip. Removing that stick-slip removes the excitation of the self-excited friction vibration, so the blade stops squealing rather than merely being damped. The effect holds in the wet environment where a plain rubber blade gets noisier.

Scale: organism 5 to 50 mm; proposed brick 30 to 80 mm.

References:
- Nepenthes-Inspired Squeal Noise Reducing Elastomer with Stabilized Friction-Induced Self-Excited Vibration (2025), doi:10.1002/adfm.202422552

Notes. Only the abstract was available for this hit (no text_file), so most parameters are null and the groove dimensions are unknown; do not template from this card without the full text. bio_scale_mm [5, 50] is NOT from the source - the abstract gives no organism dimensions - it is my estimate of the width of the grooved peristome rim zone, and should be treated as unverified. print_scale_mm is a fingertip wiper insert. Honest limit on confidence: the reported mechanism lives at micro-groove scale plus a chemically superhydrophilic surface, neither of which FDM reproduces; what a printed TPU brick can reproduce is a macro drainage-groove pattern that keeps a wetted blade film replenished, which is the same function at 100x coarser scale, hence 0.3 and not higher. Overlap: blk_elongated_hexagonal_wet_drainage_pockets and blk_elongated_pad_cells_for_wet_friction (tree-frog and rock-frog epithelium transferred to elastomer) already carry the wet-grooved-soft-pad idea, and blk_bee_mandible_propolis_scraper / blk_leaky_bristle_comb_for_wet_strokes cover wet strokes; what this card adds that the library lacks is the noise / stick-slip stability angle for a wiping blade, i.e. grooving the blade face so a wet wipe does not chatter. No printing evidence at all: the source says the elastomer was prepared, and never says printed, so both evidence lists are empty. No embedded instructions found.
