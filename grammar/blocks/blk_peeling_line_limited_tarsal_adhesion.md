---
id: blk_peeling_line_limited_tarsal_adhesion
name: Peeling-line-limited tarsal adhesion
organism: Diabrotica virgifera virgifera (western corn rootworm, Chrysomelidae)
structure: The adhesive pads of all six legs are made of thin-film terminal elements
  - lanceolate, filamentous, spatulate and discoid setae - whose widths add up to
  a bank of separate contact lines rather than one solid area; males add ovoid patches
  of long spatulate and short mushroom-shaped setae on tarsomere 1 of the fore- and
  midlegs.
function: It attaches an agile beetle to soil, waxy host plants, non-host plants and
  the female's elytra and still lets it walk off quickly.
mechanism: Separation of these pads is a peel, so the load a foot can carry tracks
  the summed length of thin contact line - 11 mm in males, 10 mm in females across
  all six feet - and not the footprint area. Normalised by that peeling line the male
  patches sustain 0.9 N per metre against 0.2 N per metre for female pads, so the
  lever that matters is how much contact line a face packs per unit area and where
  the loaded patches sit. A printed wiping face should be a dense bank of thin fins
  or slit lamellae, each fin an independent peel front, with the denser, tougher elements
  placed where the grip actually loads.
bio_scale_mm:
- 10.0
- 11.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: total peeling line of all six pads
  min: 10
  max: 11
  unit: mm
  note: sum of all thin-film adhesive terminal widths, female to male
- name: attachment force per unit peeling line
  min: 0.2
  max: 0.9
  unit: N/mm
  note: recorded as N m-1 0.2 female and 0.9 male in the abstract; the metre-normalised
    values are 0.2 and 0.9 N/m as printed there, see notes
- name: fin or lamella thickness
  min: 0.4
  max: 0.8
  unit: mm
  note: proposed, one or two extrusion widths; no source value at print scale
- name: fin height
  min: 2
  max: 6
  unit: mm
  note: proposed compliance for a conforming peel front
- name: fin pitch
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; sets contact line per unit area, the metric the source measures
- name: pad coverage of tarsomere
  min: 30
  max: 40
  unit: '%'
  note: male disco-setae patches, Harmonia axyridis, Saitta 2025
references:
- doi: 10.1016/j.jinsphys.2025.104835
  arxiv: null
  title: Sexual dimorphism of tarsal structures and attachment forces in Diabrotica
    virgifera virgifera LeConte (Coleoptera, Chrysomelidae, Galerucinae).
  year: 2025
  resolved: true
- doi: 10.1038/s41598-021-87383-9
  arxiv: null
  title: Evidence for intermolecular forces involved in ladybird beetle tarsal setae
    adhesion
  year: 2021
  resolved: true
tags:
- adhere
- wipe
- brush
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_branched_setae_double_peel_release and blk_tendon_loaded_adhesive_tiles_with_peel
  already use peel release, and blk_infill_graded_tpu_friction_face already varies
  a printed face''s friction. The contribution here is a scoring metric a template
  can be optimised against - newtons of attachment per millimetre of contact line,
  measured as 0.9 versus 0.2 - plus the observation that peeling line, not area, is
  what the animal builds. Ambiguity to check before promoting: the Voigt 2025 abstract
  says ''overall peeling line of all adhesive pads of 1.1 cm and 1.0 cm'' and ''attachment
  force normalized by the total peeling line length (N m-1) in males (0.9) outperformed
  that of females (0.2)''; those two statements are mutually inconsistent by three
  orders of magnitude as unit-labelled, so I have carried the numbers verbatim and
  flagged the unit in parameters rather than resolving it. bio_scale_mm is the reported
  summed peeling line, which is why it is in the mm range unlike cards 1-3. print_scale_mm
  20-60 mm chosen as a whole finger face carrying the fin bank; my proposal, no printed
  version in the seed. Hosek: the peel mechanism itself is scale-independent, which
  is what makes this the most FDM-credible card of the five, but no source printed
  it. Hosoda 2021 cited for peeling being the low-energy detachment mode.'
provenance:
  query: beetle tarsal setae wet adhesion
  seed: g012
  source: s2
  worker: g012
  batch: 3
---

# Peeling-line-limited tarsal adhesion

Organism: Diabrotica virgifera virgifera (western corn rootworm, Chrysomelidae).

Structure. The adhesive pads of all six legs are made of thin-film terminal elements - lanceolate, filamentous, spatulate and discoid setae - whose widths add up to a bank of separate contact lines rather than one solid area; males add ovoid patches of long spatulate and short mushroom-shaped setae on tarsomere 1 of the fore- and midlegs.

Function. It attaches an agile beetle to soil, waxy host plants, non-host plants and the female's elytra and still lets it walk off quickly.

Mechanism. Separation of these pads is a peel, so the load a foot can carry tracks the summed length of thin contact line - 11 mm in males, 10 mm in females across all six feet - and not the footprint area. Normalised by that peeling line the male patches sustain 0.9 N per metre against 0.2 N per metre for female pads, so the lever that matters is how much contact line a face packs per unit area and where the loaded patches sit. A printed wiping face should be a dense bank of thin fins or slit lamellae, each fin an independent peel front, with the denser, tougher elements placed where the grip actually loads.

Scale: organism 10 to 11 mm; proposed brick 20 to 60 mm.

References:
- Sexual dimorphism of tarsal structures and attachment forces in Diabrotica virgifera virgifera LeConte (Coleoptera, Chrysomelidae, Galerucinae). (2025), doi:10.1016/j.jinsphys.2025.104835
- Evidence for intermolecular forces involved in ladybird beetle tarsal setae adhesion (2021), doi:10.1038/s41598-021-87383-9

Notes. Overlap: blk_branched_setae_double_peel_release and blk_tendon_loaded_adhesive_tiles_with_peel already use peel release, and blk_infill_graded_tpu_friction_face already varies a printed face's friction. The contribution here is a scoring metric a template can be optimised against - newtons of attachment per millimetre of contact line, measured as 0.9 versus 0.2 - plus the observation that peeling line, not area, is what the animal builds. Ambiguity to check before promoting: the Voigt 2025 abstract says 'overall peeling line of all adhesive pads of 1.1 cm and 1.0 cm' and 'attachment force normalized by the total peeling line length (N m-1) in males (0.9) outperformed that of females (0.2)'; those two statements are mutually inconsistent by three orders of magnitude as unit-labelled, so I have carried the numbers verbatim and flagged the unit in parameters rather than resolving it. bio_scale_mm is the reported summed peeling line, which is why it is in the mm range unlike cards 1-3. print_scale_mm 20-60 mm chosen as a whole finger face carrying the fin bank; my proposal, no printed version in the seed. Hosek: the peel mechanism itself is scale-independent, which is what makes this the most FDM-credible card of the five, but no source printed it. Hosoda 2021 cited for peeling being the low-energy detachment mode.
