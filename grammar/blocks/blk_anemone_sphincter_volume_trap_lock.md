---
id: blk_anemone_sphincter_volume_trap_lock
name: Anemone sphincter volume-trap lock
organism: Actiniaria (sea anemones)
structure: A hollow water column closed at the base and open through a pharynx at
  the top, with longitudinal retractor muscles on inward-projecting septa, radial
  fibres, a strong circular sphincter at the base of the oral disc, ciliated siphonoglyphs
  that pump water back in, and a fibre-reinforced gelatinous mesoglea as wall.
function: With the mouth shut the column stands tall and rigid for feeding; disturbed,
  the anemone expels the water, draws the disc and tentacles inside and clamps the
  sphincter, then reinflates slowly.
mechanism: Closing the sphincter decides whether the enclosed volume is trapped, and
  trapped water is nearly incompressible, so pressure transmitted through the column
  makes the whole body stiff and shape-holding while venting makes it compliant. Stiffness
  is switched by a valve rather than by changing material or adding muscle force,
  and the elastic fibre-reinforced mesoglea stores the energy that returns the shape.
  The same arrangement sets the direction of deformation, radial fibres opening the
  pharynx while longitudinal muscles shorten the column.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- hydraulic
parameters:
- name: trapped fluid volume
  min: 5
  max: 200
  unit: mL
  note: mine, scaled to a printed column; Kier 2012 gives no size
- name: column length to diameter
  min: 1
  max: 4
  unit: ratio
  note: mine; dr/dl = -r/2l means an elongate column changes length most for a given
    diameter change
- name: valve pinch length
  min: 3
  max: 15
  unit: mm
  note: mine; a wedge pinch that self-locks, so the hold costs no power
- name: vent bore diameter
  min: 0.5
  max: 4.0
  unit: mm
  note: mine; sets how fast the brick goes from rigid to compliant, the analogue of
    the sphincter opening
- name: elastic liner thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: mine; the mesoglea analogue, a passive shape-return element
- name: wall reinforcement wrap angle
  min: 45
  max: 65
  unit: deg
  note: crossed-helical reinforcement of the column, same magic-angle argument as
    the first card of this seed
- name: stiff to soft bending-stiffness ratio
  min: 1.5
  max: 10
  unit: ratio
  note: mine; Kier 2012 is qualitative about trapped versus vented volume and gives
    no measurement
- name: hold pressure
  min: null
  max: null
  unit: kPa
  note: no source value
references:
- doi: 10.1242/jeb.056549
  arxiv: null
  title: The diversity of hydrostatic skeletons
  year: 2012
  resolved: true
tags:
- stiffen
- lock
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'One reference only, and it is a Commentary that is qualitative on the anemone,
  so most parameters are flagged mine and confidence is the lowest of the seed. The
  transferable idea is switching stiffness with a valve that traps an incompressible
  volume, giving a zero-power hold, which is what the brief asks locks and stiffening
  for; the printable form is a tendon-pulled self-wedging pinch valve over a sealed
  TPU chamber, with no pump needed once trapped. Overlap: blk_ratchet and blk_bird_tendon_lock
  also give zero-power holds but by mechanical catch, so the curator may treat this
  as a merge rather than a new brick, and it stays fluidic, which criterion 2 blocks.
  Untested risk: a leak-tight printed seal and a valve seat that survives cycling
  in TPU 95A. bio_scale_mm is my estimate of anemone column size, the source gives
  none.'
provenance:
  query: hydrostatic skeleton muscle stiffness worm
  seed: s042
  source: openalex
  worker: s042
  batch: 1
---

# Anemone sphincter volume-trap lock

Organism: Actiniaria (sea anemones).

Structure. A hollow water column closed at the base and open through a pharynx at the top, with longitudinal retractor muscles on inward-projecting septa, radial fibres, a strong circular sphincter at the base of the oral disc, ciliated siphonoglyphs that pump water back in, and a fibre-reinforced gelatinous mesoglea as wall.

Function. With the mouth shut the column stands tall and rigid for feeding; disturbed, the anemone expels the water, draws the disc and tentacles inside and clamps the sphincter, then reinflates slowly.

Mechanism. Closing the sphincter decides whether the enclosed volume is trapped, and trapped water is nearly incompressible, so pressure transmitted through the column makes the whole body stiff and shape-holding while venting makes it compliant. Stiffness is switched by a valve rather than by changing material or adding muscle force, and the elastic fibre-reinforced mesoglea stores the energy that returns the shape. The same arrangement sets the direction of deformation, radial fibres opening the pharynx while longitudinal muscles shorten the column.

Scale: organism 10 to 60 mm; proposed brick 30 to 90 mm.

References:
- The diversity of hydrostatic skeletons (2012), doi:10.1242/jeb.056549

Notes. One reference only, and it is a Commentary that is qualitative on the anemone, so most parameters are flagged mine and confidence is the lowest of the seed. The transferable idea is switching stiffness with a valve that traps an incompressible volume, giving a zero-power hold, which is what the brief asks locks and stiffening for; the printable form is a tendon-pulled self-wedging pinch valve over a sealed TPU chamber, with no pump needed once trapped. Overlap: blk_ratchet and blk_bird_tendon_lock also give zero-power holds but by mechanical catch, so the curator may treat this as a merge rather than a new brick, and it stays fluidic, which criterion 2 blocks. Untested risk: a leak-tight printed seal and a valve seat that survives cycling in TPU 95A. bio_scale_mm is my estimate of anemone column size, the source gives none.
