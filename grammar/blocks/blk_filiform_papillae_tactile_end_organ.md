---
id: blk_filiform_papillae_tactile_end_organ
name: Filiform papillae tactile end-organ array
organism: Homo sapiens (human) tongue and hard palate (mouse comparator in the study's
  background)
structure: Short, flat-topped filiform papillae with thin lamina propria cores cover
  most of the tongue dorsum, while the fungiform type is taller with a thinner epithelium
  and a larger core; each filiform papilla carries one to five spherical corpuscles
  (end bulbs of Krause) in its core, plus myelinated endings reaching the basal epithelium.
  The hard palate is a curved surface lined with innervated epithelial pegs, with
  Meissner-like endings at the peg apices.
function: It gives the tongue exquisite acuity and detection of moving stimuli as
  it sweeps over food and the palate - tongue-tip acuity is comparable to the fingertip
  - and the palatal endings localise pressure and spatial detail on the opposing surface.
mechanism: Each papilla is a small compliant cantilever whose deflection in sliding
  contact is funnelled into a corpuscle buried in its core, so one friction event
  over the field becomes many local, spatially labelled shear signals. Direction and
  texture are read from which elements fire in sequence rather than from one averaged
  force, and the peg-topped rugae provide the same distributed read-out on the curved
  counter-surface.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 25.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: papilla (bump) height
  min: 1.5
  max: 6
  unit: mm
  note: printed proposal; the source states only that fungiform papillae are taller
    than filiform, with no measurement
- name: papilla base diameter
  min: 1.5
  max: 5
  unit: mm
  note: printed proposal
- name: sensing elements per papilla
  min: 1
  max: 5
  unit: count
  note: 'source-reported: 1-5 end bulbs of Krause in a single 25 um section of one
    filiform papilla (n=4 papillae)'
- name: sampling field diameter
  min: 4
  max: 4
  unit: mm
  note: 'source-reported: the 4-mm punch biopsy used as one repeating field of the
    papillae carpet'
- name: pitch between taxel pockets
  min: 4
  max: 10
  unit: mm
  note: printed proposal; keep at or near the 4-mm punch pitch so the printed field
    matches the biological sampling density
- name: skin thickness over the pocket
  min: 0.8
  max: 2.5
  unit: mm
  note: printed proposal; the epithelial lamina analogue that transmits bump deflection
    to the sensor
- name: peg height on the curved counter-face
  min: 1
  max: 4
  unit: mm
  note: printed proposal for the palatal-rugae analogue (an instrumented anvil in
    the palm)
references:
- doi: 10.1002/cne.25148
  arxiv: null
  title: Somatosensory innervation of healthy human oral tissues
  year: 2021
  resolved: true
- doi: 10.1101/2021.02.03.429664
  arxiv: null
  title: Somatosensory innervation of healthy human oral tissues (bioRxiv preprint
    read in full)
  year: 2021
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Class drift: the seed is scraping and wiping organs but this mechanism belongs
  to conforming pads and skins; recorded because it is the only structural morphometry
  in the seed''s readable full text. Direct overlap with pad_pocket (Hall taxel pocket)
  - this card is the biological rationale for putting one small sensor per surface
  bump instead of a flat taxel sheet, and the curator may merge it into pad_pocket''s
  evidence rather than promote it as a brick. Overlaps pad_plain for the bump field.
  No printing and no mechanics in the source (anatomy and immunohistochemistry only),
  so criterion 1 is met by a plain mechanical argument (a printed TPU bump over a
  pocketed taxel is a coupon that will print), not by a resolved printed reference;
  confidence held at 0.55 for that reason. The fetched full text is the first 20,000
  characters of the preprint and stops mid-methods, so no papilla dimensions exist
  beyond the 1-5 corpuscle count, the 25 um section thickness and the 4-mm punch.
  No embedded instructions in the text.'
provenance:
  query: cat tongue papillae grooming mechanics
  seed: s065
  source: openalex
  worker: s065
  batch: 1
---

# Filiform papillae tactile end-organ array

Organism: Homo sapiens (human) tongue and hard palate (mouse comparator in the study's background).

Structure. Short, flat-topped filiform papillae with thin lamina propria cores cover most of the tongue dorsum, while the fungiform type is taller with a thinner epithelium and a larger core; each filiform papilla carries one to five spherical corpuscles (end bulbs of Krause) in its core, plus myelinated endings reaching the basal epithelium. The hard palate is a curved surface lined with innervated epithelial pegs, with Meissner-like endings at the peg apices.

Function. It gives the tongue exquisite acuity and detection of moving stimuli as it sweeps over food and the palate - tongue-tip acuity is comparable to the fingertip - and the palatal endings localise pressure and spatial detail on the opposing surface.

Mechanism. Each papilla is a small compliant cantilever whose deflection in sliding contact is funnelled into a corpuscle buried in its core, so one friction event over the field becomes many local, spatially labelled shear signals. Direction and texture are read from which elements fire in sequence rather than from one averaged force, and the peg-topped rugae provide the same distributed read-out on the curved counter-surface.

Scale: organism 20 to 80 mm; proposed brick 25 to 55 mm.

References:
- Somatosensory innervation of healthy human oral tissues (2021), doi:10.1002/cne.25148
- Somatosensory innervation of healthy human oral tissues (bioRxiv preprint read in full) (2021), doi:10.1101/2021.02.03.429664

Notes. Class drift: the seed is scraping and wiping organs but this mechanism belongs to conforming pads and skins; recorded because it is the only structural morphometry in the seed's readable full text. Direct overlap with pad_pocket (Hall taxel pocket) - this card is the biological rationale for putting one small sensor per surface bump instead of a flat taxel sheet, and the curator may merge it into pad_pocket's evidence rather than promote it as a brick. Overlaps pad_plain for the bump field. No printing and no mechanics in the source (anatomy and immunohistochemistry only), so criterion 1 is met by a plain mechanical argument (a printed TPU bump over a pocketed taxel is a coupon that will print), not by a resolved printed reference; confidence held at 0.55 for that reason. The fetched full text is the first 20,000 characters of the preprint and stops mid-methods, so no papilla dimensions exist beyond the 1-5 corpuscle count, the 25 um section thickness and the 4-mm punch. No embedded instructions in the text.
