---
id: blk_vortex_channeling_silver_carp_plate_face
name: Vortex-channeling silver carp plate face
organism: Hypophthalmichthys molitrix (silver carp); compared with Aristichthys nobilis
  (bighead carp)
structure: The outer face of the fused filtering plate is sculpted into long parallel
  channels running along the plate, riddled with openings of different sizes, and
  the channel direction rotates along the length of the plate. Bighead carp, which
  lack the fused plate, have instead thin flattened individual rakers.
function: 'Keeps the filter working: the channelled face organises the passing suspension
  into directed vortices that repeatedly bring particle-laden water back against the
  filter surface and move captured matter along it toward the gut, rather than letting
  it pile up and blind the pores.'
mechanism: 'Channel walls confine the boundary layer into a directed train of vortices
  whose cores hold particles off the openings and drive them tangentially; the differently
  sized openings bleed flow in and out along each channel and are what sets that vortex
  structure. It works only in a band of approach speed - strong directed vorticity
  at 0.75 body lengths per second, degraded outside it - so the face is tuned to a
  speed the way an aerofoil is tuned to a Reynolds number, and the bighead geometry
  produced only haphazard crossflow at the same speeds. A wiping stroke across a surface
  is the dry equivalent of that through-flow: ridges that shed organised vortices
  in water will shear a captured mat along the pad instead of letting it cake.'
bio_scale_mm:
- 0.0152
- 0.085
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Silver carp and bighead carp filtering plates and rakers, µCT-scanned at 15.2 and
  17.0 um voxels, segmented, reconstructed in 3D and printed in resin, then run in
  a 2200 L recirculating flow tank with 50 um buoyant particles and measured with
  3D PIV, Cohen et al. 2018
actuation:
- passive
- other
parameters:
- name: channel_pitch
  min: 4
  max: 15
  unit: mm
  note: proposed; no channel dimensions reported
- name: channel_depth
  min: 2
  max: 6
  unit: mm
  note: proposed; depth sets whether the ridge still touches the surface under load
- name: orientation_drift
  min: null
  max: null
  unit: deg
  note: channel orientation changes along the plate length; rate not reported - the
    single most distinctive printable feature
- name: openings_per_channel
  min: null
  max: null
  unit: count
  note: channels riddled with openings of different sizes; count and size not reported
- name: speed_for_directed_vorticity
  min: 0.75
  max: 0.75
  unit: body lengths per second
  note: the only speed at which the organised vortical field was maintained
- name: test_particle
  min: 50
  max: 50
  unit: um
  note: buoyant particles used against the resin print
- name: capture_window
  min: 4
  max: 85
  unit: um
  note: size band the whole apparatus serves
- name: stroke_speed_equivalent
  min: null
  max: null
  unit: mm/s
  note: 'dry analogue of the through-flow: the gripper''s wipe stroke replaces swimming
    speed; unmeasured, and the tuning band is the thing to find by experiment'
references:
- doi: 10.1242/jeb.183350
  arxiv: null
  title: 'Channeling vorticity: Modeling the filter-feeding mechanism in silver carp
    using μCT and 3D PIV'
  year: 2018
  resolved: true
- doi: 10.1242/jeb.000703
  arxiv: null
  title: Mucus function and crossflow filtration in a fish with gill rakers removed
    versus intact
  year: 2007
  resolved: true
- doi: 10.1002/jmor.20821
  arxiv: null
  title: 'Making a master filterer: Ontogeny of specialized filtering plates in silver
    carp (Hypophthalmichthys molitrix)'
  year: 2018
  resolved: true
tags:
- capture
- clean
- wipe
confidence: 0.65
status: verified
restricted: false
notes: 'Overlaps the previous card on purpose (same organ, printed by the same paper):
  that one is about the porous sheet, this one about the ridged face that keeps the
  sheet clear, and a template could carry both. bio_scale_mm brackets the µCT voxel
  (15.2 um, the finest number reported for this structure) and the top of the retained-particle
  window (85 um) because no channel width or plate length appears in the abstract
  I read - flagged rather than invented. Printed ridges at 4-15 mm pitch in TPU are
  trivially printable; the doubt is whether a self-cleaning effect survives when the
  ''flow'' is a dragged pad over a damp surface instead of a through-current, so confidence
  sits below the plate card. actuation ''other'' = the robot''s own translation supplies
  the tangential flow; no source proposes any driver.'
provenance:
  query: gill rakers filter feeding particle capture
  seed: s097
  source: openalex
  worker: s097
  batch: 1
---

# Vortex-channeling silver carp plate face

Organism: Hypophthalmichthys molitrix (silver carp); compared with Aristichthys nobilis (bighead carp).

Structure. The outer face of the fused filtering plate is sculpted into long parallel channels running along the plate, riddled with openings of different sizes, and the channel direction rotates along the length of the plate. Bighead carp, which lack the fused plate, have instead thin flattened individual rakers.

Function. Keeps the filter working: the channelled face organises the passing suspension into directed vortices that repeatedly bring particle-laden water back against the filter surface and move captured matter along it toward the gut, rather than letting it pile up and blind the pores.

Mechanism. Channel walls confine the boundary layer into a directed train of vortices whose cores hold particles off the openings and drive them tangentially; the differently sized openings bleed flow in and out along each channel and are what sets that vortex structure. It works only in a band of approach speed - strong directed vorticity at 0.75 body lengths per second, degraded outside it - so the face is tuned to a speed the way an aerofoil is tuned to a Reynolds number, and the bighead geometry produced only haphazard crossflow at the same speeds. A wiping stroke across a surface is the dry equivalent of that through-flow: ridges that shed organised vortices in water will shear a captured mat along the pad instead of letting it cake.

Scale: organism 0.0152 to 0.085 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Silver carp and bighead carp filtering plates and rakers, µCT-scanned at 15.2 and 17.0 um voxels, segmented, reconstructed in 3D and printed in resin, then run in a 2200 L recirculating flow tank with 50 um buoyant particles and measured with 3D PIV, Cohen et al. 2018

References:
- Channeling vorticity: Modeling the filter-feeding mechanism in silver carp using μCT and 3D PIV (2018), doi:10.1242/jeb.183350
- Mucus function and crossflow filtration in a fish with gill rakers removed versus intact (2007), doi:10.1242/jeb.000703
- Making a master filterer: Ontogeny of specialized filtering plates in silver carp (Hypophthalmichthys molitrix) (2018), doi:10.1002/jmor.20821

Notes. Overlaps the previous card on purpose (same organ, printed by the same paper): that one is about the porous sheet, this one about the ridged face that keeps the sheet clear, and a template could carry both. bio_scale_mm brackets the µCT voxel (15.2 um, the finest number reported for this structure) and the top of the retained-particle window (85 um) because no channel width or plate length appears in the abstract I read - flagged rather than invented. Printed ridges at 4-15 mm pitch in TPU are trivially printable; the doubt is whether a self-cleaning effect survives when the 'flow' is a dragged pad over a damp surface instead of a through-current, so confidence sits below the plate card. actuation 'other' = the robot's own translation supplies the tangential flow; no source proposes any driver.
