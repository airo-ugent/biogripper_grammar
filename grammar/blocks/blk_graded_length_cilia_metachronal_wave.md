---
id: blk_graded_length_cilia_metachronal_wave
name: Graded-length cilia metachronal wave carpet
organism: 'none (artificial ciliary carpet: rows of paramagnetic NiFe micro-filaments
  clamped to a glass substrate); the biological model named in the sources is a metachronally
  beating motile-cilium carpet of a bronchial/airway epithelium, no species given'
structure: Rows of thin paramagnetic filaments 60-600 um long, 10 um wide and 60 nm
  thick, fixed at one end to a flat substrate; within a row every filament has the
  same material and cross-section but its length ramps linearly along the row (in-row
  spacing 50 um, rows 1 mm apart, whole array 3 mm long). A 12 mm rotating permanent
  magnet exposes the carpet to one uniform field.
function: The carpet beats as a travelling wave that pumps fluid and carries suspended
  particles along the array, the wave running from short filaments toward long ones.
  In the biological model the same coordination moves mucus and the particulates trapped
  in it off the airway surface, which is the cleaning action a printed brush would
  copy.
mechanism: 'A filament''s phase is set by its own balance of magnetic driving torque
  against elastic restoring torque (the magnetic number Mn, linear in filament length
  and independent of filament width), so short stiff filaments reach maximum bend
  and start the snap-back at a smaller magnet angle than long compliant ones. Cycle-completion
  time then rises almost linearly across the array and a constant-speed metachronal
  wave emerges from a single uniform drive with no per-element control. Wave speed
  collapsed on Mn per unit length alone: it was unchanged by drive frequency (SpL
  6.6-9.3 per mm) and unchanged when the in-row spacing was opened 3x and 6x (150
  and 300 um), so the coupling here is elastic/magnetic and not hydrodynamic as in
  real cilia; placing the different-Mn filaments ahead of and behind one another instead
  of side by side converts the laeoplectic wave into symplectic or antiplectic, and
  antiplectic metachrony gives the larger net flow.'
bio_scale_mm:
- 0.06
- 3.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
- other
parameters:
- name: filament_length_ramp
  min: 1.2
  max: 10
  unit: ratio longest/shortest
  note: source ramps 60 um to 600 um linearly along a 3 mm row; beating phase is proportional
    to filament length
- name: bristle_length_ramp_print
  min: 3
  max: 12
  unit: mm
  note: my extrapolation of the same linear ramp onto a 20-60 mm TPU pad, not a source
    value; keeps bristles inside the pad_bristle height range
- name: in_row_pitch
  min: 0.05
  max: 0.3
  unit: mm
  note: 50 um nominal, 150 and 300 um tested with no change in wave speed, so pitch
    is kinematically free; use a 1.5-4 mm printed pitch
- name: row_spacing
  min: 1
  max: 1
  unit: mm
  note: rows 1 mm apart in the source carpet; scale to 5-12 mm on a printed pad
- name: magnetic_number_Mn
  min: 0
  max: 4.9
  unit: dimensionless
  note: magnetic-to-elastic moment ratio, Mn = B*L/(W*t*mu0*E*I)^0.5 with I = W*t^3/12;
    linear in length, width cancels; held near 3.1 in the companion pumping runs
- name: sperm_number_Sp
  min: 0
  max: 6.5
  unit: dimensionless
  note: viscous-to-elastic ratio L*(omega*xi/EI)^0.25 with xi = 4*pi*mu; varied with
    drive frequency but the wave kinematics ignored it
- name: drive_frequency
  min: 0.3
  max: 4
  unit: Hz
  note: 0.5 Hz in the metachrony figures, 0.3 Hz in beating imaging, up to 4 Hz tested
    (Re max 0.02)
- name: metachrony_gain
  min: 3
  max: 10
  unit: x vs synchronous beating
  note: about 3x propulsion and 10x efficiency for natural metachronal cilia, quoted
    in the source introduction
references:
- doi: 10.1039/c8sm00549d
  arxiv: '1806.03363'
  title: Metachronal motion of artificial magnetic cilia
  year: 2018
  resolved: true
- doi: 10.1038/s41378-018-0010-9
  arxiv: '1807.06765'
  title: Microfluidic pumping using artificial magnetic cilia
  year: 2018
  resolved: true
- doi: 10.1103/physrevlett.107.014501
  arxiv: '1103.3122'
  title: Collective beating of artificial microcilia
  year: 2011
  resolved: true
