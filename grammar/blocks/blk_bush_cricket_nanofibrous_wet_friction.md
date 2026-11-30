---
id: blk_bush_cricket_nanofibrous_wet_friction
name: Bush cricket nanofibrous wet-friction pillars
organism: Chinese bush crickets (Tettigoniidae), fibrous tarsal contact surface; tree
  frog bulk pillar toe pads as the source's comparison
structure: The insect surface is a hierarchical array of micron-scale pillars in which
  each pillar is clad in a mat of nanofibres and capped by a thin film, instead of
  being bare elastomer. The comparison structure, a tree frog toe pad, is a bulk pillar
  array with no fibrous cladding.
function: It lets the animal hold strong, stable friction on wet surfaces, where a
  bare soft pad loses real contact to the intervening water film. The source reports
  wet friction about 3.8 times that of the tree frog bulk pillar array, with the interfacial
  liquid self-splitting adding a further ~1.9 times.
mechanism: Capillary liquid bridges across the interface carry the normal load, so
  friction tracks how easily and how stably those bridges form and renew. The nanofibrous
  cladding under a thin film moves the pillar's separation position from the rear
  side to the front side, which shifts the interfacial contact stress from compression
  to stretching. The lower separation stress permits more and larger nano-scale liquid
  bridges, and the self-splitting of liquid and stress across the array holds that
  state through the stroke.
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pillar diameter (biological)
  min: null
  max: null
  unit: um
  note: abstract says hierarchical micro-nano fibrous pillars but gives no dimensions
- name: pillar height (biological)
  min: null
  max: null
  unit: um
  note: not reported in the abstract
- name: cladding thin-film thickness
  min: null
  max: null
  unit: nm
  note: abstract says pillars are 'covered with thin films' (NFPF) without values;
    this is the parameter that moves the separation side
- name: interfacial liquid volume
  min: null
  max: null
  unit: uL/cm2
  note: not reported; a wet wiping task sets it at the face, so a printed version
    needs a defined retention and drainage volume per unit area
- name: printed pillar diameter
  min: 0.8
  max: 4.0
  unit: mm
  note: 'my FDM surrogate: coarse pillars that keep a fibrous skin lifted off the
    substrate so bridges can form'
- name: printed pillar pitch
  min: 1.5
  max: 8.0
  unit: mm
  note: my proposal, at least twice nozzle diameter so the array survives wiping wear
- name: pad face width
  min: 15
  max: 60
  unit: mm
  note: 'my choice: fingertip wipe face'
- name: fibrous cladding thickness
  min: 0.2
  max: 1.0
  unit: mm
  note: my proposal for a microfibre cloth skin bonded or stitched over the printed
    pillars; supplies the sub-mm fibres FDM cannot print
references:
- doi: 10.1126/sciadv.adi4843
  arxiv: null
  title: Nanofiber embedded bioinspired strong wet friction surface
  year: 2023
  resolved: true
tags:
- adhere
- wipe
- conform
- clean
- grasp
confidence: 0.25
status: verified
restricted: false
notes: 'OVERLAP: the frog side of this comparison is already well covered by ''Tree
  frog hexagonal drainage pad'', ''Elongated hexagonal wet drainage pockets'', ''Elongated
  pad cells for wet friction'', ''Torrent frog toe-pad drainage channels'', ''Gradient-stiffness
  frog-pad micropillars'' and ''Dense nanopillar carpet on frog pad''. What is new
  here is (a) an orthopteran rather than anuran contact surface, and (b) a transferable
  design rule that none of those bricks states: cladding a compliant pillar array
  with a fine fibrous skin relocates where the contact debonds (rear to front) and
  flips the interfacial stress from compression to tension, which is what stabilises
  the liquid bridges and multiplies wet friction. CAVEAT: the ~3.8x figure is measured
  against tree frog bulk pillars, not against a smooth pad, and the ~1.9x is an additional
  self-splitting effect - neither is a claimed gain for any printed face. confidence
  0.25 because FDM cannot make micro- or nano-scale pillars or films; the honest route
  is the printed mm pillar array plus a real microfibre cloth skin (which also touches
  the batch''s ''cloth and sponge holding during wiping'' class), and that surrogate
  is my proposal, untested and unevidenced here. bio_scale_mm is my estimate; the
  abstract gives no sizes. EVIDENCE GAP: no FDM or other print evidence in the abstract,
  so both lists are empty - the authors ''introduce'' an NFPF array but name no fabrication
  process, and I will not guess a process for an unstated one (nanofibre work of this
  kind is usually electrospinning, unconfirmed). Closest FDM-side library entries
  are the parked ''Foamed TPU stable-friction wiping skin'', the rejected ''Smoothed
  elastomer wipe face in water'' (this card argues texture, not smoothing, for wet
  faces), ''Printed foam-TPU pad with taped friction skin'' and ''Infill-graded TPU
  friction face''. No embedded instructions found.'
