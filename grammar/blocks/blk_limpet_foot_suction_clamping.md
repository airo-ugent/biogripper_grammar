---
id: blk_limpet_foot_suction_clamping
name: Limpet foot suction clamping
organism: Patelloidea limpets (Patellidae, Fissurellidae, Lottiidae; three species
  in the pressure study, Nacella concinna and Cellana grata as comparative cases)
structure: A broad oval muscular foot lines the whole shell aperture and terminates
  in a thin marginal rim that presses directly on the rock, with a low conical (patelliform)
  shell plate above it. The only solid contact between animal and surface is that
  rim ring, so the foot and shell enclose a shallow chamber against the rock.
function: It holds the animal on vertical, overhanging and wave-swept rock against
  waves and against starfish, gastropod and crab predators that try to peel the shell
  off, and the same organ is the locomotor organ. The grip has to work while immersed,
  so it cannot be a dried adhesive; during long emersion limpets add adhesive mucus
  to the same contact.
mechanism: Pressing the dome flat squeezes fluid out of the closed chamber between
  foot and rock, and relaxing it raises the chamber volume, so the animal actively
  lowers the pressure under its foot below ambient. Pressure measured under the feet
  of three species during forced detachment shows this depression accounts in almost
  every case for all of the tenacity, so the holding force is the ambient-to-sub-foot
  pressure difference acting on a self-made seal rather than glue. Sustained foot-muscle
  contraction keeps the load on and the seal is broken by local peeling at one rim
  point before the foot re-seats.
bio_scale_mm:
- 22.0
- 51.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- hydraulic
- host_jaw
parameters:
- name: contact_disc_diameter
  min: 30
  max: 70
  unit: mm
  note: 'scaled from the biological foot disc: Cellana grata size classes 22-26 and
    29-33 mm and Tectura persona to two inches in the sources; proposed fingertip-pad
    size for a cobot'
- name: sealing_rim_width
  min: 2
  max: 6
  unit: mm
  note: proposed annular land at the shell margin; the sources report that the grip
    comes from the sealed margin, but do not tabulate rim width
- name: dome_rise_before_press
  min: 5
  max: 20
  unit: mm
  note: patelliform conical shell; collapse of this rise is what pumps fluid out of
    the chamber; proposed as printed dome height
- name: rim_durometer
  min: 60
  max: 95
  unit: Shore A
  note: proposed TPU rim against a harder backing plate; no material value in any
    source
- name: asperity_height_sealed
  min: 0.1
  max: 2
  unit: mm
  note: proposed; grip was measured on granitic and igneous shore rock and in crevices,
    so the rim must drape that texture
- name: holding_surface_inclination
  min: 130
  max: 180
  unit: deg
  note: vertical and overhanging refuges are defined as surfaces steeper than 130
    degrees in Williams & Morritt 1995; 180 degrees is the downward-facing case the
    grip must survive
- name: sub_ambient_pressure_drop
  min: null
  max: null
  unit: kPa
  note: the pressure study states the sub-foot decrease accounts for essentially all
    tenacity but the abstract gives no numeric value
- name: grip_failure_temperature
  min: 30
  max: 36
  unit: degC
  note: 'foot-muscle critical thermal maximum where the animal loses the ability to
    grasp a vertical surface: 35.2-35.6 degC by population (Wang et al. 2019)'
references:
- doi: 10.17615/nb7w-fw67
  arxiv: null
  title: The Role of Suction in the Adhesion of Limpets
  year: 2021
  resolved: true
- doi: 10.3354/ab00714
  arxiv: null
  title: Plasticity of foot muscle and cardiac thermal limits in the limpet Lottia
    limatula from locations with differing temperatures
  year: 2019
  resolved: true
- doi: 10.3354/meps124089
  arxiv: null
  title: Habitat partitioning and thermal tolerance in a tropical limpet, Cellana
    grata
  year: 1995
  resolved: true
- doi: 10.22459/ireh.07.02.2021.01
  arxiv: null
  title: What have limpets ever done for us? On the past and present provisioning
    and cultural services of limpets
  year: 2021
  resolved: true
- doi: 10.3354/ab00103
  arxiv: null
  title: Differences in the physiological response of inter- and subtidal Antarctic
    limpets Nacella concinna to aerial exposure
  year: 2008
  resolved: true
