---
id: blk_dirty_tolerant_burdock_hook_array
name: Dirty-tolerant burdock hook array interface
organism: Arctium lappa (greater burdock) burr hooks, replicated as a micro-wire hook
  array
structure: A dense field of identical slender hooks standing perpendicular out of
  a stiff backing plate, each hook a bent monofilament with a rounded head, the heads
  pointing in random in-plane directions. The two mating faces are identical arrays
  rather than hook-plus-loop fabric.
function: Grabs and holds on lint, fur or a matching face while still being pressable
  together without any force and separable quietly; in a gripper it is a reusable
  cloth-holding skin that keeps working when the interface is loaded with debris.
mechanism: Only the fraction of hooks that happen to overlap engage, so the interlocked
  count rises non-linearly with density (N = round(0.21m + 0.0035m^2 - 6.6)) and the
  total detachment force scales roughly linearly with it. Pull-off is a cascade of
  individual unhooking events spread along the stroke, which gives a reproducible
  force-displacement curve and absorbs impact. Because each hook is superelastic it
  recovers after large bending, so the array neither jams with dirt nor sheds hooks
  as conventional polyester loops do.
bio_scale_mm:
- 0.1
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: hook density
  min: 30
  max: 240
  unit: hooks/cm2
  note: arrays A/B/C; strength approximately linear in density, and arrays must stay
    sparse enough to keep forceless contact
- name: hooks in one array
  min: 121
  max: 961
  unit: count
  note: 121 / 441 / 961 for the three densities over a 4 cm2 patch
- name: array footprint
  min: 20
  max: 20
  unit: mm
  note: square patch, constant lattice parameter
- name: hook shaft diameter
  min: 0.1
  max: 0.1
  unit: mm
  note: as-drawn NiTi wire; a printed TPU/PETG analogue has to scale up to the 0.4
    mm extrusion width
- name: hook inclination
  min: 90
  max: 90
  unit: deg
  note: hooks perpendicular to the backing and rooted so they cannot rotate in it;
    head yaw left random
- name: detachment strength
  min: 4
  max: 10.5
  unit: N/cm2
  note: 4 N/cm2 for commercial polyester Velcro, 10.5 N/cm2 for the densest NiTi array
    at room temperature
- name: release-tuning temperature
  min: 20
  max: 43
  unit: degC
  note: R->A finish 43 degC; detachment force rises with temperature (resistive heating
    in the backing) but near Md the hooks take permanent set
references:
- doi: 10.3390/met11060909
  arxiv: null
  title: Strength of Superelastic NiTi Velcro-Like Fasteners
  year: 2021
  resolved: true
- doi: 10.1088/0964-1726/20/8/085027
  arxiv: null
  title: Velcro-like fasteners based on NiTi micro-hook arrays
  year: 2011
  resolved: true
- doi: 10.1098/rsif.2012.0913
  arxiv: null
  title: Mechanics of plant fruit hooks
  year: 2013
  resolved: true
tags:
- adhere
- lock
- capture
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_density_governed_hook_array_engagement (same burdock/NiTi fastener)
  and the four other burdock cards; value added is the quantified engagement statistics
  (30/110/240 hooks/cm2, the interlocked-hook formula, 10.5 vs 4 N/cm2), the perpendicular-and-rooted
  hook rule, and the two claims from the 2011 paper that matter for a housekeeping
  cobot: it still holds in a dirty interface, and it closes forcelessly and opens
  silently. Chen 2013 (abstract only) is the elastic-cantilever single-hook model
  behind the force-stroke curve and overlaps blk_plant_fruit_hook_elastic_cantilever;
  cited here, not re-carded. No print evidence: hooks are shape-set wire rooted in
  a hand-poured epoxy backing, so both evidence lists are empty. Print_scale_mm 20-60
  mm chosen as a fingertip hook patch that bolts or snaps onto pad_bristle/pad_plain;
  the 0.1 mm wire is unprintable, so I propose ~1-2 mm TPU hooks at 5-15 hooks/cm2,
  which trades the reported 10.5 N/cm2 for a lower but still usable shear hold. Confidence
  docked for that scale-up and because PETG hooks at that size will yield rather than
  spring.'
provenance:
  query: hook and loop fastener mechanics
  seed: ro007
  source: openalex
  worker: ro007
  batch: 3
---

# Dirty-tolerant burdock hook array interface

Organism: Arctium lappa (greater burdock) burr hooks, replicated as a micro-wire hook array.

Structure. A dense field of identical slender hooks standing perpendicular out of a stiff backing plate, each hook a bent monofilament with a rounded head, the heads pointing in random in-plane directions. The two mating faces are identical arrays rather than hook-plus-loop fabric.

Function. Grabs and holds on lint, fur or a matching face while still being pressable together without any force and separable quietly; in a gripper it is a reusable cloth-holding skin that keeps working when the interface is loaded with debris.

Mechanism. Only the fraction of hooks that happen to overlap engage, so the interlocked count rises non-linearly with density (N = round(0.21m + 0.0035m^2 - 6.6)) and the total detachment force scales roughly linearly with it. Pull-off is a cascade of individual unhooking events spread along the stroke, which gives a reproducible force-displacement curve and absorbs impact. Because each hook is superelastic it recovers after large bending, so the array neither jams with dirt nor sheds hooks as conventional polyester loops do.

Scale: organism 0.1 to 20 mm; proposed brick 20 to 60 mm.

References:
- Strength of Superelastic NiTi Velcro-Like Fasteners (2021), doi:10.3390/met11060909
- Velcro-like fasteners based on NiTi micro-hook arrays (2011), doi:10.1088/0964-1726/20/8/085027
- Mechanics of plant fruit hooks (2013), doi:10.1098/rsif.2012.0913

Notes. Overlaps blk_density_governed_hook_array_engagement (same burdock/NiTi fastener) and the four other burdock cards; value added is the quantified engagement statistics (30/110/240 hooks/cm2, the interlocked-hook formula, 10.5 vs 4 N/cm2), the perpendicular-and-rooted hook rule, and the two claims from the 2011 paper that matter for a housekeeping cobot: it still holds in a dirty interface, and it closes forcelessly and opens silently. Chen 2013 (abstract only) is the elastic-cantilever single-hook model behind the force-stroke curve and overlaps blk_plant_fruit_hook_elastic_cantilever; cited here, not re-carded. No print evidence: hooks are shape-set wire rooted in a hand-poured epoxy backing, so both evidence lists are empty. Print_scale_mm 20-60 mm chosen as a fingertip hook patch that bolts or snaps onto pad_bristle/pad_plain; the 0.1 mm wire is unprintable, so I propose ~1-2 mm TPU hooks at 5-15 hooks/cm2, which trades the reported 10.5 N/cm2 for a lower but still usable shear hold. Confidence docked for that scale-up and because PETG hooks at that size will yield rather than spring.