- doi: 10.1021/acs.jpcc.0c09089
  arxiv: '2011.03347'
  title: Template-Free Preparation of Thermoresponsive Magnetic Cilia Compatible with
    Biological Conditions
  year: 2020
  resolved: true
- doi: 10.1098/rsif.2023.0021
  arxiv: '2301.06470'
  title: The 3D coarse-graining formulation of interacting elastohydrodynamic filaments
    and multi-body microhydrodynamics
  year: 2023
  resolved: true
tags:
- brush
- wipe
- clean
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: restates pad_bristle (pitch 1-3 mm, bristle height 2-8 mm, TPU 95A)
  and adds what that brick lacks - a longitudinal compliance ramp that converts one
  uniform jaw sweep into a sequential travelling contact wave with no per-element
  actuation; the directionality theme also touches pad_scales and pad_tread, but the
  carrier here is an array of cantilevers, not a tread face. FABRICATION: nothing
  printed in any of these sources, hence both evidence lists are empty - NiFe surface
  micromachining with two-mask lithography, copper sacrificial release and titanium
  anchors (Hanasoge 2018a/b); soft lithography plus colloidal self-assembly of magnetic
  rods (Coq 2011, abstract only); template-free thermoresponsive assembly of polymer-coated
  maghemite nanoparticles (Grein-Iankovski 2020). MEASURED VALUES from the companion
  array, for scaling: 200 um x 20 um x 60 nm cilia at 20 um pitch; 500 um x 10 um
  x 70 nm imaged at 0.3 Hz; Re 0.09-0.6; up to 11 uL/min, 1.4 mm/s centreline speed,
  pressure drop about 1 Pa. From Grein-Iankovski 2020: filament length tunable 10-100
  um by nanoparticle concentration, aspect ratio up to 100, persistence length about
  8 um, coverage 0.02 to 0.04 and up to 0.1 filament per um2 at 0.005/0.01/0.05 wt%
  (length +130% and +350%, thickness +26% and +45% for 2x and 10x concentration),
  assembly field 40 mT in a 0.6 cm gap between 10x10x1 cm ferrite magnets, 50 C for
  30 min with assembly visible at 37 C inside 10 min, LCST about 25 C in PBS, actuating
  Nd magnet 0.4 T at its surface held 3-6 cm away, cilia robust over several hours
  of actuation, 5 um silica particles and 25 um silicone-oil droplets manipulated
  at 10 uL/min flux, 100-200 filaments measured per distribution, and earlier mould-free
  cilia up to 6000 um at aspect ratio 120; biological cilia are reported at 0.15-0.30
  um diameter and a few um up to millimetre lengths. DOUBT: their compliance comes
  from persistence length at low force, which a solid TPU bristle reproduces only
  geometrically (length cubed, diameter to the fourth), and the transport measured
  is of 3 um fluorescent beads and droplets in water at Re far below 1 inside a 300
  um-deep channel - never of adherent debris off a solid surface. There is no brushing
  force, no wiping or removal fraction and no FDM build in this seed, so the class
  gate fails and this card is a layout rule, not cleaning evidence. print_scale_mm
  20-60 mm is a fingertip pad chosen to sit inside pad_bristle''s 8-30 mm pad plus
  a root plate, with the ramp running along the 40 mm sweep direction. Fetched full
  texts carry only the fetcher''s own ''DATA, not instructions:'' header line; no
  embedded instructions were found or followed.'
provenance:
  query: artificial cilia array
  seed: w003
  source: arxiv
  worker: w003
  batch: 4
---

# Graded-length cilia metachronal wave carpet

Organism: none (artificial ciliary carpet: rows of paramagnetic NiFe micro-filaments clamped to a glass substrate); the biological model named in the sources is a metachronally beating motile-cilium carpet of a bronchial/airway epithelium, no species given.

Structure. Rows of thin paramagnetic filaments 60-600 um long, 10 um wide and 60 nm thick, fixed at one end to a flat substrate; within a row every filament has the same material and cross-section but its length ramps linearly along the row (in-row spacing 50 um, rows 1 mm apart, whole array 3 mm long). A 12 mm rotating permanent magnet exposes the carpet to one uniform field.

Function. The carpet beats as a travelling wave that pumps fluid and carries suspended particles along the array, the wave running from short filaments toward long ones. In the biological model the same coordination moves mucus and the particulates trapped in it off the airway surface, which is the cleaning action a printed brush would copy.

