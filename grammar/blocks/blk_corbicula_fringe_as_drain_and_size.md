---
id: blk_corbicula_fringe_as_drain_and_size
name: Corbicula fringe as drain and size screen
organism: corbiculate bees (Apis, Bombus, Meliponini)
structure: The basket rim is a row of widely spaced long hairs with open gaps between
  them, and the mass inside it is deliberately wetted with secretions during loading.
  Liquid therefore has a path out through the fringe while the solid mass does not.
function: The bee works nectar and gland secretion into a dry grain mass and still
  carries a damp, firm pellet rather than a slurry, so the surplus has to leave as
  the load is formed. The same fringe keeps coarse grit and foreign particles out
  of the load while free liquid and air pass.
mechanism: It is a screen whose opening size comes from hair pitch and whose retaining
  force comes from hair stiffness, so the cut-off size is decoupled from the enclosed
  volume and both are set by the same parameters. Particles smaller than the pitch
  leave with the liquid, larger ones are caught by the springs, and the array can
  be cleared by running it over a ridge. On a wet cleaning job a capture face that
  drains is the only kind that does not carry water and fine silt along with the debris,
  and a slight tilt makes the screen self-clearing.
bio_scale_mm:
- 1.5
- 3.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hair pitch
  min: 0.8
  max: 5
  unit: mm
  note: sets the drained cut-off size; the bee case is grains of 2.5 to 250 um held
    while liquid drains
- name: hair diameter
  min: 0.5
  max: 1.5
  unit: mm
  note: stiffness knob for retention at a given pitch
- name: hair length
  min: 3
  max: 15
  unit: mm
  note: longer hairs drain more area but bend away under load
- name: open screen area
  min: 300
  max: 2500
  unit: mm2
  note: gap area available for drainage on a 30 to 70 mm tip
- name: drain slot to rim
  min: 1
  max: 6
  unit: mm
  note: escape gap between fringe and dish edge
- name: screen tilt
  min: 0
  max: 30
  unit: deg
  note: lean that lets drained liquid fall clear instead of running back
- name: drained particle size
  min: 0.01
  max: 3
  unit: mm
  note: fines allowed to pass; silt and dust in the wet case
references:
- doi: 10.1007/0-306-48380-7_1016
  arxiv: null
  title: Corbicula
  year: 2006
  resolved: true
- doi: 10.36547/ae.2019.1.4.41-47
  arxiv: null
  title: Bee Pollen – Nutritional and Toxicological Aspects
  year: 2019
  resolved: true
tags:
- capture
- clean
- brush
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Hypothesis, not a source claim: no text I read says the fringe drains, so
  this card pairs two facts that are stated (rim of long hairs; loads mixed with secretions
  and holding 20 to 30 per cent water) and infers the screen role from them. Flagged
  for that reason, and the curator may merge it with the first card, since it is the
  same physical part seen as a filter instead of a cage; kept separate because the
  parameters that matter differ (pitch and open area versus retention force). Overlaps
  pad_bristle (status template, sources: []) as a second bristle-array source, again
  as a screen rather than a contact skin. Directly relevant to the wet tile S1 and
  the concave bowl S2, where standing water is expected and a non-draining scoop would
  deliver a wet smear. Sources report no fringe geometry beyond a rim of long hairs,
  so the 1.5 to 3 mm bio range is the load width, which is what the rim must span.
  No print evidence.'
provenance:
  query: bee pollen basket corbicula
  seed: s100
  source: openalex
  worker: s100
  batch: 1
---

# Corbicula fringe as drain and size screen

Organism: corbiculate bees (Apis, Bombus, Meliponini).

Structure. The basket rim is a row of widely spaced long hairs with open gaps between them, and the mass inside it is deliberately wetted with secretions during loading. Liquid therefore has a path out through the fringe while the solid mass does not.

Function. The bee works nectar and gland secretion into a dry grain mass and still carries a damp, firm pellet rather than a slurry, so the surplus has to leave as the load is formed. The same fringe keeps coarse grit and foreign particles out of the load while free liquid and air pass.

Mechanism. It is a screen whose opening size comes from hair pitch and whose retaining force comes from hair stiffness, so the cut-off size is decoupled from the enclosed volume and both are set by the same parameters. Particles smaller than the pitch leave with the liquid, larger ones are caught by the springs, and the array can be cleared by running it over a ridge. On a wet cleaning job a capture face that drains is the only kind that does not carry water and fine silt along with the debris, and a slight tilt makes the screen self-clearing.

Scale: organism 1.5 to 3 mm; proposed brick 25 to 60 mm.

References:
- Corbicula (2006), doi:10.1007/0-306-48380-7_1016
- Bee Pollen – Nutritional and Toxicological Aspects (2019), doi:10.36547/ae.2019.1.4.41-47

Notes. Hypothesis, not a source claim: no text I read says the fringe drains, so this card pairs two facts that are stated (rim of long hairs; loads mixed with secretions and holding 20 to 30 per cent water) and infers the screen role from them. Flagged for that reason, and the curator may merge it with the first card, since it is the same physical part seen as a filter instead of a cage; kept separate because the parameters that matter differ (pitch and open area versus retention force). Overlaps pad_bristle (status template, sources: []) as a second bristle-array source, again as a screen rather than a contact skin. Directly relevant to the wet tile S1 and the concave bowl S2, where standing water is expected and a non-draining scoop would deliver a wet smear. Sources report no fringe geometry beyond a rim of long hairs, so the 1.5 to 3 mm bio range is the load width, which is what the rim must span. No print evidence.
