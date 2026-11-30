---
id: blk_peg_studded_dimpled_pad_face
name: Peg-studded dimpled pad face
organism: Tree frog (Litoria caerulea) pad epidermis; keratin nanopillar coat of rock
  frog Sphaerodactylus parvus
structure: 'The floor of each hexagonal cell is a second, finer texture: a dense field
  of short surface pegs 0.1-0.4 um across, and in species with a keratin nanopillar
  coat, closely packed pillars 0.3-0.4 um in diameter whose tips end in a small concave
  pit.'
function: It is where the pad actually touches. The pegs and nanopillar tips hold
  the substrate within tens of nanometres over most of the cell centre, and the pits
  are the sites where liquid bridges and a suction effect are generated under higher
  load, so the animal gets boundary friction rather than hydrodynamic lubrication.
mechanism: Discrete tips concentrate the normal load so the film between them thins
  to near contact while the surrounding liquid stays thick, which converts a wetted
  interface into an array of small solid contacts ringed by menisci. The tip cavity
  adds a liquid-bridge cup that resists pull-off, and the same discretisation homogenises
  the stress field, moving the local maximum to the centre of each contact. In artificial
  pillars, putting nanocavities on the tops raised boundary friction by more than
  3.5 times over a smooth top, and combining nanopits with a composite pillar was
  reported to give about 36 times the wet adhesion of a tree frog toe pad.
bio_scale_mm:
- 0.0001
- 0.0004
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence:
- 'Non-print analogue: polycaprolactone nanorod arrays (500 nm period, 330 nm diameter,
  5 um tall, concave rod tips preserved) replicated from an anodic aluminium oxide
  template, embossed into a hexagonal micropattern and bundled at the tips with polydopamine,
  Shi et al. 2021'
actuation:
- passive
- host_jaw
parameters:
- name: dimple diameter
  min: 0.3
  max: 1.0
  unit: mm
  note: printed stand-in for the 0.0003-0.0004 mm keratin nanopillar with its concave
    tip; scaled about a thousand times
- name: dimple depth
  min: 0.1
  max: 0.4
  unit: mm
  note: the pit must stay open at working pressure or it stops being a liquid-bridge
    cup; keep depth near a third of the diameter
- name: dimple pitch
  min: 0.6
  max: 2.0
  unit: mm
  note: bio packing is essentially close-packed at 0.0005 mm period; at printable
    scale pitch must stay above the extrusion width or the pits merge, which is exactly
    the agglomeration failure seen in the finer laser-cut patterns
- name: dimpled area fraction
  min: 0.2
  max: 0.6
  unit: dimensionless
  note: share of each cell land that is pitted; the frog keeps most of the face flat
    with the pegs proud of it
- name: contact bump height proud of channel floor
  min: 0.2
  max: 0.8
  unit: mm
  note: the pegs are the closest-contact points, so the printed land must stand clearly
    above the channel so the channel never touches first
- name: bump top dish radius
  min: 0.15
  max: 0.5
  unit: mm
  note: concavity moulded into the top of each raised contact bump, the direct analogue
    of the nanoscale concave on the keratin pillar tip
references:
- doi: 10.1098/rsif.2006.0135
  arxiv: null
  title: 'Wet but not slippery: boundary friction in tree frog adhesive toe pads'
  year: 2006
  resolved: true
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction.
  year: 2021
  resolved: true
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
tags:
- adhere
- conform
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'bio_scale_mm is the surface peg diameter reported by Federle 2006 (0.1-0.4
  um, hemidesmosome pegs); the keratin nanopillars with the concave tip are 0.3-0.4
  um (Shi 2021), and the unit they decorate is the about 10 um cell. print_scale_mm
  15-35 mm is a fingertip pad carrying a 0.6-2 mm dimple field, my proposal, not a
  source value. Overlap: this is the second hierarchy level of card 1 and the two
  are one physical surface, so the curator may merge card 5 into card 1 as a dimpled-land
  option rather than promote a separate brick; no library brick covers any face texture
  finer than the pad outline (pad_plain is flat, pad_bristle is empty of sources).
  Confidence sits at 0.5, the lowest of the seed: the mechanism as measured depends
  on a film only tens of nanometres thick, so a printed version reproduces the qualitative
  trend (discrete contact points, open cavities that hold liquid and trap debris,
  stress homogenisation) and nothing of the magnitude, and the enhancement factors
  quoted - over 3.5 times boundary friction and about 36 times wet adhesion - come
  from nanostructured prototypes and should not be promised at millimetre scale. No
  FDM or other print evidence; the only built version was AAO-replication moulded
  polycaprolactone.'
