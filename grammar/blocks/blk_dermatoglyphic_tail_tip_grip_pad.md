---
id: blk_dermatoglyphic_tail_tip_grip_pad
name: Dermatoglyphic tail-tip grip pad
organism: Atelidae (Alouatta, Ateles, Brachyteles, Lagothrix; prehensile-tailed New
  World monkeys)
structure: A hairless ventrodistal pad on the underside of the tail tip, its surface
  covered in friction ridges like palm skin, set on a relatively long tail. It is
  the face that meets the substrate when the tail wraps a branch or hooks an underside.
function: It is the gripping surface of a fifth limb that must grasp a substrate and
  sustain the animal's entire mass while the hands feed, forage, travel or rest. The
  pad works in above-branch and below-branch postures, and in Ateles and Brachyteles
  during below-branch suspensory locomotion, so it stays loaded on overhanging surfaces.
mechanism: Wrap tension in the chain behind the pad presses the ridged skin into the
  substrate, so the hold comes from a large conformable contact area plus ridge friction
  rather than from a pinch. The ridges concentrate pressure on their crests and let
  the soft skin shear and squeeze around surface roughness, which is what stops an
  overhanging load sliding off; the pad sets the load rating, not the tendons. Print
  it as a thin, tapering TPU band over the inner face of a wrap link, ridged side
  out, so the same link can be built with or without grip.
bio_scale_mm:
- 40.0
- 150.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: ridge_pitch_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: dermatoglyphics are reported without dimensions; 0.4-1.5 mm is the band a
    single-extrusion TPU print holds as raised ridges
- name: ridge_height_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed; keep below one layer-height step so the ridges print without supports
- name: pad_thickness_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: proposed; thin enough to conform to a bowl radius, thick enough to carry a
    ridge
- name: contact_arc_length_mm
  min: 25.0
  max: 90.0
  unit: mm
  note: the pad-bearing wrap face of one to three links
- name: enclosed_object_diameter_mm
  min: 20.0
  max: 70.0
  unit: mm
  note: design span for the substrate the wrap must hold; upper end from a full-effector-mass
    anchor
- name: substrate_radius_mm
  min: 30.0
  max: 300.0
  unit: mm
  note: concave bowl and convex pipe targets the pad must spread contact over
- name: pad_surface_type
  min: null
  max: null
  unit: null
  note: atelid glabrous ridged pad vs fully furred cebine tail (Bezanson); print as
    a ridged face or as a smooth face, one template switch
- name: design_load_N
  min: 10.0
  max: 80.0
  unit: N
  note: my proposal; the source requires only that the tail sustain the whole mass
    of the animal, without a force
references:
- doi: 10.1002/9781119179313.wbprim0456
  arxiv: null
  title: Prehensile Tail
  year: 2017
  resolved: true
- doi: 10.1002/9781118584538.ieba0396
  arxiv: null
  title: Prehensile tail
  year: 2018
  resolved: true
tags:
- grasp
- wrap
- conform
- adhere
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: same mechanism as blk_prehensile_tail_ventral_friction_pad (seed
  s011, moulded silicone skin on the Doerfler 2023 robot) and partly blk_friction_ridge_tactile_vibration_skin,
  so treat as a merge candidate for pad_plain / pad_scales, not a new family. What
  it adds is the biology-side reference that s011''s card lacks: the glabrous ventrodistal
  pad covered in dermatoglyphics, the requirement that the tail sustain the entire
  mass of the individual, and the above-branch / below-branch posture split, which
  is a load rating for a grip pad. No print evidence at all, so both print lists are
  empty and the plain mechanical argument stands instead: a 1.5-6 mm TPU 95A band
  with 0.4-1.5 mm ridges is a normal FDM skin over any wrap link. bio_scale_mm [40,
  150] is MY estimate of the pad-bearing distal tail of a large atelid - the encyclopedia
  abstracts give no millimetres; print_scale_mm [25, 90] is the contact arc of one
  to three links, sized from the enclosed-diameter span and not from a printed version.
  The two Bezanson entries are near-duplicate encyclopedia articles by the same author
  in different encyclopedias; I cite both because both supplied their abstract to
  me.'
provenance:
  query: Comparative and functional myology of the prehensile tail in New World monkeys
  seed: h02
  source: crossref
  worker: h02
  batch: 1
---

# Dermatoglyphic tail-tip grip pad

Organism: Atelidae (Alouatta, Ateles, Brachyteles, Lagothrix; prehensile-tailed New World monkeys).

Structure. A hairless ventrodistal pad on the underside of the tail tip, its surface covered in friction ridges like palm skin, set on a relatively long tail. It is the face that meets the substrate when the tail wraps a branch or hooks an underside.

Function. It is the gripping surface of a fifth limb that must grasp a substrate and sustain the animal's entire mass while the hands feed, forage, travel or rest. The pad works in above-branch and below-branch postures, and in Ateles and Brachyteles during below-branch suspensory locomotion, so it stays loaded on overhanging surfaces.

Mechanism. Wrap tension in the chain behind the pad presses the ridged skin into the substrate, so the hold comes from a large conformable contact area plus ridge friction rather than from a pinch. The ridges concentrate pressure on their crests and let the soft skin shear and squeeze around surface roughness, which is what stops an overhanging load sliding off; the pad sets the load rating, not the tendons. Print it as a thin, tapering TPU band over the inner face of a wrap link, ridged side out, so the same link can be built with or without grip.

Scale: organism 40 to 150 mm; proposed brick 25 to 90 mm.

References:
- Prehensile Tail (2017), doi:10.1002/9781119179313.wbprim0456
- Prehensile tail (2018), doi:10.1002/9781118584538.ieba0396

Notes. OVERLAP: same mechanism as blk_prehensile_tail_ventral_friction_pad (seed s011, moulded silicone skin on the Doerfler 2023 robot) and partly blk_friction_ridge_tactile_vibration_skin, so treat as a merge candidate for pad_plain / pad_scales, not a new family. What it adds is the biology-side reference that s011's card lacks: the glabrous ventrodistal pad covered in dermatoglyphics, the requirement that the tail sustain the entire mass of the individual, and the above-branch / below-branch posture split, which is a load rating for a grip pad. No print evidence at all, so both print lists are empty and the plain mechanical argument stands instead: a 1.5-6 mm TPU 95A band with 0.4-1.5 mm ridges is a normal FDM skin over any wrap link. bio_scale_mm [40, 150] is MY estimate of the pad-bearing distal tail of a large atelid - the encyclopedia abstracts give no millimetres; print_scale_mm [25, 90] is the contact arc of one to three links, sized from the enclosed-diameter span and not from a printed version. The two Bezanson entries are near-duplicate encyclopedia articles by the same author in different encyclopedias; I cite both because both supplied their abstract to me.
