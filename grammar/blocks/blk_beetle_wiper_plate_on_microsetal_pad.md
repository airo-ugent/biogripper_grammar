---
id: blk_beetle_wiper_plate_on_microsetal_pad
name: Beetle wiper plate on microsetal pad
organism: Pachnoda marginata (Congo rose chafer), femoral apical 'membraneous plate'
  sliding over the tibial 'microsetal pad' across the dorsal gap of the foreleg femoro-tibial
  joint
structure: The apical edge of the dorsal femur is raised into a ledge bearing a membranous
  plate about 150 µm long and 450 µm wide, 35-40 µm thick at the base and roughly
  1 µm at its free edge, with a row of about 30 thick short spines just above it.
  Facing it, a 250 µm x 330 µm area of the tibial base is covered with small, very
  dense, semi-adjacent setae 20-50 µm long and 2-3 µm thick, all oriented distally.
function: 'The pair is a sliding seal over the dorsal gap of a digging joint: with
  plate and pad removed, significantly more metallic particles of every tested size
  reached the inside of the joint cavity, so it excludes debris and simultaneously
  wipes whatever lands on the bristles. The bristles also keep the particle away from
  the cuticle underneath, reducing stiction.'
mechanism: During extension the plate approaches the pad until the gap between them
  is only 30-100 µm, the smallest in that region, so the thin plate edge ploughs through
  the bristle tips and displaces every particle larger than that gap - the seal is
  a sized gate, not a tight fit. Because the pad setae lean in the direction of the
  plate's travel they fold aside instead of resisting it, giving a low-drag wipe.
  Particles held among the bristles touch only a small real area, so they are unstable
  and are easily pushed off by the passing lip.
bio_scale_mm:
- 0.15
- 0.45
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: seal_gap_mm
  min: 2
  max: 8
  unit: mm
  note: bio 30-100 µm at the narrowest; sets the debris-size cutoff of the printed
    seal
- name: lip_t_mm
  min: 0.4
  max: 0.8
  unit: mm
  note: bio free edge ~1 µm; printed floor 0.4 mm, so the tip is proportionally stiffer
    than the biological blade
- name: plate_base_t_mm
  min: 3
  max: 5
  unit: mm
  note: bio 35-40 µm at the base; the taper ratio edge/base is 0.03 in biology, ~0.1
    achievable in print
- name: sweep_len_mm
  min: 12
  max: 20
  unit: mm
  note: bio plate length 150 µm at ~90x
- name: seal_width_mm
  min: 20
  max: 40
  unit: mm
  note: bio plate width 450 µm; truncated to fit a fingertip brick
- name: bristle_h_mm
  min: 2
  max: 5
  unit: mm
  note: bio setae 20-50 µm
- name: bristle_d_mm
  min: 0.8
  max: 1.2
  unit: mm
  note: bio 2-3 µm; print floor 0.8 mm (stiffer than biology)
- name: bristle_rake_deg
  min: 20
  max: 60
  unit: deg
  note: setae co-directed with the sweep so the lip folds them rather than colliding
    with them
references:
- doi: 10.1038/s42003-022-03924-6
  arxiv: null
  title: 'Smart joints: auto-cleaning mechanism in the legs of beetles'
  year: 2022
  resolved: true
tags:
- wipe
- clean
- brush
- conform
confidence: 0.6
status: merged
restricted: false
notes: 'OVERLAP: pad_bristle - but as the *cleaned* side of a bristle field rather
  than the cleaning side, which none of its existing sources covers; secondarily tip_corner_scraper
  (thin compliant lip as the working edge). A brick copy is a soft TPU bristle field
  swept by a thin printed blade mounted on the moving counterpart, with the blade-to-tip
  gap dimensioned as the particle-size gate. MEASURED VALUES FROM THE SOURCE: plate
  150 µm long, ~450 µm wide, 35-40 µm thick at base, 1 µm at edge; ~30 spines in the
  ledge above it; pad 250 µm long x 330 µm wide; setae 20-50 µm long, 2-3 µm thick,
  dense semi-adjacent, oriented distally; gap 30-100 µm across the joint cycle; particles
  1-3, 2-5, 20-50 µm; 1000-1500 open/close cycles; penetration rate significantly
  higher with the devices removed for all particle sizes (paired t test, no effect
  size quoted). WHAT IT DOES AND DOES NOT DO MECHANICALLY: it filters by gap size
  and sweeps oversized particles off a brush with almost no relative sliding force
  because the bristles lean with the stroke; it does not scrape hard deposits, does
  not seal against liquids, and does nothing unless the counterpart moves. GEOMETRIC-SIMILARITY
  CAVEAT (weakness I could not avoid): at the single scale factor of ~90x the 1 µm
  edge becomes 0.09 mm and the 2-3 µm bristles 0.2-0.3 mm, both below FDM limits,
  so I floored them at 0.4 mm and 0.8 mm - the printed lip and bristles will be proportionally
  stiffer and the gate will be defined by the gap, not by the tip thickness. No force
  or stiffness measurement exists in the source. FDM: nothing printed. No instruction-like
  text in the fetched file apart from the pipeline banner.'
