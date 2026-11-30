---
id: blk_string_drawn_fdm_bristle_field
name: String-drawn FDM bristle field
organism: Mammalia guard hairs and Arthropoda setae (geometry analogue; the sources
  report a printer, not an organism)
structure: A field of slender cantilever strands that each anchor into the printed
  mat at their ends and stand free between anchors, made by letting the nozzle draw
  out a molten bead (stringing) instead of suppressing it, so the brush face comes
  from one filament print with no supports, insertions or new hardware. Strand diameter
  follows the extruded bead, free length follows the travel between anchors, and bundles
  of several strands are printed as one thicker bristle.
function: On an animal a hair or seta field sweeps particles off the body, spreads
  contact over a soft surface and gives directional tactile cues. As a brick it is
  a brush face that reaches into corners, gaps and concave surfaces and carries cleaning
  media, with stiffness selected per bristle instead of per print.
mechanism: 'Each strand is a slender cantilever, so lateral tip stiffness scales roughly
  with the fourth power of strand diameter and inversely with the cube of free length:
  a few millimetres of free length turns the same print from a scraping spine into
  a brushing hair. Side-by-side bundling raises load-carrying roughly linearly while
  each tip stays compliant, and post-processing (trimming, melting the tips, coating)
  shifts the array between soft wipe and stiff scrape.'
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence:
- upright soft strands, fibres and bristles printed by exploiting FDM stringing on
  a low-cost commodity filament printer, with design parameters for single strands
  and for hair bundles and a list of post-processing steps; the record I have does
  not name the filament, Laput 2015
- hair printed on an FDM machine from general PLA and from conductive and ferromagnetic
  iron-filled filaments, with printability of each filament validated, Kamata 2023
- soft FDM materials FilaFlex (TPU) and PLA-soft tested in tension and under load
  changes against common PLA, with the printed inner structure (air cavities that
  weaken adhesion between neighbouring deposited strands) correlated to mechanical
  properties and fatigue, Cakar 2021 (strand-level material evidence for cyclic brushing
  loads, not a bristle print)
other_print_evidence:
- FDM-printed hair planted and fixed into a soft two-part craft resin mat (the resin
  step is casting, not extrusion), Kamata 2023
actuation:
- passive
- host_jaw
parameters:
- name: bristle free length
  min: 3
  max: 25
  unit: mm
  note: scout estimate; sets the soft-brush to stiff-scrape transition (stiffness
    ~ 1/L^3)
- name: bristle diameter
  min: 0.4
  max: 2.0
  unit: mm
  note: around a 0.4 mm nozzle bead; a strung bead is thinner than a wall, so upper
    values need multiple passes or a bundle
- name: bristle pitch
  min: 1
  max: 8
  unit: mm
  note: estimate; must stay below the debris size the brush is meant to catch
- name: strands per tuft
  min: 1
  max: 6
  unit: count
  note: Laput 2015 name hair bundles as a design variable but give no numbers
- name: root mat thickness
  min: 2
  max: 6
  unit: mm
  note: estimate; holds strand roots against pull-out during a wipe stroke
- name: bristle tilt from pad normal
  min: 0
  max: 45
  unit: deg
  note: estimate; the tilt is what makes forward and backward friction differ
- name: inter-strand bond quality after cycling
  min: null
  max: null
  unit: null
  note: Cakar 2021 report air cavities between deposited strands and partial recovery
    by chemical after-treatment; a bristle field is all root fillet and layer bond,
    so this is the failure mode to watch
references:
- doi: 10.1145/2807442.2807484
  arxiv: null
  title: '3D Printed Hair: Fused Deposition Modeling of Soft Strands, Fibers, and
    Bristles'
  year: 2015
  resolved: true
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: 'Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair'
  year: 2023
  resolved: true
- doi: 10.1002/masy.202000203
  arxiv: null
  title: 3D Printing with Flexible Materials – Mechanical Properties and Material
    Fatigue
  year: 2021
  resolved: true
