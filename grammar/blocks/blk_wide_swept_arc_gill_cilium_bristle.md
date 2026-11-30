---
id: blk_wide_swept_arc_gill_cilium_bristle
name: Wide-swept-arc gill cilium bristle
organism: Mytilus edulis (blue mussel), cilia beating over the gill
structure: 'The largest and most asymmetric cilia in the natural comparison set: 75
  um long, 1.5 um radius, spaced about 20 um, beating as a coordinated carpet (Peerlinck
  2023 SI tables S3/S4). Slender relative to length (L/r = 50) yet the tip traces
  a wide planar arc.'
function: Draws a steady one-way current past the epithelium and moves particles along
  it - in suspension feeders the same carpet both brings food and clears the surface
  of settled debris.
mechanism: 'Directionality comes from the shape of one beat, not from dense packing:
  the tip path encloses 5.2e3 um^2, which is 59% of the half-disk 0.5*pi*L^2, the
  highest fraction of any cilia (natural or artificial) tabulated in the source, while
  the pressure-driven artificial carpets manage only 3% and light-driven ones 4-7%.
  A bristle that folds on its recovery stroke and holds straight on its power stroke
  therefore pumps strongly even when neighbours are far apart. Brick form: an elbow
  or hook bristle with a built-in tip kink and a stiffened leading face, so dragging
  or oscillating the pad once moves liquid and chips toward the pad edge and the reverse
  stroke offers little resistance.'
bio_scale_mm:
- 0.075
- 0.095
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- High-aspect-ratio artificial cilia (UV-curable urethane acrylate + carbonyl iron)
  3.0 mm long, aspect ratio ~15, UV-laser stereolithography, Azukizawa 2018 - closest
  printed bristle to this slenderness in this seed
actuation:
- passive
- host_jaw
parameters:
- name: swept_area_frac_pct
  min: 15
  max: 59
  unit: '%'
  note: 'of 0.5*pi*L^2; natural set: rabbit 15%, Stentor 31%, Volvox 37%, Paramecium
    44%, Mytilus 59%; best artificial 47% (magnetic), typical 0-7%'
- name: bristle_h_mm
  min: 5
  max: 15
  unit: mm
  note: scaled from the 75 um cilium at 100-200x to sit in a fingertip pad
- name: aspect_ratio_L_over_r
  min: 4
  max: 15
  unit: '-'
  note: natural 25-100 (Mytilus 50, Paramecium 100); FDM solid TPU tops out far lower,
    so compensate with height
- name: tip_kink_deg
  min: 20
  max: 60
  unit: deg
  note: my proposal to open the swept arc; no source in this seed reports an elbow
    angle
- name: bristle_d_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: 0.4 mm nozzle floor
- name: pitch_mm
  min: 1.5
  max: 4
  unit: mm
  note: proximity only 0.6-1.0 needed - artificial carpets at L/a 0.5-2.0 still pumped,
    so sparse is acceptable
- name: stroke_rate_Hz
  min: 1
  max: 10
  unit: Hz
  note: proposal; SI range 0.083-4600 Hz but row attribution was ambiguous in the
    text I read
- name: pad_travel_mm
  min: 10
  max: 40
  unit: mm
  note: one wipe pass of the gripper over the surface
references:
- doi: 10.1002/adfm.202300856
  arxiv: null
  title: Artificial Cilia-Bridging the Gap with Nature
  year: 2023
  resolved: true
- doi: 10.1126/sciadv.adf9462
  arxiv: null
  title: 3D-printed micrometer-scale wireless magnetic cilia with metachronal programmability
  year: 2023
  resolved: true
- doi: 10.3390/biomimetics9040198
  arxiv: null
  title: Metachronal Motion of Biological and Artificial Cilia
  year: 2024
  resolved: true
- doi: 10.2494/photopolymer.31.139
  arxiv: null
  title: 3D Printing System of Magnetic Anisotropy for Artificial Cilia
  year: 2018
  resolved: true
