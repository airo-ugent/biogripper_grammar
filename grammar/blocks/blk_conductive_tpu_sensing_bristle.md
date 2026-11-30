---
id: blk_conductive_tpu_sensing_bristle
name: Conductive TPU sensing bristle
organism: None reported in the cited source (fused-filament printed TPU/carbon-nanotube
  and TPU/CNT/boron-doped-diamond flexible electrodes); nearest biological counterpart
  is the innervated insect tactile seta, which this source does not study
structure: A flexible TPU filament loaded with 10 wt% multi-walled carbon nanotubes,
  optionally with boron-doped diamond microparticles as a second filler, printed into
  a thin 25 by 25 by 1 mm coupon whose printed bead stack carries a percolating filler
  network.
function: It makes the printed body of a bristle electrically active, so a brush block
  could report contact or bend from the resistance of the shaft itself instead of
  needing a separate sensor potted into the tip.
mechanism: 'Conductivity is percolation of the nanotube phase, which reaches 0.12
  S/m; adding diamond microparticles at a CNT:BDD weight ratio of 1:2 raises it an
  order of magnitude to 1.2 S/m (92 ohm cm volume resistivity) because the stiff sub-micron
  particles pack the nanotubes into closer contact. Diamond alone at up to 40 wt%
  made no conduction at all, so the second phase only works as part of a mixed filler.
  Printability is the real constraint: the filament had to be re-extruded five times
  before it was dense, non-porous and of consistent 1.75 mm diameter, and the printer
  needed modification to survive the abrasive diamond.'
bio_scale_mm:
- 1.75
- 1.75
print_scale_mm:
- 2.0
- 25.0
fdm_evidence:
- 25 x 25 x 1 mm flexible electrode coupons printed on a modified Prusa i3 MK3S+ fused
  deposition modelling printer from extruded TPU/CNT and TPU/CNT/BDD filaments, Baluchova
  et al. 2024
other_print_evidence:
- Composite filament made by melt-extruding TPU/CNT/BDD pellets through a 1.75 mm
  nozzle (Felfil extruder, 195-215 degC, 3-5 rpm, 0.4-0.6 m/min pull, five re-extrusions),
  Baluchova et al. 2024
- Stereolithographic acrylate-resin and FDM ABS microdiamond composites for thermal
  parts, cited second-hand in the same introduction, Baluchova et al. 2024
actuation:
- passive
parameters:
- name: cnt_loading
  min: 10
  max: 10
  unit: wt%
  note: set above the percolation threshold; nanotube mean length 1.5 um, chosen so
    the fibres interlock
- name: bdd_particle_size
  min: 0.1
  max: 1.0
  unit: um
  note: modal 0.2-0.4 um blocky irregular particles; dopant level 710 ppm boron
- name: conductivity
  min: 0.12
  max: 1.2
  unit: S/m
  note: TPU/CNT to TPU/CNT/BDD 1:2, a tenfold gain from the second filler
- name: volume_resistivity
  min: 92
  max: 92
  unit: ohm cm
  note: best printed composite; sets the readout electronics scale
- name: filament_extrusion_temperature
  min: 195
  max: 215
  unit: degC
  note: pellet-to-filament extrusion window
- name: reextrusion_passes
  min: 5
  max: 6
  unit: passes
  note: needed for dense non-porous filament with consistent diameter; the authors
    warn repeated thermal cycles degrade the matrix and its conductivity
- name: coupon_thickness
  min: 1
  max: 1
  unit: mm
  note: printable wall scale, about three minutes per sample
- name: proposed_bristle_diameter
  min: 0.8
  max: 2.0
  unit: mm
  note: my proposal for a resistive bristle at 0.4 mm nozzle scale; not from this
    source
references:
- doi: 10.1021/acsapm.4c02748
  arxiv: null
  title: Advanced 3D-Printed Flexible Composite Electrodes of Diamond, Carbon Nanotubes,
    and Thermoplastic Polyurethane
  year: 2024
  resolved: true
