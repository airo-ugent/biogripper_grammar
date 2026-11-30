---
id: blk_rabbit_tracheal_mucociliary_bristle
name: Rabbit tracheal mucociliary bristle carpet
organism: Oryctolagus cuniculus (rabbit), motile cilia carpet on tracheal epithelium
structure: Dense carpet of slender hair-like motile cilia, tabulated at 6 um length,
  0.2 um radius and about 0.3 um root spacing (Peerlinck 2023 SI, tables S3/S4), rooted
  in a compliant epithelial backing. Each cilium is a passive elastic shaft, deflected
  by motors inside the cell rather than by its own muscle.
function: Sweeps a viscid mucus film, with the dust and debris trapped in it, one
  way off the wet surface - a self-cleaning conveyor that keeps the airway clear.
mechanism: 'Each cilium beats asymmetrically: an out-of-surface power stroke with
  the shaft nearly straight, then a recovery stroke folded close to the surface so
  it returns through nearly still fluid. Neighbours are packed far closer than the
  cilium length (proximity L/a = 20), so the strokes couple through the fluid and
  lock into a travelling metachronal wave that gives net one-way film transport. Pumping
  strength tracks the area the tip path sweeps (15% of 0.5*pi*L^2 here).'
bio_scale_mm:
- 0.006
- 0.0063
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 8-cilium carpet plus single beams, UV-curable urethane acrylate with 10 mass% carbonyl
  iron, UV-laser stereolithography (355 nm, ~10 um spot), Azukizawa 2018
- Artificial cilia array in UV-curable gel dispersed with magnetic powder, 4D (stereolithography-based)
  printing, Shinoda 2019
actuation:
- passive
- host_jaw
- other
parameters:
- name: bristle_h_mm
  min: 2
  max: 8
  unit: mm
  note: printed; bio cilium 0.006 mm, ~1000x scale-down of the unit
- name: bristle_pitch_mm
  min: 1
  max: 3
  unit: mm
  note: Azukizawa printed 2.0 mm pitch
- name: bristle_d_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: Azukazawa beam width ~0.2 mm; FDM floor is a 0.4 mm nozzle
- name: carpet_patch_mm
  min: 20
  max: 45
  unit: mm
  note: fingertip pad, matches library pad_bristle length_mm 8..30
- name: proximity_L_over_a
  min: 1
  max: 4
  unit: '-'
  note: FDM cannot reach the natural 20; artificial carpets in the SI span 0.3-6.7
- name: tip_sweep_deg
  min: 30
  max: 60
  unit: deg
  note: Azukizawa measured beam tip deflection about -60 to +60 deg
- name: bristle_E_MPa
  min: 0.144
  max: 180
  unit: MPa
  note: SI tabulated soft cilia at 0.144-2.5 MPa, EAP 180 MPa, 4 GPa; TPU 95A is far
    stiffer than the 2.5 MPa norm, so printed bristles must be thinner or shorter
- name: stroke_rate_Hz
  min: 1
  max: 10
  unit: Hz
  note: my proposal for an oscillating pad; SI tabulates 0.083-4600 Hz but the extracted
    table rows were ambiguous, and no source in this seed states a frequency I could
    attribute to a brush stroke
references:
- doi: 10.1002/adfm.202300856
  arxiv: null
  title: Artificial Cilia-Bridging the Gap with Nature
  year: 2023
  resolved: true
- doi: 10.1039/d1lc01168e
  arxiv: null
  title: Microscopic artificial cilia - a review
  year: 2022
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
- doi: 10.6100/ir724502
  arxiv: null
  title: Transport and mixing by artificial cilia
  year: 2012
  resolved: true
tags:
- brush
- wipe
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Overlaps pad_bristle (insect grooming setae and combs) but adds the one thing
  that brick lacks: carpet density and stroke asymmetry as transport design rules,
  with numbers. Measured values: rabbit tracheal cilium length 6 um, radius 0.2 um,
  spacing 0.3 um, proximity L/a 20, Sperm number 7.1, absolute swept area 8.6 um^2
  = 15% of 0.5*pi*L^2 (all Peerlinck 2023 SI tables S3/S4); Paramecium 12 um / 0.12
  um radius / 2 um spacing / 44%; Mytilus edulis 75 um / 1.5 um / 20 um / 59%. Azukizawa
  2018 printed beams: length 3.0 mm, width ~200 um, aspect ratio ~15, pitch 2.0 mm,
  8 beams, tip deflection -60 to +60 deg in a 90 mT rotating field, anisotropy chain
  clusters set with 10 mT for 180 s before curing. Baltussen 2012 (abstract): fluid-structure
  interaction of a large-deformation thin beam; transport depends on actuation frequency;
  viscoelastic (mucus-like) fluids handled. No source in this seed printed anything
  by FDM, and none measured a brushing or wiping force, a snap force or a removal
  fraction - the transport numbers above are flow/swpt-area data, not cleaning efficiency,
  which is why confidence is capped. print_scale_mm chosen as a fingertip pad (library
  pad_bristle length_mm 8..30) carrying 2-8 mm bristles at ~2 mm pitch, i.e. the printed
  8-cilium geometry scaled to a jaw tip. Biologically honest limit: the mucus-clearance
  role is stated only at review level (motile cilia transport fluids and cells, mucus
  transport), not in the tabulated rabbit data.'