tags:
- brush
- wipe
- clean
- conform
- reach
confidence: 0.85
status: merged
restricted: false
notes: 'Overlaps the pad_bristle template and blk_tapered_rooted_hair_bristle_array,
  blk_long_span_bridged_brush_tuft, blk_angled_bristle_array_anisotropic and blk_thin_wall_pla_bristle_beats_soft_resin;
  what this card adds is the FDM route itself (stringing prints rooted bristles with
  no insertion step), which none of those bricks cite. Same paper is also in hits/p016.json,
  so if that worker cards Laput 2015, keep one copy and merge the Kamata and Cakar
  references into it. PROVENANCE: the p006.json entry for Laput 2015 has an empty
  abstract; the abstract text I used came from the sibling file experiments/scout/batch-03/hits/p016.json,
  which surfaced in a grep of the batch directory, and the title and DOI are identical,
  so I treated it as the same paper and read it in this session. print_scale_mm [30,
  80] is a fingertip-pad-to-finger brush face chosen by the gripper, not by the biology
  — no source in this seed gives a printed or biological dimension. bio_scale_mm and
  all parameter values except the bundle note are scout estimates, not sourced. High
  confidence for a PLA/TPU bristle face; low confidence for the tilt-anisotropy claim
  (no source measures friction asymmetry of printed bristles).'
provenance:
  query: 3D printed hair fused deposition modeling soft strands bristles
  seed: p006
  source: s2
  worker: p006
  batch: 3
---

# String-drawn FDM bristle field

Organism: Mammalia guard hairs and Arthropoda setae (geometry analogue; the sources report a printer, not an organism).

Structure. A field of slender cantilever strands that each anchor into the printed mat at their ends and stand free between anchors, made by letting the nozzle draw out a molten bead (stringing) instead of suppressing it, so the brush face comes from one filament print with no supports, insertions or new hardware. Strand diameter follows the extruded bead, free length follows the travel between anchors, and bundles of several strands are printed as one thicker bristle.

Function. On an animal a hair or seta field sweeps particles off the body, spreads contact over a soft surface and gives directional tactile cues. As a brick it is a brush face that reaches into corners, gaps and concave surfaces and carries cleaning media, with stiffness selected per bristle instead of per print.

Mechanism. Each strand is a slender cantilever, so lateral tip stiffness scales roughly with the fourth power of strand diameter and inversely with the cube of free length: a few millimetres of free length turns the same print from a scraping spine into a brushing hair. Side-by-side bundling raises load-carrying roughly linearly while each tip stays compliant, and post-processing (trimming, melting the tips, coating) shifts the array between soft wipe and stiff scrape.

Scale: organism 5 to 60 mm; proposed brick 30 to 80 mm.

FDM evidence:
- upright soft strands, fibres and bristles printed by exploiting FDM stringing on a low-cost commodity filament printer, with design parameters for single strands and for hair bundles and a list of post-processing steps; the record I have does not name the filament, Laput 2015
- hair printed on an FDM machine from general PLA and from conductive and ferromagnetic iron-filled filaments, with printability of each filament validated, Kamata 2023
- soft FDM materials FilaFlex (TPU) and PLA-soft tested in tension and under load changes against common PLA, with the printed inner structure (air cavities that weaken adhesion between neighbouring deposited strands) correlated to mechanical properties and fatigue, Cakar 2021 (strand-level material evidence for cyclic brushing loads, not a bristle print)

Other print evidence (not FDM):
- FDM-printed hair planted and fixed into a soft two-part craft resin mat (the resin step is casting, not extrusion), Kamata 2023

References:
- 3D Printed Hair: Fused Deposition Modeling of Soft Strands, Fibers, and Bristles (2015), doi:10.1145/2807442.2807484
- Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair (2023), doi:10.1145/3586182.3615823
- 3D Printing with Flexible Materials – Mechanical Properties and Material Fatigue (2021), doi:10.1002/masy.202000203

Notes. Overlaps the pad_bristle template and blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft, blk_angled_bristle_array_anisotropic and blk_thin_wall_pla_bristle_beats_soft_resin; what this card adds is the FDM route itself (stringing prints rooted bristles with no insertion step), which none of those bricks cite. Same paper is also in hits/p016.json, so if that worker cards Laput 2015, keep one copy and merge the Kamata and Cakar references into it. PROVENANCE: the p006.json entry for Laput 2015 has an empty abstract; the abstract text I used came from the sibling file experiments/scout/batch-03/hits/p016.json, which surfaced in a grep of the batch directory, and the title and DOI are identical, so I treated it as the same paper and read it in this session. print_scale_mm [30, 80] is a fingertip-pad-to-finger brush face chosen by the gripper, not by the biology — no source in this seed gives a printed or biological dimension. bio_scale_mm and all parameter values except the bundle note are scout estimates, not sourced. High confidence for a PLA/TPU bristle face; low confidence for the tilt-anisotropy claim (no source measures friction asymmetry of printed bristles).