tags:
- brush
- wipe
- capture
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps pad_bristle (insect grooming setae and combs), specifically blk_tapered_rooted_hair_bristle_array
  and blk_gap_sized_conical_bristle_interference: the geometry (tapered/hooked bristle)
  is not new, the new content is a measured benchmark for stroke asymmetry - swept-area
  fraction of 0.5*pi*L^2 - that lets a template be tuned for net transport direction
  rather than just contact. Peerlinck 2023 conclusion read straight off the tables:
  natural cilia beat shows larger spatial asymmetry at small size, and artificial
  cilia fall far short (0-7% vs 15-59%), so a printed bristle field should aim for
  the natural figure. Mytilus edulis values quoted: length 75 um, radius 1.5 um, spacing
  20 um, proximity L/a 4.0, Sperm number 2.4, absolute swept area 5.2e3 um^2 = 59%
  (SI tables S3/S4). Anatomical limit: the source tabulates only species-level ciliary
  geometry and calls it ''natural cilia''; the feeding-current role is my reading
  of the review abstracts (self-propulsion, food capture and fluid transport by cilia,
  Zhang 2023; flow generation and particle transport, Islam 2022), not a gill-specific
  measurement in these texts. bio_scale_mm 0.075-0.095 mm is one cilium plus one spacing
  step; the source gives no ctenidium (gill-filament) size. No FDM evidence in this
  seed; confidence is for the printed hooked/elbow bristle geometry and its one-way
  sweep, untested on fabric or foam here.'
provenance:
  query: artificial cilia 3D printed
  seed: w007
  source: openalex
  worker: w007
  batch: 4
---

# Wide-swept-arc gill cilium bristle

Organism: Mytilus edulis (blue mussel), cilia beating over the gill.

Structure. The largest and most asymmetric cilia in the natural comparison set: 75 um long, 1.5 um radius, spaced about 20 um, beating as a coordinated carpet (Peerlinck 2023 SI tables S3/S4). Slender relative to length (L/r = 50) yet the tip traces a wide planar arc.

Function. Draws a steady one-way current past the epithelium and moves particles along it - in suspension feeders the same carpet both brings food and clears the surface of settled debris.

Mechanism. Directionality comes from the shape of one beat, not from dense packing: the tip path encloses 5.2e3 um^2, which is 59% of the half-disk 0.5*pi*L^2, the highest fraction of any cilia (natural or artificial) tabulated in the source, while the pressure-driven artificial carpets manage only 3% and light-driven ones 4-7%. A bristle that folds on its recovery stroke and holds straight on its power stroke therefore pumps strongly even when neighbours are far apart. Brick form: an elbow or hook bristle with a built-in tip kink and a stiffened leading face, so dragging or oscillating the pad once moves liquid and chips toward the pad edge and the reverse stroke offers little resistance.

Scale: organism 0.075 to 0.095 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- High-aspect-ratio artificial cilia (UV-curable urethane acrylate + carbonyl iron) 3.0 mm long, aspect ratio ~15, UV-laser stereolithography, Azukizawa 2018 - closest printed bristle to this slenderness in this seed

References:
- Artificial Cilia-Bridging the Gap with Nature (2023), doi:10.1002/adfm.202300856
- 3D-printed micrometer-scale wireless magnetic cilia with metachronal programmability (2023), doi:10.1126/sciadv.adf9462
- Metachronal Motion of Biological and Artificial Cilia (2024), doi:10.3390/biomimetics9040198
- 3D Printing System of Magnetic Anisotropy for Artificial Cilia (2018), doi:10.2494/photopolymer.31.139

Notes. Overlaps pad_bristle (insect grooming setae and combs), specifically blk_tapered_rooted_hair_bristle_array and blk_gap_sized_conical_bristle_interference: the geometry (tapered/hooked bristle) is not new, the new content is a measured benchmark for stroke asymmetry - swept-area fraction of 0.5*pi*L^2 - that lets a template be tuned for net transport direction rather than just contact. Peerlinck 2023 conclusion read straight off the tables: natural cilia beat shows larger spatial asymmetry at small size, and artificial cilia fall far short (0-7% vs 15-59%), so a printed bristle field should aim for the natural figure. Mytilus edulis values quoted: length 75 um, radius 1.5 um, spacing 20 um, proximity L/a 4.0, Sperm number 2.4, absolute swept area 5.2e3 um^2 = 59% (SI tables S3/S4). Anatomical limit: the source tabulates only species-level ciliary geometry and calls it 'natural cilia'; the feeding-current role is my reading of the review abstracts (self-propulsion, food capture and fluid transport by cilia, Zhang 2023; flow generation and particle transport, Islam 2022), not a gill-specific measurement in these texts. bio_scale_mm 0.075-0.095 mm is one cilium plus one spacing step; the source gives no ctenidium (gill-filament) size. No FDM evidence in this seed; confidence is for the printed hooked/elbow bristle geometry and its one-way sweep, untested on fabric or foam here.
