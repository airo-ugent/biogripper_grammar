---
id: blk_triple_bladed_louse_fly_claw_clamp
name: Triple-bladed louse fly claw clamp
organism: Crataerina pallida (swift louse fly), pretarsal claw
structure: A single tarsal claw that is colossal relative to the fly's body and split
  into three curving scythe-like blades, so the whole organ looks like a three-toothed
  comb. The channels between adjacent blades are wide at the blade tips and taper
  to narrow slits toward the blade bases.
function: Anchors a nearly wingless parasite to a fast, acrobatic host bird; losing
  footing is normally fatal, so the claw must hold feather barbs through flight manoeuvres.
mechanism: A feather barb enters the wide mouth between two curved blades and, as
  the fly is pulled off, slides into the narrowing gap until it jams; an ordinary
  comb would simply slide through the barbs, but the tapering curved channels clamp
  each barb sideways. Holding force therefore comes from geometry (a one-way fibre
  trap), not from any adhesive pad, and release requires the fibre to be walked back
  out of the slit.
bio_scale_mm:
- 0.3
- 0.9
print_scale_mm:
- 18.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: blade_count
  min: 2
  max: 3
  unit: count
  note: 'source: claw split into three scythe-like blades; 2 is the minimum that still
    forms a tapering channel'
- name: gap_mouth_mm
  min: 2.5
  max: 6
  unit: mm
  note: wide opening that admits a feather barb / terry loop; proposed, source gives
    no measurement
- name: gap_apex_mm
  min: 0.6
  max: 1.5
  unit: mm
  note: narrow end where the fibre jams; 0.6 mm is near the practical floor for a
    0.4 mm nozzle TPU print; proposed
- name: blade_height_mm
  min: 2
  max: 6
  unit: mm
  note: proposed; spans terry-cloth pile-loop height
- name: blade_curvature_radius_mm
  min: 3
  max: 10
  unit: mm
  note: curvature that converts an axial pull into lateral clamping; proposed
- name: blade_pitch_mm
  min: 1.5
  max: 4
  unit: mm
  note: spacing of the teeth along the comb; proposed
- name: tip_diameter_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: bluntness FDM actually reaches; the biological tip is far finer and cannot
    be reproduced at scale
- name: pad_length_mm
  min: 15
  max: 40
  unit: mm
  note: proposed, matches the existing pad_microspine footprint so a hook cassette
    swaps into the same tip
references:
- doi: 10.1242/jeb.183897
  arxiv: null
  title: Colossal triple-bladed claw latches swift louse flies to feathers
  year: 2018
  resolved: true
- doi: 10.1111/1749-4877.12786
  arxiv: null
  title: Morphology of the wings and attachment apparatus in the evolution of the
    family Hippoboscidae (Diptera)
  year: 2023
  resolved: true
tags:
- capture
- lock
- adhere
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: restates pad_microspine (hinged microspine array in soft pad, squirrel
  claw asperity hook lock) in that it is a hook that captures a fibre; new content
  is the tapering multi-blade channel geometry (gap gradient) and the fact that a
  plain comb of the same teeth fails - the taper, not the tooth, does the work. Also
  adjacent to pad_bristle, which is the fibre side of the contact. FDM EVIDENCE: none
  - no source in this seed printed or robotically built this mechanism, so this class
  (printed hooks on microfibre/terry/open-cell foam) is carried on plausibility only;
  hence confidence 0.55. MEASURED VALUES: the fetched JEB text is a commentary (credited
  to Kathryn Knight) reporting the Kiel work of Petersen, Heepe, Gorb with Wellbrock
  and Witte as collectors; it gives SEM/claw description and behaviour but NO numbers
  - no claw length, no barb diameter, no peel or shear force. The 0.3-0.9 mm bio_scale
  is my estimate for a ''colossal'' arthropod pretarsal claw (the source only says
  huge relative to the insect) and is flagged as inferred, not reported. Print scale
  chosen by the library''s existing pad footprint and the 0.4 mm nozzle feature floor.
  Yatsuk 2023 (Integrative Zoology) is cited because it records bifid claws plus long
  pulvillar hooks specifically in the bird-parasitic hippoboscid genera, i.e. the
  same hook-for-barbs lineage. No embedded instructions found beyond the fetch header.'
provenance:
  query: louse fly claws hair attachment
  seed: h013
  source: openalex
  worker: h013
  batch: 4
---

# Triple-bladed louse fly claw clamp

Organism: Crataerina pallida (swift louse fly), pretarsal claw.

Structure. A single tarsal claw that is colossal relative to the fly's body and split into three curving scythe-like blades, so the whole organ looks like a three-toothed comb. The channels between adjacent blades are wide at the blade tips and taper to narrow slits toward the blade bases.

Function. Anchors a nearly wingless parasite to a fast, acrobatic host bird; losing footing is normally fatal, so the claw must hold feather barbs through flight manoeuvres.

Mechanism. A feather barb enters the wide mouth between two curved blades and, as the fly is pulled off, slides into the narrowing gap until it jams; an ordinary comb would simply slide through the barbs, but the tapering curved channels clamp each barb sideways. Holding force therefore comes from geometry (a one-way fibre trap), not from any adhesive pad, and release requires the fibre to be walked back out of the slit.

Scale: organism 0.3 to 0.9 mm; proposed brick 18 to 40 mm.

References:
- Colossal triple-bladed claw latches swift louse flies to feathers (2018), doi:10.1242/jeb.183897
- Morphology of the wings and attachment apparatus in the evolution of the family Hippoboscidae (Diptera) (2023), doi:10.1111/1749-4877.12786

Notes. OVERLAP: restates pad_microspine (hinged microspine array in soft pad, squirrel claw asperity hook lock) in that it is a hook that captures a fibre; new content is the tapering multi-blade channel geometry (gap gradient) and the fact that a plain comb of the same teeth fails - the taper, not the tooth, does the work. Also adjacent to pad_bristle, which is the fibre side of the contact. FDM EVIDENCE: none - no source in this seed printed or robotically built this mechanism, so this class (printed hooks on microfibre/terry/open-cell foam) is carried on plausibility only; hence confidence 0.55. MEASURED VALUES: the fetched JEB text is a commentary (credited to Kathryn Knight) reporting the Kiel work of Petersen, Heepe, Gorb with Wellbrock and Witte as collectors; it gives SEM/claw description and behaviour but NO numbers - no claw length, no barb diameter, no peel or shear force. The 0.3-0.9 mm bio_scale is my estimate for a 'colossal' arthropod pretarsal claw (the source only says huge relative to the insect) and is flagged as inferred, not reported. Print scale chosen by the library's existing pad footprint and the 0.4 mm nozzle feature floor. Yatsuk 2023 (Integrative Zoology) is cited because it records bifid claws plus long pulvillar hooks specifically in the bird-parasitic hippoboscid genera, i.e. the same hook-for-barbs lineage. No embedded instructions found beyond the fetch header.
