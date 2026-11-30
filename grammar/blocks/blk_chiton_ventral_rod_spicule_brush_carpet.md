---
id: blk_chiton_ventral_rod_spicule_brush_carpet
name: Chiton ventral rod-spicule brush carpet
organism: Rhyssoplax canariensis (chiton; Chitonidae, subfamily Chitoninae)
structure: 'Beneath the large dorsal hook scales, the ventral face of the girdle carries
  its own separate scale generation: simple rod-like mineralised spicules ca. 20 um
  in diameter and 100-300 um long, packed into a complete and uniform carpet. Every
  rod lies with its long axis radial, pointing away from the animal''s geometric centre.'
function: The source describes the coverage but assigns the ventral rods no separate
  function; in a chiton the girdle underside is the surface that presses, slides and
  seals against the rock. At minimum it is the finer second layer of a two-layer armour,
  backed by a stiffer tile layer above.
mechanism: 'Stiff rods cantilevered in a soft mat make an anisotropic nap: compliant
  along the rod line, load-spreading and grit-excluding across it, with the radial
  alignment matching the direction in which the girdle bends and grows outward. Small
  cracks observed in individual rods show they take repeated point loads. Treves 2003
  found girdle spicules of the same kind varying widely in shape, density and crystal
  order even within one animal (aragonite crystals aligned within +/-15 degrees in
  one spicule type, random in another), which reads as a cheap, disposable armour
  texture rather than a precision part.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 10.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: rod diameter (biology)
  min: 0.02
  max: 0.02
  unit: mm
  note: ca. 20 um ventral scale diameter
- name: rod length (biology)
  min: 0.1
  max: 0.3
  unit: mm
  note: 100-300 um ventral scale length
- name: printed rod diameter
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed; at or above one nozzle width for a self-supporting cantilever
- name: printed rod length
  min: 2
  max: 6
  unit: mm
  note: proposed; keeps aspect ratio near the biological 5-15 so the nap bends rather
    than braces
- name: rod axis orientation
  min: 0
  max: 360
  unit: deg
  note: radially aligned in the animal; a template could sweep the fan to set the
    anisotropy direction
- name: carpet coverage
  min: 1
  max: 1
  unit: ratio
  note: reported as complete and uniform coverage of the ventral surface, i.e. no
    gaps
- name: rod-to-tile stiffness stack
  min: 1
  max: 3
  unit: layer
  note: dorsal hook scales / fibrous mat / ventral rods - the nap is one of three
    layers in a 0.11-0.5 mm sandwich
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
- doi: 10.1002/hlca.200390096
  arxiv: null
  title: Aragonite Formation in the Chiton (Mollusca) Girdle
  year: 2003
  resolved: true
tags:
- brush
- clean
- conform
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: pad_bristle family (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft),
  blk_backward_raked_setae_anchor_band and blk_mosquito_larval_ventral_comb_scales
  (a ventral comb of aligned rods), blk_actively_retractable_setae_friction_gate.
  Distinctive here: the nap is a second mineral generation on the opposite face of
  an armoured skin, all rods radially aligned, so the useful transfer is a brush layer
  under a scale pad rather than another top-surface bristle array. No print evidence
  at all for this element (empty lists). Caveat: the source gives the rod dimensions
  but no function, so the mechanism paragraph is partly my reading, with the crack
  observation quoted as reported and not interpreted. Note the FDM limit - a 0.4 mm
  rod at 6 mm is print-capable but the biological 20:0.1 um rod is not, so the brick
  reproduces the anisotropy, not the element size.'
provenance:
  query: chiton girdle scales
  seed: b036
  source: openalex
  worker: b036
  batch: 3
---

# Chiton ventral rod-spicule brush carpet

Organism: Rhyssoplax canariensis (chiton; Chitonidae, subfamily Chitoninae).

Structure. Beneath the large dorsal hook scales, the ventral face of the girdle carries its own separate scale generation: simple rod-like mineralised spicules ca. 20 um in diameter and 100-300 um long, packed into a complete and uniform carpet. Every rod lies with its long axis radial, pointing away from the animal's geometric centre.

Function. The source describes the coverage but assigns the ventral rods no separate function; in a chiton the girdle underside is the surface that presses, slides and seals against the rock. At minimum it is the finer second layer of a two-layer armour, backed by a stiffer tile layer above.

Mechanism. Stiff rods cantilevered in a soft mat make an anisotropic nap: compliant along the rod line, load-spreading and grit-excluding across it, with the radial alignment matching the direction in which the girdle bends and grows outward. Small cracks observed in individual rods show they take repeated point loads. Treves 2003 found girdle spicules of the same kind varying widely in shape, density and crystal order even within one animal (aragonite crystals aligned within +/-15 degrees in one spicule type, random in another), which reads as a cheap, disposable armour texture rather than a precision part.

Scale: organism 2 to 20 mm; proposed brick 10 to 50 mm.

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0
- Aragonite Formation in the Chiton (Mollusca) Girdle (2003), doi:10.1002/hlca.200390096

Notes. Overlap: pad_bristle family (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft), blk_backward_raked_setae_anchor_band and blk_mosquito_larval_ventral_comb_scales (a ventral comb of aligned rods), blk_actively_retractable_setae_friction_gate. Distinctive here: the nap is a second mineral generation on the opposite face of an armoured skin, all rods radially aligned, so the useful transfer is a brush layer under a scale pad rather than another top-surface bristle array. No print evidence at all for this element (empty lists). Caveat: the source gives the rod dimensions but no function, so the mechanism paragraph is partly my reading, with the crack observation quoted as reported and not interpreted. Note the FDM limit - a 0.4 mm rod at 6 mm is print-capable but the biological 20:0.1 um rod is not, so the brick reproduces the anisotropy, not the element size.
