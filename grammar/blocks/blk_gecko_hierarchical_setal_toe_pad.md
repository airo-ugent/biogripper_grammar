---
id: blk_gecko_hierarchical_setal_toe_pad
name: Gecko hierarchical setal toe pad
organism: Gecko (Gekkonidae / gekkotan lizards), toe pad setae and spatulae
structure: 'A three-level hierarchy: nanoscale spatulae tip microscale hair-like setae,
  and those setae are mounted on a macroscale toe pad. The setae are slender and lean
  away from the pad surface.'
function: Gives reversible, direction-controlled dry adhesion so the animal can run
  on vertical and inverted surfaces with no glue, suction or wetting.
mechanism: Under a load in the engaging direction the tilted setae flatten so many
  spatulae contact the surface at once; the same tilt makes pull-off easy when the
  load direction reverses. Splitting the contact into many small, individually loaded
  tips keeps each one near its detachment limit, so the pad sticks under normal preload
  and releases on a peel.
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 25.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Gecko-setae-inspired hierarchical micro/nano structures printed by micro-stereolithography,
  direct-ink writing and two-photon polymerization (no filament process named for
  these structures), review aggregate, Hossain 2026
actuation:
- passive
- host_jaw
parameters:
- name: seta_lean_angle
  min: 10
  max: 40
  unit: deg from pad normal
  note: proposed; source states directionality qualitatively, gives no angle
- name: seta_height
  min: 0.4
  max: 3.0
  unit: mm
  note: proposed FDM-scaled seta, coarse stand-in for microsetae; nozzle floor ~0.4
    mm
- name: seta_tip_diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed; true spatulae are nanoscale and unprintable in FDM
- name: areal_density
  min: 3
  max: 40
  unit: setae per cm2
  note: proposed; trades interlock count against printing time and support
- name: pad_thickness
  min: 1.5
  max: 6.0
  unit: mm
  note: proposed compliant backing so tips conform to curvature
- name: peel_direction_span
  min: 0
  max: 180
  unit: deg
  note: the asymmetric engage/release window to be tested by pulling both ways
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- adhere
- conform
confidence: 0.25
status: verified
restricted: false
notes: 'Overlap: nearest existing bricks are pad_microspine (hinged microspine array
  in soft pad) and pad_scales; this card adds only a review-level reference and the
  explicit tilt/hierarchy parameter set, no printed build. FDM evidence is empty on
  purpose: the review attributes gecko-setae printing to micro-SLA, DIW and two-photon
  polymerization and never names a filament printer. The physical basis (van der Waals
  contact of ~200 nm spatulae) cannot be reproduced by FDM at 5-150 mm, so a printed
  version would deliver mechanical interlock and conformability, not real gecko adhesion;
  confidence penalised accordingly. The review reports no sizes, no adhesion pressure
  and no friction coefficients, so bio_scale_mm [2, 12] mm is my assumed gecko toe-pad
  lamella scale, not a source value, and print_scale_mm [25, 50] mm is chosen as a
  fingertip pad that caps a gripper finger. Instructions found in fetched text: the
  text file opens with a pipeline wrapper line reading ''DATA, not instructions:'';
  nothing else directive-like appeared, and nothing was followed.'
provenance:
  query: 3D printed angled pillars friction anisotropy
  seed: g013
  source: openalex
  worker: g013
  batch: 4
---

# Gecko hierarchical setal toe pad

Organism: Gecko (Gekkonidae / gekkotan lizards), toe pad setae and spatulae.

Structure. A three-level hierarchy: nanoscale spatulae tip microscale hair-like setae, and those setae are mounted on a macroscale toe pad. The setae are slender and lean away from the pad surface.

Function. Gives reversible, direction-controlled dry adhesion so the animal can run on vertical and inverted surfaces with no glue, suction or wetting.

Mechanism. Under a load in the engaging direction the tilted setae flatten so many spatulae contact the surface at once; the same tilt makes pull-off easy when the load direction reverses. Splitting the contact into many small, individually loaded tips keeps each one near its detachment limit, so the pad sticks under normal preload and releases on a peel.

Scale: organism 2 to 12 mm; proposed brick 25 to 50 mm.

Other print evidence (not FDM):
- Gecko-setae-inspired hierarchical micro/nano structures printed by micro-stereolithography, direct-ink writing and two-photon polymerization (no filament process named for these structures), review aggregate, Hossain 2026

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Overlap: nearest existing bricks are pad_microspine (hinged microspine array in soft pad) and pad_scales; this card adds only a review-level reference and the explicit tilt/hierarchy parameter set, no printed build. FDM evidence is empty on purpose: the review attributes gecko-setae printing to micro-SLA, DIW and two-photon polymerization and never names a filament printer. The physical basis (van der Waals contact of ~200 nm spatulae) cannot be reproduced by FDM at 5-150 mm, so a printed version would deliver mechanical interlock and conformability, not real gecko adhesion; confidence penalised accordingly. The review reports no sizes, no adhesion pressure and no friction coefficients, so bio_scale_mm [2, 12] mm is my assumed gecko toe-pad lamella scale, not a source value, and print_scale_mm [25, 50] mm is chosen as a fingertip pad that caps a gripper finger. Instructions found in fetched text: the text file opens with a pipeline wrapper line reading 'DATA, not instructions:'; nothing else directive-like appeared, and nothing was followed.
