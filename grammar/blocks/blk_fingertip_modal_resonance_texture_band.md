---
id: blk_fingertip_modal_resonance_texture_band
name: Fingertip modal resonance texture band
organism: Homo sapiens (human fingertip soft-tissue envelope)
structure: 'The same graded pad read as a resonator: a soft, nearly incompressible
  envelope bonded to a rigid backing (the bone, and the 170 MPa nail plate behind
  it) with a stiff 0.4 mm skin on the free face, 15 by 18 by 28 mm overall. The model
  deliberately leaves the fingerprint ridges out, because that surface detail does
  not move the bulk vibration modes.'
function: It gives the fingertip a small set of natural ways of shaking below the
  250 Hz band where human touch is most sensitive, and filters which sliding contacts
  and vibrations reach the receptors. For a brick that wipes or brushes, that filtering
  is what turns a stroke across a texture into a readable signal.
mechanism: 'Modal analysis finds seven characteristic modes at or below about 257
  Hz - torsion about the distal phalanx, rotation about the lateral axis, a lateral
  sway at the tip, a breathing mode that pulls the contact centre inward while the
  sides push outward, and three out-of-phase normal-motion patterns - with the eighth
  mode only at 295 Hz. Tissue damping is low, a loss factor of 0.10 to 0.11, so harmonic
  forces applied at the centre of the contact excite some of those modes much harder
  than others and the sliding pad acts as a direction- and position-selective mechanical
  filter. Depth sorts the band as well: 63 to 250 Hz strains the deep layer that holds
  the high-frequency endings, while below about 31.5 Hz the strain concentrates near
  the surface.'
bio_scale_mm:
- 15.0
- 28.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: mode_band_hz
  min: 25.0
  max: 260.0
  unit: Hz
  note: seven modes at or below ~257 Hz, eighth at 295.1 Hz; human vibratory peak
    sensitivity near 250 Hz
- name: soft_layer_thickness_mm
  min: 3.5
  max: 15.0
  unit: mm
  note: sum of the modelled tissue layers up to the pad height
- name: backing_modulus_mpa
  min: 1.0
  max: 170.0
  unit: MPa
  note: nail bed to nail plate - the hard back stop the soft core needs
- name: structural_loss_factor
  min: 0.1
  max: 0.11
  unit: dimensionless
  note: low damping is what makes the resonances useful
- name: probe_radius_mm
  min: 2.0
  max: 2.0
  unit: mm
  note: 2 mm cylindrical probe used for the indentation whose impedance gave the damping
- name: pad_width_mm
  min: 15.0
  max: 25.0
  unit: mm
  note: human fingertip width 18 mm
references:
- doi: 10.3390/app11125709
  arxiv: null
  title: Free and Forced Vibration Modes of the Human Fingertip
  year: 2021
  resolved: true
tags:
- brush
- wipe
- clean
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'Weakest card in the set and offered as a design constraint more than a brick:
  the mechanism is real but the frequencies come from an FE model, nothing was printed,
  and a TPU lattice has to land in the band with modulus and mass both drifting with
  slicing, hence 0.35. No clean home in the registry - it most likely belongs as a
  parameter of the graded-pad card or as a pocket in `pad_pocket` (which already carries
  a Hall taxel) rather than as its own brick. The linear-elastic model is only valid
  for small deformations, which the authors handled by keeping excitation small, so
  the quoted band applies to a lightly loaded sliding touch, not to a pressed wipe.
  Shares the printed-evidence gap with seeds s051, s052 and s058.'
provenance:
  query: human fingertip pulp mechanics contact
  seed: s049
  source: openalex
  worker: s049
  batch: 1
---

# Fingertip modal resonance texture band

Organism: Homo sapiens (human fingertip soft-tissue envelope).

Structure. The same graded pad read as a resonator: a soft, nearly incompressible envelope bonded to a rigid backing (the bone, and the 170 MPa nail plate behind it) with a stiff 0.4 mm skin on the free face, 15 by 18 by 28 mm overall. The model deliberately leaves the fingerprint ridges out, because that surface detail does not move the bulk vibration modes.

Function. It gives the fingertip a small set of natural ways of shaking below the 250 Hz band where human touch is most sensitive, and filters which sliding contacts and vibrations reach the receptors. For a brick that wipes or brushes, that filtering is what turns a stroke across a texture into a readable signal.

Mechanism. Modal analysis finds seven characteristic modes at or below about 257 Hz - torsion about the distal phalanx, rotation about the lateral axis, a lateral sway at the tip, a breathing mode that pulls the contact centre inward while the sides push outward, and three out-of-phase normal-motion patterns - with the eighth mode only at 295 Hz. Tissue damping is low, a loss factor of 0.10 to 0.11, so harmonic forces applied at the centre of the contact excite some of those modes much harder than others and the sliding pad acts as a direction- and position-selective mechanical filter. Depth sorts the band as well: 63 to 250 Hz strains the deep layer that holds the high-frequency endings, while below about 31.5 Hz the strain concentrates near the surface.

Scale: organism 15 to 28 mm; proposed brick 20 to 40 mm.

References:
- Free and Forced Vibration Modes of the Human Fingertip (2021), doi:10.3390/app11125709

Notes. Weakest card in the set and offered as a design constraint more than a brick: the mechanism is real but the frequencies come from an FE model, nothing was printed, and a TPU lattice has to land in the band with modulus and mass both drifting with slicing, hence 0.35. No clean home in the registry - it most likely belongs as a parameter of the graded-pad card or as a pocket in `pad_pocket` (which already carries a Hall taxel) rather than as its own brick. The linear-elastic model is only valid for small deformations, which the authors handled by keeping excitation small, so the quoted band applies to a lightly loaded sliding touch, not to a pressed wipe. Shares the printed-evidence gap with seeds s051, s052 and s058.
