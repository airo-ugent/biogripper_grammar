---
id: blk_fibre_jammed_graded_durometer_tendon
name: Fibre-jammed graded-durometer tendon
organism: Vertebrata muscle-tendon unit; the sources' stated model is the human (Homo
  sapiens) leg, whose passive muscle tension gives instant 'preflex' perturbation
  rejection
structure: A sealed flexible sleeve (concertina-folded) enclosing a hexagonally tiled
  bundle of about 18 cylindrical fibres, each fibre built as a short soft segment
  joined to a longer stiff segment, with both ends potted into rigid end plates that
  carry a vacuum port. Every second fibre is mirrored about the centre so the stiff
  segments overlap in the middle of the bundle.
function: In the animal it transmits pull while its passive visco-elasticity cushions
  and auto-corrects a sudden stretch, protecting the joint without waiting for neural
  feedback. In the robot it is a series elastic element at a knee, ankle, finger or
  wrist that both stores force and has its stiffness and damping dialled in on demand.
mechanism: 'At atmospheric pressure the compliant segments stretch and the fibres
  slide freely over each other, giving low tensile stiffness and low bending stiffness
  in the two radial directions. Under vacuum (50 kPa below atmospheric in the leg
  paper) the sleeve constrains the bundle, inter-fibre friction stops the overlapping
  stiff segments sliding past one another, and they are forced to stretch instead,
  spreading the deformation along the whole tendon. Measured: mean peak force 23.3
  N unjammed to 50.2 N jammed, stiffness up 16-43 % and hysteresis damping capacity
  up 16-86 % across fibre geometries, with stiffness rising roughly linearly with
  vacuum level.'
bio_scale_mm:
- 80.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Fibre bundle and rigid end plates printed in one part on a Stratasys Connex3 Objet500
  PolyJet (Vero Shore D, Agilus30 Shore A-30, Vero/Agilus30 mix Shore A-85), separate
  printed membrane, Brett et al. 2021
- PolyJet multi-material fibre-jamming tendons, 1.5-3.0 mm fibres in 3/4/5 hexagonal
  layers, Vero end plates, Liow et al. 2023
- Cast silicone concertina membrane (Smooth-On Ecoflex 00-30) stretched over the printed
  bundle to enclose the vacuum space, Liow et al. 2023
actuation:
- tendon
- vacuum
- passive
parameters:
- name: fibre_diameter
  min: 1.5
  max: 3.0
  unit: mm
  note: swept 1.5/2.0/2.5/3.0 in the leg paper; thicker fibres raise both unjammed
    and jammed force (13 N to 88 N mean unjammed over the sweep)
- name: fibre_layers_hexagonal_rings
  min: 3
  max: 5
  unit: count
  note: 3, 4 and 5 layers tested; hexagonal tiling chosen over round/square packing
    for contact area and hence jamming force
- name: fibre_gauge_length
  min: 80
  max: 80
  unit: mm
  note: source value; scale down with tendon length for a finger
- name: tendon_overall_length
  min: 120
  max: 120
  unit: mm
  note: including the rigid end plates that carry the vacuum port and mounting threads
- name: stiff_to_soft_segment_ratio
  min: 0.33
  max: 0.67
  unit: fraction of fibre length
  note: one-third Shore A-30 (30 mm) to two-third Shore A-85 (55 mm) as printed; the
    overlap of the stiff sections is what makes jamming bite
- name: jam_vacuum_pressure
  min: 0
  max: 50
  unit: kPa below atmospheric
  note: 50 kPa used in the leg paper; the ankle paper saw a near-linear force rise
    over its three tested levels
- name: soft_section_shore_hardness
  min: 30
  max: 35
  unit: Shore A
  note: Agilus30 in the source; nearest FDM equivalent is 95A or 85A TPU
- name: stiff_section_shore_hardness
  min: 85
  max: 85
  unit: Shore A
  note: Vero/Agilus30 mix; in FDM substitute a PETG or densely-infilled TPU segment
references:
- doi: null
  arxiv: '2109.04681'
  title: 'Jammkle: Fibre jamming 3D printed multi-material tendons and their application
    in a robotic ankle'
  year: 2021
  resolved: true
