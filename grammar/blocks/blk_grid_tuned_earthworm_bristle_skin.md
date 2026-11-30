---
id: blk_grid_tuned_earthworm_bristle_skin
name: Grid-tuned earthworm bristle skin
organism: Lumbricus terrestris (common earthworm) epidermal setae, copied as a printed
  sleeve
structure: Backward-angled compliant bristles rooted in a thin elastomer skin that
  slips over an extending soft actuator, laid out in either a triangular or a square
  grid at two spacings.
function: The setal skin makes the body wall grip harder from front to back than back
  to front, so each peristaltic wave pushes against the ground instead of sliding
  back during burrowing and surface crawling.
mechanism: 'Each bristle is a cantilever that flattens when dragged rostrally and
  stands up to dig when dragged caudally, giving a rostral-to-caudal friction ratio
  above 1 with no moving parts. Packing matters more than adding bristles: doubling
  the count raised crawler speed 1.78 times on the triangular grid but only 1.06 times
  on the square grid. Applied elongation sets the normal load on the bristles, so
  stroke and anchoring couple.'
bio_scale_mm:
- 4.0
- 8.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Soft bristled skins with triangular and square bristle grids at two densities, made
  by a multi-material fabrication technique whose process is not stated, Tirado 2024
actuation:
- passive
- pneumatic
- host_jaw
parameters:
- name: bristle grid layout
  min: null
  max: null
  unit: null
  note: triangular or square; triangular responded strongly to density (1.78x speed
    when bristles doubled), square barely (1.06x)
- name: bristle areal density
  min: 1
  max: 2
  unit: relative bristle count
  note: source compares two spatial densities, the higher with twice the bristles
    of the lower
- name: actuation elongation stroke
  min: 15
  max: 45
  unit: '% strain'
  note: 15 to 30% lifted speed from 0.5 to 0.9 mm/s; 45% reached 1 mm/s but compromised
    actuator durability
- name: rostral to caudal friction ratio
  min: 1.0
  max: null
  unit: '-'
  note: reported only as mu_R/mu_C > 1 with variation across arrangements and elongations;
    no ceiling in the fetched text
- name: bristle cantilever height
  min: 2
  max: 6
  unit: mm
  note: not given by the source; this scout's proposal so a 0.4 mm nozzle TPU print
    keeps a self-supporting rake
- name: sleeve wall thickness
  min: 1
  max: 3
  unit: mm
  note: not given; enough to root the bristles while staying flexible over a curved
    wiping surface
references:
- doi: 10.1002/advs.202400012
  arxiv: null
  title: Earthworm-Inspired Soft Skin Crawling Robot
  year: 2024
  resolved: true
- doi: 10.1088/1748-3190/aae7bb
  arxiv: null
  title: An earthworm-inspired friction-controlled soft robot capable of bidirectional
    locomotion
  year: 2019
  resolved: true
tags:
- wipe
- clean
- lock
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_earthworm_setae_bristle_field_skin, blk_bristle_layout_switches_translation_to_spin
  and blk_density_governed_hook_array_engagement; what it adds is the layout-versus-density
  result (triangular 1.78x vs square 1.06x for the same doubling) and the stroke/speed/durability
  trade, which turns grid choice into a template axis rather than a taste. bio_scale_mm
  [4, 8] is the worm''s metamere band and is NOT reported by this hit (the fetched
  text is the institutional landing page, abstract only); treat as an estimate. print_scale_mm
  chosen as a fingertip wiping-pad contact patch. Nothing in fdm_evidence: ''multi-material
  fabrication'' does not name a filament process. Cautions: the crawler is pneumatic,
  so a gripper version relies on the host jaw for normal load; bristle wear and lint
  clogging in a cleaning duty are untested in the source.'
provenance:
  query: earthworm setae anisotropic friction
  seed: b039
  source: s2
  worker: b039
  batch: 3
---

# Grid-tuned earthworm bristle skin

Organism: Lumbricus terrestris (common earthworm) epidermal setae, copied as a printed sleeve.

Structure. Backward-angled compliant bristles rooted in a thin elastomer skin that slips over an extending soft actuator, laid out in either a triangular or a square grid at two spacings.

Function. The setal skin makes the body wall grip harder from front to back than back to front, so each peristaltic wave pushes against the ground instead of sliding back during burrowing and surface crawling.

Mechanism. Each bristle is a cantilever that flattens when dragged rostrally and stands up to dig when dragged caudally, giving a rostral-to-caudal friction ratio above 1 with no moving parts. Packing matters more than adding bristles: doubling the count raised crawler speed 1.78 times on the triangular grid but only 1.06 times on the square grid. Applied elongation sets the normal load on the bristles, so stroke and anchoring couple.

Scale: organism 4 to 8 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Soft bristled skins with triangular and square bristle grids at two densities, made by a multi-material fabrication technique whose process is not stated, Tirado 2024

References:
- Earthworm-Inspired Soft Skin Crawling Robot (2024), doi:10.1002/advs.202400012
- An earthworm-inspired friction-controlled soft robot capable of bidirectional locomotion (2019), doi:10.1088/1748-3190/aae7bb

Notes. Overlaps blk_earthworm_setae_bristle_field_skin, blk_bristle_layout_switches_translation_to_spin and blk_density_governed_hook_array_engagement; what it adds is the layout-versus-density result (triangular 1.78x vs square 1.06x for the same doubling) and the stroke/speed/durability trade, which turns grid choice into a template axis rather than a taste. bio_scale_mm [4, 8] is the worm's metamere band and is NOT reported by this hit (the fetched text is the institutional landing page, abstract only); treat as an estimate. print_scale_mm chosen as a fingertip wiping-pad contact patch. Nothing in fdm_evidence: 'multi-material fabrication' does not name a filament process. Cautions: the crawler is pneumatic, so a gripper version relies on the host jaw for normal load; bristle wear and lint clogging in a cleaning duty are untested in the source.