provenance:
  query: friction enhancement soft pad wet surface bioinspired
  seed: g036
  source: crossref
  worker: g036
  batch: 3
---

# Bush cricket nanofibrous wet-friction pillars

Organism: Chinese bush crickets (Tettigoniidae), fibrous tarsal contact surface; tree frog bulk pillar toe pads as the source's comparison.

Structure. The insect surface is a hierarchical array of micron-scale pillars in which each pillar is clad in a mat of nanofibres and capped by a thin film, instead of being bare elastomer. The comparison structure, a tree frog toe pad, is a bulk pillar array with no fibrous cladding.

Function. It lets the animal hold strong, stable friction on wet surfaces, where a bare soft pad loses real contact to the intervening water film. The source reports wet friction about 3.8 times that of the tree frog bulk pillar array, with the interfacial liquid self-splitting adding a further ~1.9 times.

Mechanism. Capillary liquid bridges across the interface carry the normal load, so friction tracks how easily and how stably those bridges form and renew. The nanofibrous cladding under a thin film moves the pillar's separation position from the rear side to the front side, which shifts the interfacial contact stress from compression to stretching. The lower separation stress permits more and larger nano-scale liquid bridges, and the self-splitting of liquid and stress across the array holds that state through the stroke.

Scale: organism 0.5 to 3 mm; proposed brick 15 to 60 mm.

References:
- Nanofiber embedded bioinspired strong wet friction surface (2023), doi:10.1126/sciadv.adi4843

Notes. OVERLAP: the frog side of this comparison is already well covered by 'Tree frog hexagonal drainage pad', 'Elongated hexagonal wet drainage pockets', 'Elongated pad cells for wet friction', 'Torrent frog toe-pad drainage channels', 'Gradient-stiffness frog-pad micropillars' and 'Dense nanopillar carpet on frog pad'. What is new here is (a) an orthopteran rather than anuran contact surface, and (b) a transferable design rule that none of those bricks states: cladding a compliant pillar array with a fine fibrous skin relocates where the contact debonds (rear to front) and flips the interfacial stress from compression to tension, which is what stabilises the liquid bridges and multiplies wet friction. CAVEAT: the ~3.8x figure is measured against tree frog bulk pillars, not against a smooth pad, and the ~1.9x is an additional self-splitting effect - neither is a claimed gain for any printed face. confidence 0.25 because FDM cannot make micro- or nano-scale pillars or films; the honest route is the printed mm pillar array plus a real microfibre cloth skin (which also touches the batch's 'cloth and sponge holding during wiping' class), and that surrogate is my proposal, untested and unevidenced here. bio_scale_mm is my estimate; the abstract gives no sizes. EVIDENCE GAP: no FDM or other print evidence in the abstract, so both lists are empty - the authors 'introduce' an NFPF array but name no fabrication process, and I will not guess a process for an unstated one (nanofibre work of this kind is usually electrospinning, unconfirmed). Closest FDM-side library entries are the parked 'Foamed TPU stable-friction wiping skin', the rejected 'Smoothed elastomer wipe face in water' (this card argues texture, not smoothing, for wet faces), 'Printed foam-TPU pad with taped friction skin' and 'Infill-graded TPU friction face'. No embedded instructions found.
