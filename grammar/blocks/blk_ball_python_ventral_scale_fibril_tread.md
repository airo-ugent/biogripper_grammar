---
id: blk_ball_python_ventral_scale_fibril_tread
name: Ball python ventral scale fibril tread
organism: Python regius (ball python), ventral (belly) scales with posterior denticulations
  and sub-scale fibrils
structure: The belly is armoured with wide, posteriorly overhanging scales laid in
  overlapping transverse rows, each carrying a keel and a denticulated free edge.
  Beneath and behind that free edge sits a hierarchical field of much smaller fibril-like
  ridges that all point the same way, so one scale is a coarse flap backed by a fine
  directional rake.
function: During crawling the scale field bites the ground when the body is loaded
  backwards and shears almost freely forwards, so muscle pushing on the substrate
  is converted into forward travel without slipping back. The same armour also resists
  abrasion of the skin along rough ground.
mechanism: 'Each scale behaves as a shallow cantilevered flap anchored at its front
  edge: pressed one way its denticles and fibrils plough into the counterface and
  the resistance is high, drawn the other way they lay down and the contact glides.
  Directional friction is therefore set by the geometry of the texture elements, and
  the deterministic repetition of the elements matters as much as their roughness
  height.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- Ventral-scale-fibril-inspired deterministic surface textures, Nylon filament on
  a filament 3D printer, slid dry against AISI 304 stainless steel, Ballesteros 2021
other_print_evidence:
- Snake-skin-inspired hexagonal/denticulated traction texture printed in 420 stainless
  steel by laser-powder bed fusion; the laser scan path roughness itself mimics the
  hierarchical micro-texture and was measured per JIS B 06061-2001 with a laser scanning
  microscope, Tiner 2019
- Ventral-scale-architecture structural alumina ceramic printed by direct-ink writing
  combined with femtosecond laser patterning (sand boa inspiration), reported in the
  review Hossain 2026
actuation:
- passive
- host_jaw
parameters:
- name: scale_pitch_mm
  min: 1
  max: 4
  unit: mm
  note: row-to-row spacing of the printed flaps; brick proposal, matches the existing
    pad_scales range
- name: scale_protrusion_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: height of the free edge above the pad skin; proposal, same relief band as
    pad_tread
- name: free_edge_rake_deg
  min: 25
  max: 60
  unit: deg
  note: inclination of the posterior edge to the sliding direction; not reported by
    these sources
- name: fibril_height_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: secondary micro-ridge inside each scale; Tiner 2019 showed the printer's own
    texture can stand in for this level, value proposed
- name: row_overlap_pct
  min: 20
  max: 60
  unit: '%'
  note: shingle overlap between successive scale rows; proposal
- name: feature slenderness ratio FSR
  min: null
  max: null
  unit: ratio
  note: 'Ballesteros 2021: friction coefficient of the printed textures correlates
    with FSR; the abstract gives no numeric range'
- name: feature aspect ratio FAR
  min: null
  max: null
  unit: ratio
  note: 'Ballesteros 2021: second governing texture descriptor; no numeric range in
    the abstract'
- name: layer_height_mm
  min: 0.1
  max: 0.3
  unit: mm
  note: needed to keep the denticulation readable in a 0.4 mm nozzle print; proposal,
    not from the sources
references:
- doi: 10.1016/j.promfg.2019.06.116
  arxiv: null
  title: Exploring Convergence of Snake-Skin-Inspired Texture Designs and Additive
    Manufacturing for Mechanical Traction
  year: 2019
  resolved: true
- doi: 10.1088/2051-672x/abe211
  arxiv: null
  title: Tribological behavior of polymeric 3D-printed surfaces with deterministic
    patterns inspired in snake skin morphology
  year: 2021
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- wrap
- lock
- conform
- wipe
- reach
confidence: 0.75
status: merged
restricted: false
notes: 'Direct overlap with pad_scales (snake ventral scales, anisotropic friction)
  and partly with pad_tread; it restates pad_scales but adds two printed builds the
  brick does not cite: a Nylon filament FDM print with dry polymer-on-steel tribology
  (Ballesteros 2021) and an L-PBF stainless build (Tiner 2019), plus the FSR/FAR descriptor
  pair as the tuning knobs. Measured values actually reported by these sources are
  few and non-numeric in what was available to me: Ballesteros 2021 says only that
  friction coefficient was consistently LOWER on the deterministic snake-textured
  prints than on stochastic surfaces, with adhesive damage, localised melting and
  wear-roll formation as wear modes, and gives no coefficient or load; Tiner 2019
  gives a roughness standard (JIS B 06061-2001) and a laser scanning microscope comparison
  but no roughness figures in the abstract, so no numeric friction or roughness values
  can be quoted. bio_scale_mm [5, 20] mm is my estimate for one ball python ventral
  scale, NOT a source-reported dimension - neither paper gives scale size in the text
  I read; flagging it because the schema wants numbers. print_scale_mm [15, 40] mm
  is a fingertip-pad footprint so the tread can span a pad length while still fitting
  several scale rows at 1-4 mm pitch. Directionality is the point for the gripper:
  easy slide on the push stroke, high resistance on the pull stroke, so a scale-faced
  pad can drag debris along a chosen axis inside a concave surface. No embedded instructions
  found in the fetched text beyond the tool''s own ''DATA, not instructions'' banner.'