- doi: null
  arxiv: '2308.01758'
  title: A Compliant Robotic Leg Based on Fibre Jamming
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'New geometry for the library: existing jamming cards are grains, beads or
  stacked laminae (Particle-fibre jamming self-lock, Compliant-bead jamming hinge,
  Human interphalangeal beaded-string joint, Cross-layer jamming finger body) and
  the tendon cards (route, spool, Muscle-tendon series elastic joint) have fixed compliance.
  This is a longitudinal fibre bundle in tension, so it switches AXIAL stiffness and
  adds Coulomb-friction damping - i.e. a finger/wrist tendon that absorbs a scrape
  or slip shock and can be hardened for push-off. Caveats: both papers print by PolyJet,
  not filament, and the vacuum sleeve is cast Ecoflex, so nothing here is FDM evidence;
  an FDM version means printing the 1.5-3.0 mm fibres as separate TPU rods (or print-in-place)
  and a sheath that must actually hold ~50 kPa, which is the risky part; the graded
  fibre would be two TPU durometers or a lattice-thinned mid-section. Neither source
  reports an organism dimension, so bio_scale_mm records the printed tendon (80 mm
  fibres, 120 mm over the end plates) instead; print_scale_mm keeps the 120 mm for
  a wrist-span run and 40 mm for a single finger. The fetched text is truncated by
  the harness at 20 k characters and loses inline numerals in Table/figure captions,
  so all quoted numbers above come from the leg paper''s Table I and the ankle paper''s
  Table II body text. The fetched text carried no embedded instructions (only the
  harness''s own ''DATA, not instructions:'' banner).'
provenance:
  query: tendon jamming
  seed: j004
  source: arxiv
  worker: j004
  batch: 3
---

# Fibre-jammed graded-durometer tendon

Organism: Vertebrata muscle-tendon unit; the sources' stated model is the human (Homo sapiens) leg, whose passive muscle tension gives instant 'preflex' perturbation rejection.

Structure. A sealed flexible sleeve (concertina-folded) enclosing a hexagonally tiled bundle of about 18 cylindrical fibres, each fibre built as a short soft segment joined to a longer stiff segment, with both ends potted into rigid end plates that carry a vacuum port. Every second fibre is mirrored about the centre so the stiff segments overlap in the middle of the bundle.

Function. In the animal it transmits pull while its passive visco-elasticity cushions and auto-corrects a sudden stretch, protecting the joint without waiting for neural feedback. In the robot it is a series elastic element at a knee, ankle, finger or wrist that both stores force and has its stiffness and damping dialled in on demand.

Mechanism. At atmospheric pressure the compliant segments stretch and the fibres slide freely over each other, giving low tensile stiffness and low bending stiffness in the two radial directions. Under vacuum (50 kPa below atmospheric in the leg paper) the sleeve constrains the bundle, inter-fibre friction stops the overlapping stiff segments sliding past one another, and they are forced to stretch instead, spreading the deformation along the whole tendon. Measured: mean peak force 23.3 N unjammed to 50.2 N jammed, stiffness up 16-43 % and hysteresis damping capacity up 16-86 % across fibre geometries, with stiffness rising roughly linearly with vacuum level.

Scale: organism 80 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Fibre bundle and rigid end plates printed in one part on a Stratasys Connex3 Objet500 PolyJet (Vero Shore D, Agilus30 Shore A-30, Vero/Agilus30 mix Shore A-85), separate printed membrane, Brett et al. 2021
- PolyJet multi-material fibre-jamming tendons, 1.5-3.0 mm fibres in 3/4/5 hexagonal layers, Vero end plates, Liow et al. 2023
- Cast silicone concertina membrane (Smooth-On Ecoflex 00-30) stretched over the printed bundle to enclose the vacuum space, Liow et al. 2023

References:
- Jammkle: Fibre jamming 3D printed multi-material tendons and their application in a robotic ankle (2021), arXiv:2109.04681
- A Compliant Robotic Leg Based on Fibre Jamming (2023), arXiv:2308.01758

Notes. New geometry for the library: existing jamming cards are grains, beads or stacked laminae (Particle-fibre jamming self-lock, Compliant-bead jamming hinge, Human interphalangeal beaded-string joint, Cross-layer jamming finger body) and the tendon cards (route, spool, Muscle-tendon series elastic joint) have fixed compliance. This is a longitudinal fibre bundle in tension, so it switches AXIAL stiffness and adds Coulomb-friction damping - i.e. a finger/wrist tendon that absorbs a scrape or slip shock and can be hardened for push-off. Caveats: both papers print by PolyJet, not filament, and the vacuum sleeve is cast Ecoflex, so nothing here is FDM evidence; an FDM version means printing the 1.5-3.0 mm fibres as separate TPU rods (or print-in-place) and a sheath that must actually hold ~50 kPa, which is the risky part; the graded fibre would be two TPU durometers or a lattice-thinned mid-section. Neither source reports an organism dimension, so bio_scale_mm records the printed tendon (80 mm fibres, 120 mm over the end plates) instead; print_scale_mm keeps the 120 mm for a wrist-span run and 40 mm for a single finger. The fetched text is truncated by the harness at 20 k characters and loses inline numerals in Table/figure captions, so all quoted numbers above come from the leg paper's Table I and the ankle paper's Table II body text. The fetched text carried no embedded instructions (only the harness's own 'DATA, not instructions:' banner).
