---
id: blk_asymmetric_ciliary_snap_back_pumping
name: Asymmetric ciliary snap-back pumping stroke
organism: none (artificial magnetic cilia array bonded inside a PDMS microchannel
  loop); biological model is a ciliary carpet that pumps by spatially asymmetric strokes,
  no species named in the source
structure: A multi-row array of sub-millimetre paramagnetic cantilever filaments (200
  um long, 20 um wide, 60 nm thick, 20 um apart) lying on the floor of a closed PDMS
  channel loop 1 mm wide and 300 um deep. A 12.5 mm diametrically magnetised rod rotated
  beside the chip so every filament sees nearly the same field.
function: The beating filaments circulate fluid round the closed loop, reaching 11
  uL/min at 1.4 mm/s centreline speed against a pressure drop of about 1 Pa, which
  the authors give as the highest flow rate reported for a ciliary pump. Reversing
  the sense of field rotation changes the beating pattern and the pumping.
mechanism: On the forward stroke the filament is dragged round by the field and stores
  elastic bending energy; once parts of it exceed 90 degrees to the field the local
  magnetic moment reverses sign between base and tip, which sharpens the bend. When
  elastic torque beats magnetic torque the cilium snaps back and releases that stored
  energy, so the recovery stroke happens on a much shorter time scale than the forward
  stroke and the tip trajectory is spatially asymmetric and time-irreversible, the
  magnetisation flipping during recovery to pull the filament home. Net transport
  therefore comes from a slow-load and fast-release asymmetry inside each compliant
  element rather than from timing between neighbours, and it reverses with the drive
  direction.
bio_scale_mm:
- 0.1
- 0.5
print_scale_mm:
- 25.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
- other
parameters:
- name: cilium_length
  min: 0.1
  max: 0.5
  unit: mm
  note: 200 um in the pumping array, 500 um in the kinematic imaging; about 100 um
    cited as the individual-cilium size versus the magnet
- name: cilium_width
  min: 0.01
  max: 0.02
  unit: mm
  note: 10-20 um; the magnetic number is independent of width, so width is a free
    print parameter
- name: cilium_thickness
  min: 6.0e-05
  max: 7.0e-05
  unit: mm
  note: 60-70 nm NiFe film, entering as I = W*t^3/12, the strongest lever on snap-back
    timing
- name: printed_bristle_diameter
  min: 0.6
  max: 1.2
  unit: mm
  note: my proposal, taken from the pad_bristle library range, since the source film
    thickness is unprintable by FDM
- name: in_row_pitch
  min: 0.02
  max: 0.02
  unit: mm
  note: 20 um spacing in the pumping array; use 1.5-3 mm printed
- name: channel_or_sweep_clearance
  min: 0.3
  max: 0.3
  unit: mm
  note: PDMS loop 1 mm wide by 300 um deep; the printed analog is the gap the brush
    lip sweeps under
- name: drive_frequency
  min: 0.3
  max: 4
  unit: Hz
  note: 0.3 Hz imaged, up to 4 Hz pumped, Re staying 0.09-0.6 in the viscous regime
