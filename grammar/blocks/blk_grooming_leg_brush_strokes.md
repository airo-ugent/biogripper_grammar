---
id: blk_grooming_leg_brush_strokes
name: Grooming leg brush strokes
organism: Drosophila melanogaster and other Diptera (flies); locusts use the same
  leg-as-tool
structure: The metathoracic legs are raised and driven over the wings, abdomen and
  dorsum as a pair of bristled brushes, the tibia and tarsus carrying the setae that
  comb the surface. In other orders the same tool is a spined leg swept across the
  body, as in the mantis femoral brush.
function: It removes dust particles, fungal spores and adsorbed odour molecules from
  the cuticle and from sensory organs, which the review links to olfactory resolution,
  flight surface smoothness and the adhesion of the tarsi. In social insects the same
  strokes shorten the contact time of a pathogen on the body.
mechanism: 'A stroke is a rake: the bristles are driven backwards through the target
  so particles are combed off and left on the leg or dropped onto the substrate instead
  of being smeared flat. Grooming intensity in decapitated flies rose dose-dependently
  with the stimulus (dead E. coli, LPS, quinine), so the animal grades effort to contamination
  level. Removal per bout is partial - the reviewed evidence puts it near 13 percent
  of a topically applied dose - so the mechanism is many short repeated strokes, not
  one pass.'
bio_scale_mm:
- 1.5
- 3.5
print_scale_mm:
- 18.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle height
  min: 1.5
  max: 3.0
  unit: mm
  note: no source value; coarse floor for a self-supporting FDM bristle in TPU (fly
    setae are micrometres)
- name: bristle pitch
  min: 2.0
  max: 5.0
  unit: mm
  note: no source value; spacing that lets a captured particle lodge between bristles
    rather than bridge them
- name: bristle base diameter
  min: 1.2
  max: 2.4
  unit: mm
  note: no source value; set by 0.4 mm nozzle plus cantilever strength
- name: bristle backswept rake angle
  min: 20
  max: 45
  unit: deg
  note: asymmetry is what makes one direction a rake and the return an easy slip (Bullock
    2010 for setal asymmetry)
- name: brush patch length
  min: 12
  max: 30
  unit: mm
  note: one sweep on a fingertip brick
- name: brush patch width
  min: 8
  max: 20
  unit: mm
  note: proposed
- name: strokes per cleaning bout
  min: 2
  max: 12
  unit: count
  note: 'control, not geometric: bouts were scored as sequences in a 3 min window
    (Yanagawa 2014)'
references:
- doi: 10.3390/insects4040609
  arxiv: null
  title: Grooming Behavior as a Mechanism of Insect Disease Defense
  year: 2013
  resolved: true
- doi: 10.3389/fnbeh.2014.00254
  arxiv: null
  title: Hygienic grooming is induced by contact chemicals in Drosophila melanogaster
  year: 2014
  resolved: true
tags:
- brush
- wipe
- clean
- capture
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: pad_bristle (family tip, status template, no source card yet) - this
  is the sweep-and-transfer variant; the bristle-and-comb seeds s081-s096 will bring
  the same anatomy from the array side, so the curator should merge. Sizes are NOT
  reported in either source: 1.5-3.5 mm is my estimate for the metathoracic leg of
  a 2-3 mm fly. Print size chosen as a fingertip brush patch (a deliberate ~10x scale-up
  of the leg, bounded by the 5-150 mm brick range and by a sweep long enough to cover
  a tile face), not a scale model. No source printed this, hence empty evidence lists.
  Doubt: the ''efficiency'' half of the seed is thin - the only quantified removal
  I found is 13 percent of a fenvalerate dose removed by grooming houseflies, plus
  a qualitative SEM showing groomed termite abdomen free of conidia; no per-stroke
  particle counts. Also: the mantis keeps running eye-cleaning strokes after its femoral
  brush is surgically removed, so the biology is open-loop and gives no evidence that
  the brush reports how much it captured.'
provenance:
  query: dust removal insect cuticle grooming efficiency
  seed: s112
  source: openalex
  worker: s112
  batch: 1
---

# Grooming leg brush strokes

Organism: Drosophila melanogaster and other Diptera (flies); locusts use the same leg-as-tool.

Structure. The metathoracic legs are raised and driven over the wings, abdomen and dorsum as a pair of bristled brushes, the tibia and tarsus carrying the setae that comb the surface. In other orders the same tool is a spined leg swept across the body, as in the mantis femoral brush.

Function. It removes dust particles, fungal spores and adsorbed odour molecules from the cuticle and from sensory organs, which the review links to olfactory resolution, flight surface smoothness and the adhesion of the tarsi. In social insects the same strokes shorten the contact time of a pathogen on the body.

Mechanism. A stroke is a rake: the bristles are driven backwards through the target so particles are combed off and left on the leg or dropped onto the substrate instead of being smeared flat. Grooming intensity in decapitated flies rose dose-dependently with the stimulus (dead E. coli, LPS, quinine), so the animal grades effort to contamination level. Removal per bout is partial - the reviewed evidence puts it near 13 percent of a topically applied dose - so the mechanism is many short repeated strokes, not one pass.

Scale: organism 1.5 to 3.5 mm; proposed brick 18 to 40 mm.

References:
- Grooming Behavior as a Mechanism of Insect Disease Defense (2013), doi:10.3390/insects4040609
- Hygienic grooming is induced by contact chemicals in Drosophila melanogaster (2014), doi:10.3389/fnbeh.2014.00254

Notes. Overlap: pad_bristle (family tip, status template, no source card yet) - this is the sweep-and-transfer variant; the bristle-and-comb seeds s081-s096 will bring the same anatomy from the array side, so the curator should merge. Sizes are NOT reported in either source: 1.5-3.5 mm is my estimate for the metathoracic leg of a 2-3 mm fly. Print size chosen as a fingertip brush patch (a deliberate ~10x scale-up of the leg, bounded by the 5-150 mm brick range and by a sweep long enough to cover a tile face), not a scale model. No source printed this, hence empty evidence lists. Doubt: the 'efficiency' half of the seed is thin - the only quantified removal I found is 13 percent of a fenvalerate dose removed by grooming houseflies, plus a qualitative SEM showing groomed termite abdomen free of conidia; no per-stroke particle counts. Also: the mantis keeps running eye-cleaning strokes after its femoral brush is surgically removed, so the biology is open-loop and gives no evidence that the brush reports how much it captured.