provenance:
  query: insect grooming compound eye cleaning leg
  seed: a02
  source: s2
  worker: a02
  batch: 5
---

# Beetle wiper plate on microsetal pad

Organism: Pachnoda marginata (Congo rose chafer), femoral apical 'membraneous plate' sliding over the tibial 'microsetal pad' across the dorsal gap of the foreleg femoro-tibial joint.

Structure. The apical edge of the dorsal femur is raised into a ledge bearing a membranous plate about 150 µm long and 450 µm wide, 35-40 µm thick at the base and roughly 1 µm at its free edge, with a row of about 30 thick short spines just above it. Facing it, a 250 µm x 330 µm area of the tibial base is covered with small, very dense, semi-adjacent setae 20-50 µm long and 2-3 µm thick, all oriented distally.

Function. The pair is a sliding seal over the dorsal gap of a digging joint: with plate and pad removed, significantly more metallic particles of every tested size reached the inside of the joint cavity, so it excludes debris and simultaneously wipes whatever lands on the bristles. The bristles also keep the particle away from the cuticle underneath, reducing stiction.

Mechanism. During extension the plate approaches the pad until the gap between them is only 30-100 µm, the smallest in that region, so the thin plate edge ploughs through the bristle tips and displaces every particle larger than that gap - the seal is a sized gate, not a tight fit. Because the pad setae lean in the direction of the plate's travel they fold aside instead of resisting it, giving a low-drag wipe. Particles held among the bristles touch only a small real area, so they are unstable and are easily pushed off by the passing lip.

Scale: organism 0.15 to 0.45 mm; proposed brick 15 to 35 mm.

References:
- Smart joints: auto-cleaning mechanism in the legs of beetles (2022), doi:10.1038/s42003-022-03924-6

Notes. OVERLAP: pad_bristle - but as the *cleaned* side of a bristle field rather than the cleaning side, which none of its existing sources covers; secondarily tip_corner_scraper (thin compliant lip as the working edge). A brick copy is a soft TPU bristle field swept by a thin printed blade mounted on the moving counterpart, with the blade-to-tip gap dimensioned as the particle-size gate. MEASURED VALUES FROM THE SOURCE: plate 150 µm long, ~450 µm wide, 35-40 µm thick at base, 1 µm at edge; ~30 spines in the ledge above it; pad 250 µm long x 330 µm wide; setae 20-50 µm long, 2-3 µm thick, dense semi-adjacent, oriented distally; gap 30-100 µm across the joint cycle; particles 1-3, 2-5, 20-50 µm; 1000-1500 open/close cycles; penetration rate significantly higher with the devices removed for all particle sizes (paired t test, no effect size quoted). WHAT IT DOES AND DOES NOT DO MECHANICALLY: it filters by gap size and sweeps oversized particles off a brush with almost no relative sliding force because the bristles lean with the stroke; it does not scrape hard deposits, does not seal against liquids, and does nothing unless the counterpart moves. GEOMETRIC-SIMILARITY CAVEAT (weakness I could not avoid): at the single scale factor of ~90x the 1 µm edge becomes 0.09 mm and the 2-3 µm bristles 0.2-0.3 mm, both below FDM limits, so I floored them at 0.4 mm and 0.8 mm - the printed lip and bristles will be proportionally stiffer and the gate will be defined by the gap, not by the tip thickness. No force or stiffness measurement exists in the source. FDM: nothing printed. No instruction-like text in the fetched file apart from the pipeline banner.
