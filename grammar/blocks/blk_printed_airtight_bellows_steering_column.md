---
id: blk_printed_airtight_bellows_steering_column
name: Printed airtight bellows steering column
organism: none (engineered parallel continuum manipulator; the source cites parallel
  mechanisms and soft robotics, no organism)
structure: 'A short column between a fixed base and a moving platform: three bellows-type
  artificial muscles printed airtight in TPU filament, set in parallel on a circular
  pattern. The corrugated pressure wall is the print itself, not a cast elastomer
  skin over an internal bladder. No dimensions are given in the abstract.'
function: Aims a platform 0 to 360 degrees in azimuth and up to 45 degrees of inclination
  while also setting its own resistance to load, the duty of a soft wrist that must
  be compliant for safe contact and firm under force. The source names wrist rehabilitation
  as its application.
mechanism: Positive or negative pressure inside each closed bellows extends or shortens
  it axially, and the length difference between the three muscles tilts and rotates
  the platform. The thin convoluted wall stores little bending energy, so the column
  stays soft in steering while the pressure level sets each muscle's axial stiffness;
  stiffness therefore scales with the same supply that moves it. The authors tested
  a single printed bellows under both pressures before assembling the column.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- airtight bellows-type pneumatic artificial muscles with an optimised set of print
  parameters, flexible TPU filament, Jiang 2022
other_print_evidence:
- silicone rubber injected into prefabricated moulds, the route this source replaces;
  mould process unstated, Jiang 2022
actuation:
- pneumatic
- vacuum
parameters:
- name: muscle_count
  min: 3
  max: 3
  unit: count
  note: three muscles in circular parallel distribution
- name: bellows_wall_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; source optimised print parameters for airtightness but the abstract
    gives no thickness
- name: bellows_convolute_pitch_mm
  min: 1.5
  max: 5
  unit: mm
  note: proposed; pitch sets axial strain per unit pressure
- name: muscle_length_mm
  min: 30
  max: 80
  unit: mm
  note: proposed; not reported
- name: column_diameter_mm
  min: 25
  max: 70
  unit: mm
  note: proposed; not reported
- name: inclination_angle_deg
  min: 0
  max: 45
  unit: deg
  note: measured range in the source
- name: steering_angle_deg
  min: 0
  max: 360
  unit: deg
  note: measured range in the source
- name: supply_pressure_kPa
  min: null
  max: null
  unit: kPa
  note: positive and negative pressures both used; the abstract reports no values
references:
- doi: 10.1115/detc2022-91176
  arxiv: null
  title: A Variable Stiffness Continuum Parallel Manipulator With 3D Printed Pneumatic
    Artificial Muscles
  year: 2022
  resolved: true
tags:
- stiffen
- conform
- reach
confidence: 0.7
status: verified
restricted: false
notes: Recorded with pneumatic and vacuum actuation because that is what the source
  used; the batch-02 promotion criterion 2 rules pneumatics out of the gripper bricks,
  so as a brick only the printed geometry transfers - an airtight FDM TPU convoluted
  wall that can be tendon- or host-jaw-loaded instead of pressure-loaded, and the
  print-parameter evidence for making a filament bellows hold positive and negative
  pressure at all. Overlaps blk_yoshimura_hexagonal_facet_bellows_sleeve (corrugated
  axial element) and the stiffness-switching cluster (variable stiffness with no clutch);
  it adds the airtight-TPU-filament print evidence and the claim that a printed wall
  replaces cast silicone. Scale fields are scout proposals - no dimensions in the
  abstract; 0-360 steering makes it a wrist rather than a finger, so print_scale_mm
  sits at wrist size. Confidence is the printability of the wall, which the source
  demonstrated, minus the fact that its actuation is outside the library's actuator
  set. No embedded instruction found.
provenance:
  query: tapered tendon-driven continuum manipulator 3D printed
  seed: c022
  source: crossref
  worker: c022
  batch: 2
---

# Printed airtight bellows steering column

Organism: none (engineered parallel continuum manipulator; the source cites parallel mechanisms and soft robotics, no organism).

Structure. A short column between a fixed base and a moving platform: three bellows-type artificial muscles printed airtight in TPU filament, set in parallel on a circular pattern. The corrugated pressure wall is the print itself, not a cast elastomer skin over an internal bladder. No dimensions are given in the abstract.

Function. Aims a platform 0 to 360 degrees in azimuth and up to 45 degrees of inclination while also setting its own resistance to load, the duty of a soft wrist that must be compliant for safe contact and firm under force. The source names wrist rehabilitation as its application.

Mechanism. Positive or negative pressure inside each closed bellows extends or shortens it axially, and the length difference between the three muscles tilts and rotates the platform. The thin convoluted wall stores little bending energy, so the column stays soft in steering while the pressure level sets each muscle's axial stiffness; stiffness therefore scales with the same supply that moves it. The authors tested a single printed bellows under both pressures before assembling the column.

Scale: organism 30 to 80 mm; proposed brick 40 to 90 mm.

FDM evidence:
- airtight bellows-type pneumatic artificial muscles with an optimised set of print parameters, flexible TPU filament, Jiang 2022

Other print evidence (not FDM):
- silicone rubber injected into prefabricated moulds, the route this source replaces; mould process unstated, Jiang 2022

References:
- A Variable Stiffness Continuum Parallel Manipulator With 3D Printed Pneumatic Artificial Muscles (2022), doi:10.1115/detc2022-91176

Notes. Recorded with pneumatic and vacuum actuation because that is what the source used; the batch-02 promotion criterion 2 rules pneumatics out of the gripper bricks, so as a brick only the printed geometry transfers - an airtight FDM TPU convoluted wall that can be tendon- or host-jaw-loaded instead of pressure-loaded, and the print-parameter evidence for making a filament bellows hold positive and negative pressure at all. Overlaps blk_yoshimura_hexagonal_facet_bellows_sleeve (corrugated axial element) and the stiffness-switching cluster (variable stiffness with no clutch); it adds the airtight-TPU-filament print evidence and the claim that a printed wall replaces cast silicone. Scale fields are scout proposals - no dimensions in the abstract; 0-360 steering makes it a wrist rather than a finger, so print_scale_mm sits at wrist size. Confidence is the printability of the wall, which the source demonstrated, minus the fact that its actuation is outside the library's actuator set. No embedded instruction found.