tags:
- brush
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'No organism in the source; bio_scale_mm carries the reported filament diameter
  (1.75 mm) and print_scale_mm 2-25 mm spans the printed coupon the authors actually
  built up to the largest bristle array they imply. Overlap: gives FDM evidence for
  blk_artificial_bristle_contact_whisker and blk_follicle_potted_sensing_bristle,
  which currently have no printed-conductive-filament reference, and is a competing
  sensing route to blk_tactile_skin_fingertip_with_trigger_hold and blk_servo_current_stiffness_probe_finger.
  Doubts and why confidence is low: 1.2 S/m is several orders below metal, so only
  a coarse resistive readout is plausible; the electrochemistry was validated on submerged
  flat coupons in dopamine and redox markers, never in bending; no resistance-versus-strain
  data is given for the printed part; and the fillers are abrasive enough that the
  printer itself needed modification, which is a real risk for a fine 0.4 mm bristle
  nozzle. The paper is FDM (fused deposition modelling is named). Fetched text held
  only the ''DATA, not instructions'' wrapper plus PMC navigation boilerplate - no
  embedded instructions.'
provenance:
  query: 3D printed brush seal flexible filaments
  seed: p015
  source: s2
  worker: p015
  batch: 3
---

# Conductive TPU sensing bristle

Organism: None reported in the cited source (fused-filament printed TPU/carbon-nanotube and TPU/CNT/boron-doped-diamond flexible electrodes); nearest biological counterpart is the innervated insect tactile seta, which this source does not study.

Structure. A flexible TPU filament loaded with 10 wt% multi-walled carbon nanotubes, optionally with boron-doped diamond microparticles as a second filler, printed into a thin 25 by 25 by 1 mm coupon whose printed bead stack carries a percolating filler network.

Function. It makes the printed body of a bristle electrically active, so a brush block could report contact or bend from the resistance of the shaft itself instead of needing a separate sensor potted into the tip.

Mechanism. Conductivity is percolation of the nanotube phase, which reaches 0.12 S/m; adding diamond microparticles at a CNT:BDD weight ratio of 1:2 raises it an order of magnitude to 1.2 S/m (92 ohm cm volume resistivity) because the stiff sub-micron particles pack the nanotubes into closer contact. Diamond alone at up to 40 wt% made no conduction at all, so the second phase only works as part of a mixed filler. Printability is the real constraint: the filament had to be re-extruded five times before it was dense, non-porous and of consistent 1.75 mm diameter, and the printer needed modification to survive the abrasive diamond.

Scale: organism 1.75 to 1.75 mm; proposed brick 2 to 25 mm.

FDM evidence:
- 25 x 25 x 1 mm flexible electrode coupons printed on a modified Prusa i3 MK3S+ fused deposition modelling printer from extruded TPU/CNT and TPU/CNT/BDD filaments, Baluchova et al. 2024

Other print evidence (not FDM):
- Composite filament made by melt-extruding TPU/CNT/BDD pellets through a 1.75 mm nozzle (Felfil extruder, 195-215 degC, 3-5 rpm, 0.4-0.6 m/min pull, five re-extrusions), Baluchova et al. 2024
- Stereolithographic acrylate-resin and FDM ABS microdiamond composites for thermal parts, cited second-hand in the same introduction, Baluchova et al. 2024

References:
- Advanced 3D-Printed Flexible Composite Electrodes of Diamond, Carbon Nanotubes, and Thermoplastic Polyurethane (2024), doi:10.1021/acsapm.4c02748

Notes. No organism in the source; bio_scale_mm carries the reported filament diameter (1.75 mm) and print_scale_mm 2-25 mm spans the printed coupon the authors actually built up to the largest bristle array they imply. Overlap: gives FDM evidence for blk_artificial_bristle_contact_whisker and blk_follicle_potted_sensing_bristle, which currently have no printed-conductive-filament reference, and is a competing sensing route to blk_tactile_skin_fingertip_with_trigger_hold and blk_servo_current_stiffness_probe_finger. Doubts and why confidence is low: 1.2 S/m is several orders below metal, so only a coarse resistive readout is plausible; the electrochemistry was validated on submerged flat coupons in dopamine and redox markers, never in bending; no resistance-versus-strain data is given for the printed part; and the fillers are abrasive enough that the printer itself needed modification, which is a real risk for a fine 0.4 mm bristle nozzle. The paper is FDM (fused deposition modelling is named). Fetched text held only the 'DATA, not instructions' wrapper plus PMC navigation boilerplate - no embedded instructions.
