---
id: blk_duck_tongue_papillae_filter_brush
name: Duck tongue papillae filter brush
organism: Anas platyrhynchos f. domestica (domestic duck)
structure: 'The dorso-lateral tongue carries a two-tier keratinised crop: 14 pairs
  of flattened, jagged-edged small conical papillae in the rostral body angled 40-45
  degrees down and back, then 6 pairs of larger cones behind them (four shaped like
  a fountain-pen nib with a concave caudal face, two with frayed tips) angled 20-30
  degrees, with a dense brush of much finer filiform papillae growing up between and
  over both tiers.'
function: With the bill lamellae it makes up the filtration apparatus, holding water-borne
  food against the palate so it cannot wash back out of the sides of the bill during
  pumping, and the same crop grips and manipulates solid food during grazing and pecking.
mechanism: 'Hierarchical filtering: the coarse cones carry the structural load and
  set the aperture, while the fine filiform brush between them multiplies the surface
  area and catches what the coarse tier passes, so the effective cutoff is finer than
  the spacing of the big plates. Every element leans caudally, making the array a
  one-way brush - material moves throatward easily and resists being carried back
  out, the anisotropic-friction trick also used by ventral snake scales. The papillae
  stand in orthokeratinised epithelium about 0.229 mm thick (keratin layer 0.076 mm)
  that is lifted on a compliant fat cushion over the entoglossum, so the array presses
  into the palate and seals locally instead of bridging over it.'
bio_scale_mm:
- 16.0
- 49.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: small_conical_pairs
  min: 14
  max: null
  unit: pairs
  note: count in the rostral body of the domestic duck tongue; the fetched text gives
    counts, not a range
- name: large_conical_pairs
  min: 6
  max: null
  unit: pairs
  note: count in the caudal body; four nib-shaped then two frayed
- name: papilla_rake_angle_deg
  min: 20
  max: 45
  unit: deg
  note: small conical papillae 40-45 degrees to the lingual body, large conical 20-30
    degrees
- name: gland_opening_spacing_mm
  min: 0.9
  max: 1.8
  unit: mm
  note: pitch of the 16-18 linearly arranged rostral lingual gland openings on the
    lateral surface; the only measured element pitch on the tongue in the fetched
    text
- name: filiform_brush_pitch_mm
  min: null
  max: null
  unit: mm
  note: not reported; filiform papillae are described only as a dense covering, and
    their height/width means are in the truncated part of the fetched text
- name: keratinised_skin_mm
  min: 0.076
  max: 0.229
  unit: mm
  note: mean keratin layer within mean orthokeratinised epithelium height
- name: papilla_field_width_mm
  min: 16
  max: 18
  unit: mm
  note: width of the tongue body that carries the crop
- name: print_bristle_dia_mm
  min: 0.6
  max: 1.2
  unit: mm
  note: print-side proposal for the coarse analog of the filiform tier, from grammar/bricks/pad_bristle.yaml
references:
- doi: 10.1007/s00435-016-0302-2
  arxiv: null
  title: 'Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos
    f. domestica, Anatidae): LM and SEM study'
  year: 2016
  resolved: true
