---
id: blk_metal_doped_hard_edge_compliant_base
name: Metal-doped hard edge, compliant base
organism: 'Chewing insects: Hymenoptera, Acrididae locusts, Cerambycidae beetle larvae,
  Spodoptera frugiperda (fall armyworm) larvae'
structure: The cutting edge is a narrow band of heavily sclerotised cuticle that X-ray
  microanalysis shows can carry up to about 10 percent wt/wt zinc or manganese, while
  the same mandible is softer and more flexible toward its base. Nanoindentation across
  one larval mandible finds hardness and stiffness peaking at the cutting edge and
  falling basally.
function: 'Keeps a wear-resistant edge on a tool that is otherwise a tough polymer,
  and absorbs shock at the mount so the hard tip does not fracture. Zinc enrichment
  is ecological, not fixed: larvae reared on phytolith-rich hosts (maize, oat, rice)
  build harder, more zinc-rich mandibles and wear less than larvae on weakly-defended
  plants.'
mechanism: Hardness comes from local chemistry (higher chitin-protein crosslink density
  plus transition-metal ions) rather than from shape, and it is graded continuously
  into the softer body, which also avoids the sharp interface from which a thin hard
  veneer would delaminate. The stiff edge keeps the cutting-edge radius small under
  load; the compliant base trades a little sharpness for survival of impact.
bio_scale_mm:
- 0.5
- 6.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: metal_content_at_edge
  min: 0
  max: 10
  unit: wt%
  note: zinc or manganese in hymenopteran mandible and ovipositor cuticle (Quicke
    et al.); not printable, kept as the biological benchmark
- name: hardened_band_width
  min: 0.2
  max: 1.5
  unit: mm
  note: the zone where hardness peaks; printed as an insert or a dense skin
- name: edge_to_base_hardness_ratio
  min: 2
  max: 10
  unit: x
  note: direction and 'pronounced' magnitude from nanoindentation; the fetched abstract
    gives no ratio, so the span is a print target
- name: gradient_length
  min: 2
  max: 12
  unit: mm
  note: distance over which stiffness falls from edge to mount; a continuous ramp,
    not a step
- name: edge_radius_serviced
  min: 150
  max: 800
  unit: um
  note: radius the stiff edge must hold during use; grows as wear sets in
- name: skin_wall_count
  min: 2
  max: 6
  unit: perimeters
  note: 'FDM lever for the hard shell: perimeters of stiff filament over a low-infill
    compliant core'
references:
- doi: 10.1006/zjls.1997.0146
  arxiv: null
  title: Manganese and zinc in the ovipositors and mandibles of hymenopterous insects
  year: 1998
  resolved: true
- doi: 10.60893/figshare.bip.c.8691943
  arxiv: null
  title: Mandibular mechanical properties and material composition in a generalist
    pest insect feeding on different host plants
  year: 2026
  resolved: true
- doi: 10.64898/2026.06.12.731969
  arxiv: null
  title: Nanomechanics of Mandible Wear in Insects
  year: 2026
  resolved: true
- doi: 10.1098/rsfs.2023.0069
  arxiv: null
  title: Desert locusts (Schistocerca gregaria) feed with self-sharpening, scissor-like
    mandibles
  year: 2024
  resolved: true
tags:
- scrape
- wipe
- clean
- stiffen
confidence: 0.65
status: verified
restricted: false
notes: 'The transferable rule is conditional material selection: Quicke et al. find
  no metals at all in species that penetrate soft substrates or make no holes, so
  a brick library should carry a hard-edged variant and an all-compliant variant rather
  than one blade. Printed as hard-PETG or rigid-TPU edge skin over a compliant TPU
  core (two extruders), or monolithically by grading infill density and raster angle;
  the intra-specific host-plant effect is a useful warning that a printed edge''s
  duty must be matched to the substrate. bio_scale_mm spans the mandibles of the cited
  species and is inferred, not reported. The Spodoptera source is a Figshare DOI from
  the search hit; it is a conference-style record, so re-check it before promotion.
  No FDM or other print of this mechanism in any source.'
provenance:
  query: insect mandible cutting edge wear
  seed: s076
  source: openalex
  worker: s076
  batch: 1
---

# Metal-doped hard edge, compliant base

Organism: Chewing insects: Hymenoptera, Acrididae locusts, Cerambycidae beetle larvae, Spodoptera frugiperda (fall armyworm) larvae.

Structure. The cutting edge is a narrow band of heavily sclerotised cuticle that X-ray microanalysis shows can carry up to about 10 percent wt/wt zinc or manganese, while the same mandible is softer and more flexible toward its base. Nanoindentation across one larval mandible finds hardness and stiffness peaking at the cutting edge and falling basally.

Function. Keeps a wear-resistant edge on a tool that is otherwise a tough polymer, and absorbs shock at the mount so the hard tip does not fracture. Zinc enrichment is ecological, not fixed: larvae reared on phytolith-rich hosts (maize, oat, rice) build harder, more zinc-rich mandibles and wear less than larvae on weakly-defended plants.

Mechanism. Hardness comes from local chemistry (higher chitin-protein crosslink density plus transition-metal ions) rather than from shape, and it is graded continuously into the softer body, which also avoids the sharp interface from which a thin hard veneer would delaminate. The stiff edge keeps the cutting-edge radius small under load; the compliant base trades a little sharpness for survival of impact.

Scale: organism 0.5 to 6 mm; proposed brick 15 to 45 mm.

References:
- Manganese and zinc in the ovipositors and mandibles of hymenopterous insects (1998), doi:10.1006/zjls.1997.0146
- Mandibular mechanical properties and material composition in a generalist pest insect feeding on different host plants (2026), doi:10.60893/figshare.bip.c.8691943
- Nanomechanics of Mandible Wear in Insects (2026), doi:10.64898/2026.06.12.731969
- Desert locusts (Schistocerca gregaria) feed with self-sharpening, scissor-like mandibles (2024), doi:10.1098/rsfs.2023.0069

Notes. The transferable rule is conditional material selection: Quicke et al. find no metals at all in species that penetrate soft substrates or make no holes, so a brick library should carry a hard-edged variant and an all-compliant variant rather than one blade. Printed as hard-PETG or rigid-TPU edge skin over a compliant TPU core (two extruders), or monolithically by grading infill density and raster angle; the intra-specific host-plant effect is a useful warning that a printed edge's duty must be matched to the substrate. bio_scale_mm spans the mandibles of the cited species and is inferred, not reported. The Spodoptera source is a Figshare DOI from the search hit; it is a conference-style record, so re-check it before promotion. No FDM or other print of this mechanism in any source.
