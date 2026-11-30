---
id: blk_radula_marginal_teeth_broom_rake
name: Radula marginal teeth broom rake
organism: Megathura crenulata (giant keyhole limpet), radula marginal teeth
structure: A dense fringe of numerous fine marginal teeth surrounds the major and
  minor lateral teeth of this rhipidoglossan radula, so the working face is a comb
  of many slender elements rather than a few heavy scrapers.
function: The whole apparatus works as a rake or broom that brushes and collects loose
  marine debris, in contrast to the simpler docoglossan limpet radulae that grind
  rock with teeth functioning as shovels. It sweeps harvested material together and
  towards the mouth.
mechanism: Many slender teeth of comparable compliance sweep the surface at once,
  each deflecting independently over the relief, so the fringe conforms to rough ground
  while trapping loose particles between elements and dragging them forward. The lateral
  hooks supply the scraping force and the marginal fringe supplies the collecting
  action, which is why the same organ is described as both a harvester and a broom.
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: marginal_tooth_count_pattern
  min: 6
  max: 40
  unit: count
  note: proposed printed fringe; Ukmar-Godec 2015 says 'numerous marginal teeth' without
    a count
- name: tooth_pitch_mm
  min: 1
  max: 4
  unit: mm
  note: proposed; aligned to the existing pad_bristle template (bristle_pitch_mm 1-3
    mm) so the two can share a mounting
- name: rake_height_mm
  min: 2
  max: 8
  unit: mm
  note: proposed; same span as pad_bristle bristle_h_mm
- name: rake_element_diameter_mm
  min: 0.6
  max: 1.6
  unit: mm
  note: proposed; near the printable minimum for a free-standing TPU element
- name: working_band_length_mm
  min: 2
  max: 5
  unit: mm
  note: 'Wang 2022: exposed radula segment, the size actually reported for the organ'
- name: transverse_rows_on_organ
  min: 100
  max: 400
  unit: count
  note: 'Ukmar-Godec 2015: ''more than 100 rows of teeth''; printed brick would carry
    a fraction of these as replacement rows'
references:
- doi: 10.1016/j.jsb.2015.09.021
  arxiv: null
  title: 'The giant keyhole limpet radular teeth: A naturally-grown harvest machine'
  year: 2015
  resolved: true
- doi: 10.3389/fmars.2022.1038644
  arxiv: null
  title: A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization
    of limpet teeth
  year: 2022
  resolved: true
tags:
- brush
- clean
- capture
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: this restates pad_bristle (insect grooming setae and combs) and shares
  its geometry with blk_gap_sized_conical_bristle_interference and blk_tapered_rooted_hair_bristle_array;
  its added value is a second biological model, a mollusc, plus the explicit functional
  split between a grinding/shovel mode and a brushing/rake mode on one organ, which
  is a useful design statement for a cleaning gripper that must do both. NO FDM EVIDENCE
  in these two sources - they are microscopy, amino-acid analysis and X-ray scattering;
  the FDM builds for bristle arrays that exist in this library come from other seeds''
  references, not this one, so this card cannot claim them. Reported values with units:
  >100 tooth rows, marginal teeth surrounding one major hook pair, two minor lateral
  pairs and one central tooth (Ukmar-Godec 2015); radula protrudes 2-5 mm (Wang 2022).
  No brushing force, peel or shear force on fabric, and no collected-mass fraction
  is reported. Confidence 0.6 is about printability of the geometry, borrowed from
  the library''s proven TPU bristle builds; the capture performance is unmeasured
  in the sources. Marginal teeth are fine and would be printed as one TPU plate with
  bridged or cantilevered elements, so freed by cutting or drag-stringing is the likely
  route.'
provenance:
  query: limpet radula teeth scraping
  seed: k019
  source: s2
  worker: k019
  batch: 4
---

# Radula marginal teeth broom rake

Organism: Megathura crenulata (giant keyhole limpet), radula marginal teeth.

Structure. A dense fringe of numerous fine marginal teeth surrounds the major and minor lateral teeth of this rhipidoglossan radula, so the working face is a comb of many slender elements rather than a few heavy scrapers.

Function. The whole apparatus works as a rake or broom that brushes and collects loose marine debris, in contrast to the simpler docoglossan limpet radulae that grind rock with teeth functioning as shovels. It sweeps harvested material together and towards the mouth.

Mechanism. Many slender teeth of comparable compliance sweep the surface at once, each deflecting independently over the relief, so the fringe conforms to rough ground while trapping loose particles between elements and dragging them forward. The lateral hooks supply the scraping force and the marginal fringe supplies the collecting action, which is why the same organ is described as both a harvester and a broom.

Scale: organism 2 to 5 mm; proposed brick 20 to 50 mm.

References:
- The giant keyhole limpet radular teeth: A naturally-grown harvest machine (2015), doi:10.1016/j.jsb.2015.09.021
- A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization of limpet teeth (2022), doi:10.3389/fmars.2022.1038644

Notes. OVERLAP: this restates pad_bristle (insect grooming setae and combs) and shares its geometry with blk_gap_sized_conical_bristle_interference and blk_tapered_rooted_hair_bristle_array; its added value is a second biological model, a mollusc, plus the explicit functional split between a grinding/shovel mode and a brushing/rake mode on one organ, which is a useful design statement for a cleaning gripper that must do both. NO FDM EVIDENCE in these two sources - they are microscopy, amino-acid analysis and X-ray scattering; the FDM builds for bristle arrays that exist in this library come from other seeds' references, not this one, so this card cannot claim them. Reported values with units: >100 tooth rows, marginal teeth surrounding one major hook pair, two minor lateral pairs and one central tooth (Ukmar-Godec 2015); radula protrudes 2-5 mm (Wang 2022). No brushing force, peel or shear force on fabric, and no collected-mass fraction is reported. Confidence 0.6 is about printability of the geometry, borrowed from the library's proven TPU bristle builds; the capture performance is unmeasured in the sources. Marginal teeth are fine and would be printed as one TPU plate with bridged or cantilevered elements, so freed by cutting or drag-stringing is the likely route.