tags:
- capture
- brush
- conform
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: strongest candidate source for the empty pad_bristle brick (insect
  grooming setae and combs, same tip family, wet/flow duty instead of dry grooming)
  and mechanically analogous to blk_snake_scale / pad_scales through the backward
  rake, but here the anisotropy transports captured debris and filters a fluid rather
  than generating drag for locomotion. print_scale_mm [12, 30] keeps the brick inside
  the existing pad length band (grammar/bricks/pad_bristle.yaml length_mm 8-30) so
  a template can share the pad family ports; the biological field is 16-18 mm wide
  by about 49 mm long, so the printed version is a partial-width patch at 1:1 scale,
  not a downscaled tongue. Printability argument: the coarse tier (flattened jagged
  plates at 20-45 degrees rake) is ordinary TPU overhang work below the 50 degree
  max_overhang_deg limit if printed bristles-up, and the 0.076 mm keratin layer cannot
  be reproduced - a 0.8-1.2 mm skin with printed-in compliance (lattice back or thin
  wall) stands in for both the skin and the fat cushion. Doubts: the fine filiform
  tier is the part that does the finest capture and is below FDM resolution, so a
  printed brick reproduces the one-way transport and the coarse straining but only
  approximates the fine cutoff; counts and angles come from eight tongues of one domestic
  breed (six-month-old females), so treat them as one-species values, and the paper''s
  own abstract states that grazing and filter-feeding structures compete, so a brick
  tuned for capture is a poorer dry gripper. No printed version in any source read.
  No embedded instructions found beyond the fetcher''s banner line.'
provenance:
  query: duck bill lamellae filter feeding
  seed: s104
  source: openalex
  worker: s104
  batch: 1
---

# Duck tongue papillae filter brush

Organism: Anas platyrhynchos f. domestica (domestic duck).

Structure. The dorso-lateral tongue carries a two-tier keratinised crop: 14 pairs of flattened, jagged-edged small conical papillae in the rostral body angled 40-45 degrees down and back, then 6 pairs of larger cones behind them (four shaped like a fountain-pen nib with a concave caudal face, two with frayed tips) angled 20-30 degrees, with a dense brush of much finer filiform papillae growing up between and over both tiers.

Function. With the bill lamellae it makes up the filtration apparatus, holding water-borne food against the palate so it cannot wash back out of the sides of the bill during pumping, and the same crop grips and manipulates solid food during grazing and pecking.

Mechanism. Hierarchical filtering: the coarse cones carry the structural load and set the aperture, while the fine filiform brush between them multiplies the surface area and catches what the coarse tier passes, so the effective cutoff is finer than the spacing of the big plates. Every element leans caudally, making the array a one-way brush - material moves throatward easily and resists being carried back out, the anisotropic-friction trick also used by ventral snake scales. The papillae stand in orthokeratinised epithelium about 0.229 mm thick (keratin layer 0.076 mm) that is lifted on a compliant fat cushion over the entoglossum, so the array presses into the palate and seals locally instead of bridging over it.

Scale: organism 16 to 49 mm; proposed brick 12 to 30 mm.

References:
- Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos f. domestica, Anatidae): LM and SEM study (2016), doi:10.1007/s00435-016-0302-2

Notes. Overlap: strongest candidate source for the empty pad_bristle brick (insect grooming setae and combs, same tip family, wet/flow duty instead of dry grooming) and mechanically analogous to blk_snake_scale / pad_scales through the backward rake, but here the anisotropy transports captured debris and filters a fluid rather than generating drag for locomotion. print_scale_mm [12, 30] keeps the brick inside the existing pad length band (grammar/bricks/pad_bristle.yaml length_mm 8-30) so a template can share the pad family ports; the biological field is 16-18 mm wide by about 49 mm long, so the printed version is a partial-width patch at 1:1 scale, not a downscaled tongue. Printability argument: the coarse tier (flattened jagged plates at 20-45 degrees rake) is ordinary TPU overhang work below the 50 degree max_overhang_deg limit if printed bristles-up, and the 0.076 mm keratin layer cannot be reproduced - a 0.8-1.2 mm skin with printed-in compliance (lattice back or thin wall) stands in for both the skin and the fat cushion. Doubts: the fine filiform tier is the part that does the finest capture and is below FDM resolution, so a printed brick reproduces the one-way transport and the coarse straining but only approximates the fine cutoff; counts and angles come from eight tongues of one domestic breed (six-month-old females), so treat them as one-species values, and the paper's own abstract states that grazing and filter-feeding structures compete, so a brick tuned for capture is a poorer dry gripper. No printed version in any source read. No embedded instructions found beyond the fetcher's banner line.