- name: recovery_to_forward_time_ratio
  min: null
  max: null
  unit: ratio
  note: the source states the asymmetry only qualitatively ('time scale for recovery
    stroke is much smaller'); no numeric ratio is reported
references:
- doi: 10.1038/s41378-018-0010-9
  arxiv: '1807.06765'
  title: Microfluidic pumping using artificial magnetic cilia
  year: 2018
  resolved: true
- doi: 10.1039/c8sm00549d
  arxiv: '1806.03363'
  title: Metachronal motion of artificial magnetic cilia
  year: 2018
  resolved: true
tags:
- brush
- wipe
- clean
- capture
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: pad_bristle, plus a one-way-transport idea that pad_scales and pad_tread
  already own in the library through anisotropic friction; what this card adds is
  directionality from stroke timing in a compliant cantilever instead of from a ratchet
  tooth geometry, and the measured fact that reversing the stroke sense gives a different,
  time-irreversible beating pattern. MEASURED COMPARATIVES the source reports for
  other artificial cilia, all liquid transport with units as given: continuous roll-up
  cilia transitional flow up to 120 um/s with self-pumping metric 0.2 per min; self-assembled
  magnetic bead cilia about 240 um/s; bilayer polyimide/chromium microbeams electrostatically
  actuated over 500 um/s; ferromagnetic PDMS flaps patterned by photolithography actuated
  up to 50 Hz with instantaneous velocities up to about 500 um/s; polymeric cilia
  about 130 um/s; biological ciliary carpets up to 1 mm/s; simulated magnetic cilia
  about 18 uL/min at 3 mm water pressure; this work 11 uL/min, 1.4 mm/s, pressure
  drop about 1 Pa, Mn 3.1, Re 0.09-0.6, dimensionless pumping parameter Pf = U0*Sp^4/(omega*L).
  FABRICATION: nothing printed by any process - the cilia are micromachined NiFe films
  and the channel loop is soft-lithography moulded PDMS, so both evidence lists stay
  empty (the PDMS is a cast part, not a print). DOUBT: the mechanism needs a magnetic
  body force distributed along the filament; a passive TPU brush gets its snap-back
  only from pre-bent or pre-loaded bristles swept by the jaw, so the printed version
  keeps the slow-load and fast-release asymmetry but loses the field-reversal direction
  switch. No brushing force, no removal fraction, no wiping measurement. print_scale_mm
  25-50 mm is a brush-strip length at fingertip-to-segment scale, chosen because the
  source device is a multi-row patch rather than one element; the 60 nm thickness
  cannot carry over, which is why bristle diameter is proposed from the pad_bristle
  range instead.'
provenance:
  query: artificial cilia array
  seed: w003
  source: arxiv
  worker: w003
  batch: 4
---

# Asymmetric ciliary snap-back pumping stroke

Organism: none (artificial magnetic cilia array bonded inside a PDMS microchannel loop); biological model is a ciliary carpet that pumps by spatially asymmetric strokes, no species named in the source.

Structure. A multi-row array of sub-millimetre paramagnetic cantilever filaments (200 um long, 20 um wide, 60 nm thick, 20 um apart) lying on the floor of a closed PDMS channel loop 1 mm wide and 300 um deep. A 12.5 mm diametrically magnetised rod rotated beside the chip so every filament sees nearly the same field.

Function. The beating filaments circulate fluid round the closed loop, reaching 11 uL/min at 1.4 mm/s centreline speed against a pressure drop of about 1 Pa, which the authors give as the highest flow rate reported for a ciliary pump. Reversing the sense of field rotation changes the beating pattern and the pumping.

Mechanism. On the forward stroke the filament is dragged round by the field and stores elastic bending energy; once parts of it exceed 90 degrees to the field the local magnetic moment reverses sign between base and tip, which sharpens the bend. When elastic torque beats magnetic torque the cilium snaps back and releases that stored energy, so the recovery stroke happens on a much shorter time scale than the forward stroke and the tip trajectory is spatially asymmetric and time-irreversible, the magnetisation flipping during recovery to pull the filament home. Net transport therefore comes from a slow-load and fast-release asymmetry inside each compliant element rather than from timing between neighbours, and it reverses with the drive direction.

Scale: organism 0.1 to 0.5 mm; proposed brick 25 to 50 mm.

References:
- Microfluidic pumping using artificial magnetic cilia (2018), doi:10.1038/s41378-018-0010-9
- Metachronal motion of artificial magnetic cilia (2018), doi:10.1039/c8sm00549d

Notes. OVERLAP: pad_bristle, plus a one-way-transport idea that pad_scales and pad_tread already own in the library through anisotropic friction; what this card adds is directionality from stroke timing in a compliant cantilever instead of from a ratchet tooth geometry, and the measured fact that reversing the stroke sense gives a different, time-irreversible beating pattern. MEASURED COMPARATIVES the source reports for other artificial cilia, all liquid transport with units as given: continuous roll-up cilia transitional flow up to 120 um/s with self-pumping metric 0.2 per min; self-assembled magnetic bead cilia about 240 um/s; bilayer polyimide/chromium microbeams electrostatically actuated over 500 um/s; ferromagnetic PDMS flaps patterned by photolithography actuated up to 50 Hz with instantaneous velocities up to about 500 um/s; polymeric cilia about 130 um/s; biological ciliary carpets up to 1 mm/s; simulated magnetic cilia about 18 uL/min at 3 mm water pressure; this work 11 uL/min, 1.4 mm/s, pressure drop about 1 Pa, Mn 3.1, Re 0.09-0.6, dimensionless pumping parameter Pf = U0*Sp^4/(omega*L). FABRICATION: nothing printed by any process - the cilia are micromachined NiFe films and the channel loop is soft-lithography moulded PDMS, so both evidence lists stay empty (the PDMS is a cast part, not a print). DOUBT: the mechanism needs a magnetic body force distributed along the filament; a passive TPU brush gets its snap-back only from pre-bent or pre-loaded bristles swept by the jaw, so the printed version keeps the slow-load and fast-release asymmetry but loses the field-reversal direction switch. No brushing force, no removal fraction, no wiping measurement. print_scale_mm 25-50 mm is a brush-strip length at fingertip-to-segment scale, chosen because the source device is a multi-row patch rather than one element; the 60 nm thickness cannot carry over, which is why bristle diameter is proposed from the pad_bristle range instead.
