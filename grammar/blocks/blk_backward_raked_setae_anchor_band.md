---
id: blk_backward_raked_setae_anchor_band
name: Backward-raked setae anchor band
organism: Oligochaeta (earthworm metameres); chaetae of Thoracophelia mucronata
structure: Each segment carries a ring of short stiff bristles set into the body wall
  at a backward-facing angle, and in the sand burrower these bristles ride on two
  fleshy ridges that can be thrown out sideways. The bristles can protrude and retract
  per segment rather than all at once.
function: It turns muscle shortening into forward motion instead of slip, and lets
  the animal sit still on a slope or in a vertical burrow with no effort at all.
mechanism: Because the bristles rake caudally, dragging the segment head-ward digs
  them into the granular wall while sliding it tail-ward releases them, so the band
  sets a friction ratio rather than a fixed friction; the digging force grows with
  the normal load, which is why bulging the segment (card 3) loads the bristles and
  locks the band. In printed skins the same geometry gave higher friction for head-ward
  sliding than tail-ward sliding, and doubling the bristle count raised crawler speed
  1.78x on a triangular grid but only 1.06x on a square grid, so grid form matters
  more than density once the teeth interfere with each other. On a gripper this becomes
  a sleeve of coarse backward rakes that slips onto a probe or finger, resists pull-out,
  and sweeps the wall on the return stroke.
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- soft skins with moulded bristle grids in triangular and square arrangements at two
  densities, covering an extending actuator, multi-material fabrication with process
  unstated, Tirado 2024
- 3D-printed casings carrying passive ventral bristles and actively retractable setae
  on a pneumatic peristaltic robot, process unstated, Das 2026
- pneumatically driven worm-inspired crawler body with 3D-printed casings emulating
  metameres and setae, process unstated, Ge 2019
actuation:
- passive
- tendon
- pneumatic
parameters:
- name: rake angle
  min: 20
  max: 45
  unit: deg from surface normal
  note: proposed; sources state only that setae point caudally and can protrude or
    retract
- name: tooth height
  min: 2
  max: 6
  unit: mm
  note: proposed; FDM cannot print the worm's sub-millimetre chaetae, so the brick
    is a coarse rake
- name: tooth base width
  min: 0.8
  max: 2
  unit: mm
  note: proposed, above the 0.4 mm nozzle floor implied by the 400 µm bristle floor
    of printed bristle robots
- name: pitch
  min: 2
  max: 8
  unit: mm
  note: triangular grids gained far more from doubling density (1.78x speed) than
    square grids (1.06x), per Tirado 2024; use triangular for the anchor band and
    square for a sweeping band
- name: band length on probe
  min: 8
  max: 25
  unit: mm
  note: proposed; two or three band rings per module so one phase always grips
- name: sleeve inner diameter
  min: 15
  max: 45
  unit: mm
  note: proposed, to slip over a printed finger shank or the probe of card 1
- name: friction ratio µrostral/µcaudal
  min: 1
  max: 3
  unit: dimensionless
  note: measured above 1 for printed bristle skins (Tirado 2024); target for a coupon
    drag test
references:
- doi: 10.1242/jeb.167759
  arxiv: null
  title: Kinematics of burrowing by peristalsis in granular sands
  year: 2018
  resolved: true
- doi: 10.1002/advs.202400012
  arxiv: null
  title: Earthworm-Inspired Soft Skin Crawling Robot
  year: 2024
  resolved: true
- doi: 10.1038/s44182-026-00100-4
  arxiv: null
  title: Locomotion analysis of a 3D printed electronics-free peristaltic soft robot
  year: 2026
  resolved: true
- doi: 10.1088/1748-3190/aae7bb
  arxiv: null
  title: An earthworm-inspired friction-controlled soft robot capable of bidirectional
    locomotion
  year: 2019
  resolved: true