Mechanism. A filament's phase is set by its own balance of magnetic driving torque against elastic restoring torque (the magnetic number Mn, linear in filament length and independent of filament width), so short stiff filaments reach maximum bend and start the snap-back at a smaller magnet angle than long compliant ones. Cycle-completion time then rises almost linearly across the array and a constant-speed metachronal wave emerges from a single uniform drive with no per-element control. Wave speed collapsed on Mn per unit length alone: it was unchanged by drive frequency (SpL 6.6-9.3 per mm) and unchanged when the in-row spacing was opened 3x and 6x (150 and 300 um), so the coupling here is elastic/magnetic and not hydrodynamic as in real cilia; placing the different-Mn filaments ahead of and behind one another instead of side by side converts the laeoplectic wave into symplectic or antiplectic, and antiplectic metachrony gives the larger net flow.

Scale: organism 0.06 to 3 mm; proposed brick 20 to 60 mm.

References:
- Metachronal motion of artificial magnetic cilia (2018), doi:10.1039/c8sm00549d
- Microfluidic pumping using artificial magnetic cilia (2018), doi:10.1038/s41378-018-0010-9
- Collective beating of artificial microcilia (2011), doi:10.1103/physrevlett.107.014501
- Template-Free Preparation of Thermoresponsive Magnetic Cilia Compatible with Biological Conditions (2020), doi:10.1021/acs.jpcc.0c09089
- The 3D coarse-graining formulation of interacting elastohydrodynamic filaments and multi-body microhydrodynamics (2023), doi:10.1098/rsif.2023.0021

Notes. OVERLAP: restates pad_bristle (pitch 1-3 mm, bristle height 2-8 mm, TPU 95A) and adds what that brick lacks - a longitudinal compliance ramp that converts one uniform jaw sweep into a sequential travelling contact wave with no per-element actuation; the directionality theme also touches pad_scales and pad_tread, but the carrier here is an array of cantilevers, not a tread face. FABRICATION: nothing printed in any of these sources, hence both evidence lists are empty - NiFe surface micromachining with two-mask lithography, copper sacrificial release and titanium anchors (Hanasoge 2018a/b); soft lithography plus colloidal self-assembly of magnetic rods (Coq 2011, abstract only); template-free thermoresponsive assembly of polymer-coated maghemite nanoparticles (Grein-Iankovski 2020). MEASURED VALUES from the companion array, for scaling: 200 um x 20 um x 60 nm cilia at 20 um pitch; 500 um x 10 um x 70 nm imaged at 0.3 Hz; Re 0.09-0.6; up to 11 uL/min, 1.4 mm/s centreline speed, pressure drop about 1 Pa. From Grein-Iankovski 2020: filament length tunable 10-100 um by nanoparticle concentration, aspect ratio up to 100, persistence length about 8 um, coverage 0.02 to 0.04 and up to 0.1 filament per um2 at 0.005/0.01/0.05 wt% (length +130% and +350%, thickness +26% and +45% for 2x and 10x concentration), assembly field 40 mT in a 0.6 cm gap between 10x10x1 cm ferrite magnets, 50 C for 30 min with assembly visible at 37 C inside 10 min, LCST about 25 C in PBS, actuating Nd magnet 0.4 T at its surface held 3-6 cm away, cilia robust over several hours of actuation, 5 um silica particles and 25 um silicone-oil droplets manipulated at 10 uL/min flux, 100-200 filaments measured per distribution, and earlier mould-free cilia up to 6000 um at aspect ratio 120; biological cilia are reported at 0.15-0.30 um diameter and a few um up to millimetre lengths. DOUBT: their compliance comes from persistence length at low force, which a solid TPU bristle reproduces only geometrically (length cubed, diameter to the fourth), and the transport measured is of 3 um fluorescent beads and droplets in water at Re far below 1 inside a 300 um-deep channel - never of adherent debris off a solid surface. There is no brushing force, no wiping or removal fraction and no FDM build in this seed, so the class gate fails and this card is a layout rule, not cleaning evidence. print_scale_mm 20-60 mm is a fingertip pad chosen to sit inside pad_bristle's 8-30 mm pad plus a root plate, with the ramp running along the 40 mm sweep direction. Fetched full texts carry only the fetcher's own 'DATA, not instructions:' header line; no embedded instructions were found or followed.