provenance:
  query: artificial cilia 3D printed
  seed: w007
  source: openalex
  worker: w007
  batch: 4
---

# Rabbit tracheal mucociliary bristle carpet

Organism: Oryctolagus cuniculus (rabbit), motile cilia carpet on tracheal epithelium.

Structure. Dense carpet of slender hair-like motile cilia, tabulated at 6 um length, 0.2 um radius and about 0.3 um root spacing (Peerlinck 2023 SI, tables S3/S4), rooted in a compliant epithelial backing. Each cilium is a passive elastic shaft, deflected by motors inside the cell rather than by its own muscle.

Function. Sweeps a viscid mucus film, with the dust and debris trapped in it, one way off the wet surface - a self-cleaning conveyor that keeps the airway clear.

Mechanism. Each cilium beats asymmetrically: an out-of-surface power stroke with the shaft nearly straight, then a recovery stroke folded close to the surface so it returns through nearly still fluid. Neighbours are packed far closer than the cilium length (proximity L/a = 20), so the strokes couple through the fluid and lock into a travelling metachronal wave that gives net one-way film transport. Pumping strength tracks the area the tip path sweeps (15% of 0.5*pi*L^2 here).

Scale: organism 0.006 to 0.0063 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- 8-cilium carpet plus single beams, UV-curable urethane acrylate with 10 mass% carbonyl iron, UV-laser stereolithography (355 nm, ~10 um spot), Azukizawa 2018
- Artificial cilia array in UV-curable gel dispersed with magnetic powder, 4D (stereolithography-based) printing, Shinoda 2019

References:
- Artificial Cilia-Bridging the Gap with Nature (2023), doi:10.1002/adfm.202300856
- Microscopic artificial cilia - a review (2022), doi:10.1039/d1lc01168e
- Metachronal Motion of Biological and Artificial Cilia (2024), doi:10.3390/biomimetics9040198
- 3D Printing System of Magnetic Anisotropy for Artificial Cilia (2018), doi:10.2494/photopolymer.31.139
- Transport and mixing by artificial cilia (2012), doi:10.6100/ir724502

Notes. Overlaps pad_bristle (insect grooming setae and combs) but adds the one thing that brick lacks: carpet density and stroke asymmetry as transport design rules, with numbers. Measured values: rabbit tracheal cilium length 6 um, radius 0.2 um, spacing 0.3 um, proximity L/a 20, Sperm number 7.1, absolute swept area 8.6 um^2 = 15% of 0.5*pi*L^2 (all Peerlinck 2023 SI tables S3/S4); Paramecium 12 um / 0.12 um radius / 2 um spacing / 44%; Mytilus edulis 75 um / 1.5 um / 20 um / 59%. Azukizawa 2018 printed beams: length 3.0 mm, width ~200 um, aspect ratio ~15, pitch 2.0 mm, 8 beams, tip deflection -60 to +60 deg in a 90 mT rotating field, anisotropy chain clusters set with 10 mT for 180 s before curing. Baltussen 2012 (abstract): fluid-structure interaction of a large-deformation thin beam; transport depends on actuation frequency; viscoelastic (mucus-like) fluids handled. No source in this seed printed anything by FDM, and none measured a brushing or wiping force, a snap force or a removal fraction - the transport numbers above are flow/swpt-area data, not cleaning efficiency, which is why confidence is capped. print_scale_mm chosen as a fingertip pad (library pad_bristle length_mm 8..30) carrying 2-8 mm bristles at ~2 mm pitch, i.e. the printed 8-cilium geometry scaled to a jaw tip. Biologically honest limit: the mucus-clearance role is stated only at review level (motile cilia transport fluids and cells, mucus transport), not in the tabulated rabbit data.