provenance:
  query: tree frog toe pad hexagonal friction
  seed: s055
  source: s2
  worker: s055
  batch: 1
---

# Peg-studded dimpled pad face

Organism: Tree frog (Litoria caerulea) pad epidermis; keratin nanopillar coat of rock frog Sphaerodactylus parvus.

Structure. The floor of each hexagonal cell is a second, finer texture: a dense field of short surface pegs 0.1-0.4 um across, and in species with a keratin nanopillar coat, closely packed pillars 0.3-0.4 um in diameter whose tips end in a small concave pit.

Function. It is where the pad actually touches. The pegs and nanopillar tips hold the substrate within tens of nanometres over most of the cell centre, and the pits are the sites where liquid bridges and a suction effect are generated under higher load, so the animal gets boundary friction rather than hydrodynamic lubrication.

Mechanism. Discrete tips concentrate the normal load so the film between them thins to near contact while the surrounding liquid stays thick, which converts a wetted interface into an array of small solid contacts ringed by menisci. The tip cavity adds a liquid-bridge cup that resists pull-off, and the same discretisation homogenises the stress field, moving the local maximum to the centre of each contact. In artificial pillars, putting nanocavities on the tops raised boundary friction by more than 3.5 times over a smooth top, and combining nanopits with a composite pillar was reported to give about 36 times the wet adhesion of a tree frog toe pad.

Scale: organism 0.0001 to 0.0004 mm; proposed brick 15 to 35 mm.

Other print evidence (not FDM):
- Non-print analogue: polycaprolactone nanorod arrays (500 nm period, 330 nm diameter, 5 um tall, concave rod tips preserved) replicated from an anodic aluminium oxide template, embossed into a hexagonal micropattern and bundled at the tips with polydopamine, Shi et al. 2021

References:
- Wet but not slippery: boundary friction in tree frog adhesive toe pads (2006), doi:10.1098/rsif.2006.0135
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction. (2021), doi:10.1116/6.0000747
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994

Notes. bio_scale_mm is the surface peg diameter reported by Federle 2006 (0.1-0.4 um, hemidesmosome pegs); the keratin nanopillars with the concave tip are 0.3-0.4 um (Shi 2021), and the unit they decorate is the about 10 um cell. print_scale_mm 15-35 mm is a fingertip pad carrying a 0.6-2 mm dimple field, my proposal, not a source value. Overlap: this is the second hierarchy level of card 1 and the two are one physical surface, so the curator may merge card 5 into card 1 as a dimpled-land option rather than promote a separate brick; no library brick covers any face texture finer than the pad outline (pad_plain is flat, pad_bristle is empty of sources). Confidence sits at 0.5, the lowest of the seed: the mechanism as measured depends on a film only tens of nanometres thick, so a printed version reproduces the qualitative trend (discrete contact points, open cavities that hold liquid and trap debris, stress homogenisation) and nothing of the magnitude, and the enhancement factors quoted - over 3.5 times boundary friction and about 36 times wet adhesion - come from nanostructured prototypes and should not be promised at millimetre scale. No FDM or other print evidence; the only built version was AAO-replication moulded polycaprolactone.