tags:
- reach
- lock
- conform
- brush
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Deliberate overlap with blk_snake_scale / pad_scales: same anisotropic-friction
  principle, but the geometry is a raked tooth ring on a cylindrical band instead
  of overlapping ventral scales, and it is meant to grip a bore or gap wall from the
  outside rather than to grip a flat object. It is also the biological parent of the
  open registry gap pad_bristle (insect grooming combs, seed s083 class), so a merge
  with the bristle and comb arrays card from this batch is likely the right curator
  call; it overlaps the same way the s089 bristle-bot and s064 printed-skin seeds
  will. fdm_evidence is empty on purpose: Tirado 2024, Das 2026 and Ge 2019 all print,
  but none of the abstracts or fetched texts I read names a filament process. Mechanical
  argument for FDM: 2-6 mm tall, 1 mm base TPU 95A teeth printed as one part with
  the band, standing on the wall rather than spanning air, which is the same orientation
  rule any printed brush brick needs; brush ''capture'' tags the return-stroke sweeping
  action, which is my proposal and is not a claim from the sources. bio_scale_mm estimated
  from an adult worm body of about 6-8 mm diameter with several segments banded, derived
  from Quillin''s 8.9 g adult mass; the sources give no linear size.'
provenance:
  query: earthworm burrowing peristalsis
  seed: s137
  source: crossref
  worker: s137
  batch: 1
---

# Backward-raked setae anchor band

Organism: Oligochaeta (earthworm metameres); chaetae of Thoracophelia mucronata.

Structure. Each segment carries a ring of short stiff bristles set into the body wall at a backward-facing angle, and in the sand burrower these bristles ride on two fleshy ridges that can be thrown out sideways. The bristles can protrude and retract per segment rather than all at once.

Function. It turns muscle shortening into forward motion instead of slip, and lets the animal sit still on a slope or in a vertical burrow with no effort at all.

Mechanism. Because the bristles rake caudally, dragging the segment head-ward digs them into the granular wall while sliding it tail-ward releases them, so the band sets a friction ratio rather than a fixed friction; the digging force grows with the normal load, which is why bulging the segment (card 3) loads the bristles and locks the band. In printed skins the same geometry gave higher friction for head-ward sliding than tail-ward sliding, and doubling the bristle count raised crawler speed 1.78x on a triangular grid but only 1.06x on a square grid, so grid form matters more than density once the teeth interfere with each other. On a gripper this becomes a sleeve of coarse backward rakes that slips onto a probe or finger, resists pull-out, and sweeps the wall on the return stroke.

Scale: organism 2 to 12 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- soft skins with moulded bristle grids in triangular and square arrangements at two densities, covering an extending actuator, multi-material fabrication with process unstated, Tirado 2024
- 3D-printed casings carrying passive ventral bristles and actively retractable setae on a pneumatic peristaltic robot, process unstated, Das 2026
- pneumatically driven worm-inspired crawler body with 3D-printed casings emulating metameres and setae, process unstated, Ge 2019

References:
- Kinematics of burrowing by peristalsis in granular sands (2018), doi:10.1242/jeb.167759
- Earthworm-Inspired Soft Skin Crawling Robot (2024), doi:10.1002/advs.202400012
- Locomotion analysis of a 3D printed electronics-free peristaltic soft robot (2026), doi:10.1038/s44182-026-00100-4
- An earthworm-inspired friction-controlled soft robot capable of bidirectional locomotion (2019), doi:10.1088/1748-3190/aae7bb

Notes. Deliberate overlap with blk_snake_scale / pad_scales: same anisotropic-friction principle, but the geometry is a raked tooth ring on a cylindrical band instead of overlapping ventral scales, and it is meant to grip a bore or gap wall from the outside rather than to grip a flat object. It is also the biological parent of the open registry gap pad_bristle (insect grooming combs, seed s083 class), so a merge with the bristle and comb arrays card from this batch is likely the right curator call; it overlaps the same way the s089 bristle-bot and s064 printed-skin seeds will. fdm_evidence is empty on purpose: Tirado 2024, Das 2026 and Ge 2019 all print, but none of the abstracts or fetched texts I read names a filament process. Mechanical argument for FDM: 2-6 mm tall, 1 mm base TPU 95A teeth printed as one part with the band, standing on the wall rather than spanning air, which is the same orientation rule any printed brush brick needs; brush 'capture' tags the return-stroke sweeping action, which is my proposal and is not a claim from the sources. bio_scale_mm estimated from an adult worm body of about 6-8 mm diameter with several segments banded, derived from Quillin's 8.9 g adult mass; the sources give no linear size.