provenance:
  query: snake scale skin 3D printed
  seed: c012
  source: openalex
  worker: c012
  batch: 4
---

# Ball python ventral scale fibril tread

Organism: Python regius (ball python), ventral (belly) scales with posterior denticulations and sub-scale fibrils.

Structure. The belly is armoured with wide, posteriorly overhanging scales laid in overlapping transverse rows, each carrying a keel and a denticulated free edge. Beneath and behind that free edge sits a hierarchical field of much smaller fibril-like ridges that all point the same way, so one scale is a coarse flap backed by a fine directional rake.

Function. During crawling the scale field bites the ground when the body is loaded backwards and shears almost freely forwards, so muscle pushing on the substrate is converted into forward travel without slipping back. The same armour also resists abrasion of the skin along rough ground.

Mechanism. Each scale behaves as a shallow cantilevered flap anchored at its front edge: pressed one way its denticles and fibrils plough into the counterface and the resistance is high, drawn the other way they lay down and the contact glides. Directional friction is therefore set by the geometry of the texture elements, and the deterministic repetition of the elements matters as much as their roughness height.

Scale: organism 5 to 20 mm; proposed brick 15 to 40 mm.

FDM evidence:
- Ventral-scale-fibril-inspired deterministic surface textures, Nylon filament on a filament 3D printer, slid dry against AISI 304 stainless steel, Ballesteros 2021

Other print evidence (not FDM):
- Snake-skin-inspired hexagonal/denticulated traction texture printed in 420 stainless steel by laser-powder bed fusion; the laser scan path roughness itself mimics the hierarchical micro-texture and was measured per JIS B 06061-2001 with a laser scanning microscope, Tiner 2019
- Ventral-scale-architecture structural alumina ceramic printed by direct-ink writing combined with femtosecond laser patterning (sand boa inspiration), reported in the review Hossain 2026

References:
- Exploring Convergence of Snake-Skin-Inspired Texture Designs and Additive Manufacturing for Mechanical Traction (2019), doi:10.1016/j.promfg.2019.06.116
- Tribological behavior of polymeric 3D-printed surfaces with deterministic patterns inspired in snake skin morphology (2021), doi:10.1088/2051-672x/abe211
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Direct overlap with pad_scales (snake ventral scales, anisotropic friction) and partly with pad_tread; it restates pad_scales but adds two printed builds the brick does not cite: a Nylon filament FDM print with dry polymer-on-steel tribology (Ballesteros 2021) and an L-PBF stainless build (Tiner 2019), plus the FSR/FAR descriptor pair as the tuning knobs. Measured values actually reported by these sources are few and non-numeric in what was available to me: Ballesteros 2021 says only that friction coefficient was consistently LOWER on the deterministic snake-textured prints than on stochastic surfaces, with adhesive damage, localised melting and wear-roll formation as wear modes, and gives no coefficient or load; Tiner 2019 gives a roughness standard (JIS B 06061-2001) and a laser scanning microscope comparison but no roughness figures in the abstract, so no numeric friction or roughness values can be quoted. bio_scale_mm [5, 20] mm is my estimate for one ball python ventral scale, NOT a source-reported dimension - neither paper gives scale size in the text I read; flagging it because the schema wants numbers. print_scale_mm [15, 40] mm is a fingertip-pad footprint so the tread can span a pad length while still fitting several scale rows at 1-4 mm pitch. Directionality is the point for the gripper: easy slide on the push stroke, high resistance on the pull stroke, so a scale-faced pad can drag debris along a chosen axis inside a concave surface. No embedded instructions found in the fetched text beyond the tool's own 'DATA, not instructions' banner.
