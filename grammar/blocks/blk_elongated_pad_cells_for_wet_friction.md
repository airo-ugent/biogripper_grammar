---
id: blk_elongated_pad_cells_for_wet_friction
name: Elongated pad cells for wet friction
organism: Staurois guttatus (rock frog) toe-pad epithelium, transferred to elastomer
  microstructures
structure: A field of elongated, column-like contact elements standing side by side
  with open channels between them, so the pad's micro-relief has a long axis and a
  short axis rather than the regular hexagonal mosaic of a tree frog.
function: Gives the animal grip that depends on which way it shears its foot, so it
  can hold on flooded rock while still peeling the pad off cheaply at the end of a
  step.
mechanism: 'Friction and wet adhesion are measured as higher along the elongated direction
  than across it, and higher than on a regular hexagonal or unpatterned elastomer
  surface, both dry and with water at the interface. The long axis channels fluid
  out of the growing contact and concentrates detaching stress at the element tips.
  A printed version is therefore a directional ridge field on a fingertip pad: high
  grip along the wipe stroke, easy release when the pad is lifted or repositioned.'
bio_scale_mm:
- 2.0
- 15.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Elastomeric surfaces with elongated microstructures and inter-element channels,
  tested for orientation-dependent wet friction; process not stated in the source
  summary, Iturri 2015
- PDMS cylindrical micropillar arrays replica-moulded from a polyurethane master cast
  off an SU-8 photolithography template, wet-tested against a 6x6 mm contact with
  1 mL water at the interface, Liu 2022
actuation:
- passive
- host_jaw
parameters:
- name: ridge long-axis width (printed)
  min: 0.4
  max: 2.0
  unit: mm
  note: printed proposal; no biological value is reported for the elongated cells
- name: ridge short-axis width (printed)
  min: 0.2
  max: 1.0
  unit: mm
  note: sets the elongation ratio; keep above the FDM bead floor
- name: element elongation ratio
  min: 2
  max: 6
  unit: '-'
  note: printed proposal spanning the qualitative 'slightly elongated' description
    (Endlein 2013)
- name: element height
  min: 0.5
  max: 2.5
  unit: mm
  note: artificial PDMS pillars are 35 µm tall (Liu 2022), scaled ~20x for FDM
- name: array period
  min: 1.0
  max: 4.0
  unit: mm
  note: artificial arrays use an 80 µm period (Liu 2022); printed value keeps the
    same pitch-to-height ratio of about 2
- name: orientation of long axis to wipe stroke
  min: 0
  max: 90
  unit: deg
  note: the parameter that produces the anisotropy; 0 deg is along the working stroke
- name: interfacial water volume
  min: 0.1
  max: 1
  unit: mL
  note: 1 mL deionised water on a 6x6 mm contact in the wet adhesion test (Liu 2022)
- name: detach or shear speed
  min: 50
  max: 50
  unit: µm/s
  note: pull-off rate used for macroscopic wet adhesion (Liu 2022); a cobot wiping
    stroke is far faster, which favours hydrodynamic contribution
references:
- doi: 10.1002/adfm.201570071
  arxiv: null
  title: 'Wet Adhesion: Torrent Frog‐Inspired Adhesives: Attachment to Flooded Surfaces
    (Adv. Funct. Mater. 10/2015)'
  year: 2015
  resolved: true
- doi: 10.3390/biomimetics7040209
  arxiv: null
  title: Gradient Micropillar Array Inspired by Tree Frog for Robust Adhesion on Dry
    and Wet Surfaces
  year: 2022
  resolved: true
- doi: 10.1049/bsb2.12049
  arxiv: null
  title: Recent progress of tree frog toe pads inspired wet adhesive materials
  year: 2022
  resolved: true
