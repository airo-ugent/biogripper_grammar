---
id: blk_katydid_foreleg_tympanum_and_trachea
name: Katydid foreleg tympanum and trachea
organism: Copiphora gorgonensis (neotropical katydid, Tettigoniidae), foreleg tympanic
  membranes, pinna flap and acoustic trachea
structure: Two thin membranes set in the foreleg tibia, one facing out under a rigid
  sclerotised pinna flap and one facing the body interior, each backed into a tracheal
  canal that runs through the thorax. The canal begins at a narrow spiracle opening
  and widens exponentially toward the internal volume.
function: Provides dual-input ultrasound hearing for conspecific calling and bat evasion,
  with sharply tuned sensitivity in the 70-110 kHz band, from an ear whose parts are
  far below the size a conventional eardrum would need.
mechanism: Each membrane is loaded from both faces, externally by the pinna and internally
  by the tracheal path, so the pair behaves as a miniature pressure-difference receiver.
  The spiracle filters the spectrum and the exponential canal acts as an acoustic
  transformer, adding 17-21 dB and preserving the 1.3-cycle inter-tympanic phase shift
  measured at 23 kHz in living insects.
bio_scale_mm:
- 0.2
- 2.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Scaled pinna-tympanum assemblies with flexible TPU membranes and rigid PLA pinnae,
  and a scaled complete acoustic trachea, described as a multi-material 3D printed
  assembly without naming the process, Islam 2025
actuation:
- passive
parameters:
- name: scale_factor
  min: null
  max: null
  unit: '-'
  note: the models are scaled copies of the insect ear; the factor is not stated in
    the text I could read
- name: canal_profile
  min: null
  max: null
  unit: '-'
  note: exponential widening from the spiracle inward; no length, aperture or taper
    ratio reported
- name: spiracle_inlet
  min: null
  max: null
  unit: mm
  note: narrow inlet that acts as a spectral filter; size not reported
- name: tracheal_gain_dB
  min: 17
  max: 21
  unit: dB
  note: amplification attributed to the exponential canal and reproduced by the scaled
    print
- name: gain_band_kHz
  min: 70
  max: 110
  unit: kHz
  note: ultrasonic gain band of the TPU membrane paired with the PLA pinna, matching
    the in vivo bat-detection band
- name: intertympanic_phase_shift
  min: 1.3
  max: 1.3
  unit: cycles at 23 kHz
  note: phase relation preserved by the printed trachea, in line with simulations
- name: membrane_vs_frame
  min: null
  max: null
  unit: '-'
  note: soft compliant membrane over a rigid frame reproduces the pressure-driven
    vibration pattern; no membrane thickness reported
references:
- doi: 10.1101/2025.10.24.684398
  arxiv: null
  title: First high-fidelity scaled 3D-printed models of insect tympanic membrane
    and acoustic trachea preserving their acoustic function
  year: 2025
  resolved: true
- doi: 10.1016/j.csbj.2025.12.003
  arxiv: null
  title: Scaled 3D-printed models of insect outer-ear with tympanic membranes and
    acoustic trachea preserving key acoustic features
  year: 2025
  resolved: true
tags:
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Strongest printed-evidence case in this seed: an insect body part (katydid
  foreleg ear) scaled up and printed in a soft and a rigid material at once, reproducing
  the animal''s function. Candid limitation: the mechanism is acoustic, so it has
  no wiping, scraping or brushing function and I rate it low for the brick library;
  the only transfer I would keep is a thin compliant TPU membrane stretched over a
  rigid frame as a conformal diaphragm skin, and an exponential internal canal that
  could route fluid or a cable while stiffening the shell. Nearest existing bricks
  are `pad_pocket` (recess for a sensor element) and `pad_core` (skin over a compliant
  interior); no overlap of mechanism is claimed, only of fabrication. bio_scale_mm
  [0.2, 2] is source-unreported: the abstracts say only that the anatomy is miniature/microscale,
  so the range marks that order of size, and print_scale_mm [30, 70] is my proposal
  for a fingertip segment because the papers give no model dimensions. fdm_evidence
  left empty on purpose: the sources name TPU membranes and PLA pinnae but never say
  FDM, FFF, fused filament or filament printer, so by the brief the prints are logged
  under other_print_evidence. Only the bioRxiv landing page (abstract, no Methods)
  and the two abstracts were readable, so membrane thickness, scale factor, and print
  parameters are unverified; the confidence of 0.45 reflects that a 5-150 mm FDM print
  can carry a taut thin membrane and a sub-millimetre canal only with care.'
provenance:
  query: 3D printed insect claw
  seed: c022
  source: s2
  worker: c022
  batch: 4
---

# Katydid foreleg tympanum and trachea

Organism: Copiphora gorgonensis (neotropical katydid, Tettigoniidae), foreleg tympanic membranes, pinna flap and acoustic trachea.

Structure. Two thin membranes set in the foreleg tibia, one facing out under a rigid sclerotised pinna flap and one facing the body interior, each backed into a tracheal canal that runs through the thorax. The canal begins at a narrow spiracle opening and widens exponentially toward the internal volume.

Function. Provides dual-input ultrasound hearing for conspecific calling and bat evasion, with sharply tuned sensitivity in the 70-110 kHz band, from an ear whose parts are far below the size a conventional eardrum would need.

Mechanism. Each membrane is loaded from both faces, externally by the pinna and internally by the tracheal path, so the pair behaves as a miniature pressure-difference receiver. The spiracle filters the spectrum and the exponential canal acts as an acoustic transformer, adding 17-21 dB and preserving the 1.3-cycle inter-tympanic phase shift measured at 23 kHz in living insects.

Scale: organism 0.2 to 2 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Scaled pinna-tympanum assemblies with flexible TPU membranes and rigid PLA pinnae, and a scaled complete acoustic trachea, described as a multi-material 3D printed assembly without naming the process, Islam 2025

References:
- First high-fidelity scaled 3D-printed models of insect tympanic membrane and acoustic trachea preserving their acoustic function (2025), doi:10.1101/2025.10.24.684398
- Scaled 3D-printed models of insect outer-ear with tympanic membranes and acoustic trachea preserving key acoustic features (2025), doi:10.1016/j.csbj.2025.12.003

Notes. Strongest printed-evidence case in this seed: an insect body part (katydid foreleg ear) scaled up and printed in a soft and a rigid material at once, reproducing the animal's function. Candid limitation: the mechanism is acoustic, so it has no wiping, scraping or brushing function and I rate it low for the brick library; the only transfer I would keep is a thin compliant TPU membrane stretched over a rigid frame as a conformal diaphragm skin, and an exponential internal canal that could route fluid or a cable while stiffening the shell. Nearest existing bricks are `pad_pocket` (recess for a sensor element) and `pad_core` (skin over a compliant interior); no overlap of mechanism is claimed, only of fabrication. bio_scale_mm [0.2, 2] is source-unreported: the abstracts say only that the anatomy is miniature/microscale, so the range marks that order of size, and print_scale_mm [30, 70] is my proposal for a fingertip segment because the papers give no model dimensions. fdm_evidence left empty on purpose: the sources name TPU membranes and PLA pinnae but never say FDM, FFF, fused filament or filament printer, so by the brief the prints are logged under other_print_evidence. Only the bioRxiv landing page (abstract, no Methods) and the two abstracts were readable, so membrane thickness, scale factor, and print parameters are unverified; the confidence of 0.45 reflects that a 5-150 mm FDM print can carry a taut thin membrane and a sub-millimetre canal only with care.