tags:
- adhere
- conform
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'No source in this seed printed or robotically built anything, so fdm_evidence
  and other_print_evidence are empty by rule and the confidence is engineering judgement
  rather than a demonstrated print. Overlap: closest existing bricks are blk_octopus_sucker_rim_seal
  / blk_cephalopod_sucker_rim_seal, blk_octopus_sucker_wet_adhesion_dome_array, blk_echinoderm_tube_foot_suction_disc,
  blk_bistable_snap_through_dome_foot (sea-star podium) and blk_snail_foot_transitional_adhesion_pad;
  what this card adds is a measured pressure mechanism (the animal pumps its own chamber)
  rather than an inferred suction cup, and the emersion case where mucus supplements
  the suction (Wang et al. 2019 citing Smith 1999 and Smith 2002, both unread here).
  blk_duo_gland_switchable_adhesive_footprint and blk_mucus_channel_fluid_reservoir_pad
  already cover the mucus half, so this card deliberately stays on the pressure-and-rim
  half. ''vacuum'' is excluded from actuation on purpose: the low pressure is generated
  in situ by dome collapse, no external pump. print_scale_mm chosen as a cobot fingertip
  suction pad, i.e. the biological 22-51 mm disc scaled up to the widest printable
  pad that still seals on a curved surface. The pressure study is a repository record
  and its abstract does not name the three species, so species-level detail for the
  load-bearing claim is thin; Hood 2007 (''An exploratory on the movement of limpets'',
  http://hdl.handle.net/1794/5901) states plainly that all limpets have a large muscular
  foot used for movement and for tight attachment, but it carries no DOI or arXiv
  id and so cannot be entered as a reference under the schema.'
provenance:
  query: limpet shell clamping foot
  seed: b043
  source: openalex
  worker: b043
  batch: 3
---

# Limpet foot suction clamping

Organism: Patelloidea limpets (Patellidae, Fissurellidae, Lottiidae; three species in the pressure study, Nacella concinna and Cellana grata as comparative cases).

Structure. A broad oval muscular foot lines the whole shell aperture and terminates in a thin marginal rim that presses directly on the rock, with a low conical (patelliform) shell plate above it. The only solid contact between animal and surface is that rim ring, so the foot and shell enclose a shallow chamber against the rock.

Function. It holds the animal on vertical, overhanging and wave-swept rock against waves and against starfish, gastropod and crab predators that try to peel the shell off, and the same organ is the locomotor organ. The grip has to work while immersed, so it cannot be a dried adhesive; during long emersion limpets add adhesive mucus to the same contact.

Mechanism. Pressing the dome flat squeezes fluid out of the closed chamber between foot and rock, and relaxing it raises the chamber volume, so the animal actively lowers the pressure under its foot below ambient. Pressure measured under the feet of three species during forced detachment shows this depression accounts in almost every case for all of the tenacity, so the holding force is the ambient-to-sub-foot pressure difference acting on a self-made seal rather than glue. Sustained foot-muscle contraction keeps the load on and the seal is broken by local peeling at one rim point before the foot re-seats.

Scale: organism 22 to 51 mm; proposed brick 30 to 70 mm.

References:
- The Role of Suction in the Adhesion of Limpets (2021), doi:10.17615/nb7w-fw67
- Plasticity of foot muscle and cardiac thermal limits in the limpet Lottia limatula from locations with differing temperatures (2019), doi:10.3354/ab00714
- Habitat partitioning and thermal tolerance in a tropical limpet, Cellana grata (1995), doi:10.3354/meps124089
- What have limpets ever done for us? On the past and present provisioning and cultural services of limpets (2021), doi:10.22459/ireh.07.02.2021.01
- Differences in the physiological response of inter- and subtidal Antarctic limpets Nacella concinna to aerial exposure (2008), doi:10.3354/ab00103

Notes. No source in this seed printed or robotically built anything, so fdm_evidence and other_print_evidence are empty by rule and the confidence is engineering judgement rather than a demonstrated print. Overlap: closest existing bricks are blk_octopus_sucker_rim_seal / blk_cephalopod_sucker_rim_seal, blk_octopus_sucker_wet_adhesion_dome_array, blk_echinoderm_tube_foot_suction_disc, blk_bistable_snap_through_dome_foot (sea-star podium) and blk_snail_foot_transitional_adhesion_pad; what this card adds is a measured pressure mechanism (the animal pumps its own chamber) rather than an inferred suction cup, and the emersion case where mucus supplements the suction (Wang et al. 2019 citing Smith 1999 and Smith 2002, both unread here). blk_duo_gland_switchable_adhesive_footprint and blk_mucus_channel_fluid_reservoir_pad already cover the mucus half, so this card deliberately stays on the pressure-and-rim half. 'vacuum' is excluded from actuation on purpose: the low pressure is generated in situ by dome collapse, no external pump. print_scale_mm chosen as a cobot fingertip suction pad, i.e. the biological 22-51 mm disc scaled up to the widest printable pad that still seals on a curved surface. The pressure study is a repository record and its abstract does not name the three species, so species-level detail for the load-bearing claim is thin; Hood 2007 ('An exploratory on the movement of limpets', http://hdl.handle.net/1794/5901) states plainly that all limpets have a large muscular foot used for movement and for tight attachment, but it carries no DOI or arXiv id and so cannot be entered as a reference under the schema.