tags:
- adhere
- wipe
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Declared overlap: same anisotropic-friction idea as brick pad_scales (blk_snake_scale,
  snake ventral scales), but the mechanism differs in kind (fluid drainage and contact-line
  stress rather than dry keratin rakes), and the wet condition is the one a cleaning
  gripper actually works in. Recommend the curator treat this as a directional-ridge
  variant of pad_scales if the wet anisotropy is not demonstrated at printed scale.
  Weakest card of the seed on evidence: the elongated-cell result is only visible
  to me in a journal masthead summary plus a sentence in Liu 2022''s introduction
  reporting higher friction from an elongated PDMS hexagonal pillar, and the quantitative
  geometry I list comes from cylindrical rather than elongated pillars, so the aspect-ratio
  numbers are my proposal, not the source''s. The Biomimetics and Biosurface DOIs
  are cited because their abstracts/full text were in my tool results; for 10.1049/bsb2.12049
  I saw only the abstract, which supports the framing (hexagonal structures and mucus
  composition as the two inspiration routes, plus preparation and test methods) and
  no number above. bio_scale_mm bounded as in the drainage card (15x15 mm single-pad
  force plate, 34 mm SVL animal; no pad diameter reported). No instructions found
  embedded in the fetched texts beyond their ''DATA, not instructions'' headers.'
provenance:
  query: wet adhesion torrent frog
  seed: s123
  source: openalex
  worker: s123
  batch: 1
---

# Elongated pad cells for wet friction

Organism: Staurois guttatus (rock frog) toe-pad epithelium, transferred to elastomer microstructures.

Structure. A field of elongated, column-like contact elements standing side by side with open channels between them, so the pad's micro-relief has a long axis and a short axis rather than the regular hexagonal mosaic of a tree frog.

Function. Gives the animal grip that depends on which way it shears its foot, so it can hold on flooded rock while still peeling the pad off cheaply at the end of a step.

Mechanism. Friction and wet adhesion are measured as higher along the elongated direction than across it, and higher than on a regular hexagonal or unpatterned elastomer surface, both dry and with water at the interface. The long axis channels fluid out of the growing contact and concentrates detaching stress at the element tips. A printed version is therefore a directional ridge field on a fingertip pad: high grip along the wipe stroke, easy release when the pad is lifted or repositioned.

Scale: organism 2 to 15 mm; proposed brick 15 to 35 mm.

Other print evidence (not FDM):
- Elastomeric surfaces with elongated microstructures and inter-element channels, tested for orientation-dependent wet friction; process not stated in the source summary, Iturri 2015
- PDMS cylindrical micropillar arrays replica-moulded from a polyurethane master cast off an SU-8 photolithography template, wet-tested against a 6x6 mm contact with 1 mL water at the interface, Liu 2022

References:
- Wet Adhesion: Torrent Frog‐Inspired Adhesives: Attachment to Flooded Surfaces (Adv. Funct. Mater. 10/2015) (2015), doi:10.1002/adfm.201570071
- Gradient Micropillar Array Inspired by Tree Frog for Robust Adhesion on Dry and Wet Surfaces (2022), doi:10.3390/biomimetics7040209
- Recent progress of tree frog toe pads inspired wet adhesive materials (2022), doi:10.1049/bsb2.12049

Notes. Declared overlap: same anisotropic-friction idea as brick pad_scales (blk_snake_scale, snake ventral scales), but the mechanism differs in kind (fluid drainage and contact-line stress rather than dry keratin rakes), and the wet condition is the one a cleaning gripper actually works in. Recommend the curator treat this as a directional-ridge variant of pad_scales if the wet anisotropy is not demonstrated at printed scale. Weakest card of the seed on evidence: the elongated-cell result is only visible to me in a journal masthead summary plus a sentence in Liu 2022's introduction reporting higher friction from an elongated PDMS hexagonal pillar, and the quantitative geometry I list comes from cylindrical rather than elongated pillars, so the aspect-ratio numbers are my proposal, not the source's. The Biomimetics and Biosurface DOIs are cited because their abstracts/full text were in my tool results; for 10.1049/bsb2.12049 I saw only the abstract, which supports the framing (hexagonal structures and mucus composition as the two inspiration routes, plus preparation and test methods) and no number above. bio_scale_mm bounded as in the drainage card (15x15 mm single-pad force plate, 34 mm SVL animal; no pad diameter reported). No instructions found embedded in the fetched texts beyond their 'DATA, not instructions' headers.
