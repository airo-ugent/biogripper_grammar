---
id: blk_tendon_loaded_adhesive_tiles_with_peel
name: Tendon-loaded adhesive tiles with peel release
organism: Gekkonidae (geckos), directional setal engagement and peel-off detachment
structure: A gripper head of two opposed wedge-adhesive tiles held by a bias spring
  in line with them and compliance springs behind each tile, with a Spectra (UHMWPE)
  loop wiring the pair together. One load tendon is tied to the middle of that loop,
  release tendons attach at the tile edges and corners, and the palm sits on a ball-joint
  wrist controlled by three tendon pairs.
function: Lets a free-flying or cobot head stick to smooth surfaces with neither force
  closure nor form closure, hold with zero power draw, and release without imparting
  momentum to the object - the same profile wanted for touching off a surface and
  then wiping it, or for capturing a moving target. Two independent tile pairs are
  carried for redundancy rather than for extra area.
mechanism: Pulling the load tendon shears the tiles first and only then loads them
  normally, which collapses the directional wedges onto the surface and switches adhesion
  on; holding needs no further power. Relaxing the load tendon and gently pulling
  the corner release tendons rolls a local peel moment into each tile, giving a nearly
  zero-force release exactly as a gecko peels its setae. A ball joint absorbs about
  10 degrees of misalignment in each rotational axis while servo-driven tendons (MKS
  DS65K for the two load lines, DS75K for release and wrist) do the work.
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Final flight gripper structure printed in ULTEM, source says only 'printed' and
  never names the process, Cauligi 2020 (arXiv 2009.09151)
- A dimensionally identical gripper printed in cheaper material to check tolerance,
  fit and the Astrobee interface before the flight unit, Cauligi 2020 (arXiv 2009.09151)
- Wedge-shaped gecko adhesives cast directly onto the front face of 3D-printed AlSi10Mg
  tiles (printing process not named), Cauligi 2020 (arXiv 2009.09151)
actuation:
- tendon
- servo
- passive
parameters:
- name: tile edge length
  min: 20
  max: 45
  unit: mm
  note: source gives no tile dimension; this is my proposed printed range for a cobot
    fingertip tile
- name: tile thickness
  min: 3
  max: 8
  unit: mm
  note: proposed; must stay stiff enough that the peel moment localises at the corner
    tendons
- name: wrist rotational compliance
  min: 10
  max: 10
  unit: deg
  note: built-in ball-joint travel per axis, from the Fig. 6 caption
- name: wedge-tile reload durability
  min: 30000
  max: 30000
  unit: cycles
  note: '''at least 30,000 loading cycles'' reported for wedge-shaped adhesives'
- name: independent tile pairs
  min: 1
  max: 2
  unit: count
  note: four tiles total, two pairs with no load sharing
- name: peel-arm length (tile edge to release-tendon anchor)
  min: 3
  max: 12
  unit: mm
  note: proposed; the source only states that release tendons tie at the tile edges
    and corners
- name: tile-loop tendon diameter
  min: 0.3
  max: 0.8
  unit: mm
  note: Spectra/UHMWPE wire is named but not gauged; range is my proposal for a printed
    routing
- name: compliance-spring preload
  min: null
  max: null
  unit: N
  note: springs must keep the inter-tile loop taut; no value in the paper (companion
    Viko pads were tested at 3-5 N contact load)
references:
- doi: null
  arxiv: '2009.09151'
  title: Design and Development of a Gecko-Adhesive Gripper for the Astrobee Free-Flying
    Robot
  year: 2020
  resolved: true
tags:
- adhere
- capture
- grasp
- lock
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: the peel-off part repeats blk_gecko_toe_pad_self_peeling_release
  and the surface repeats blk_gecko_directional_micro_wedge_traction; what is new
  is the engineered engagement/release topology (one load tendon tied at the midpoint
  of an inter-tile loop, corner release tendons, in-line bias spring plus back compliance
  springs, tendon-locked ball joint) plus the 30,000-cycle durability figure and the
  printed flight hardware. The tendon-locking of the three-axis ball joint also relates
  to blk_load_tensioned_passive_perching_grasp and to the tendon-lock wrist bricks.
  TIP-CLASS GUIDANCE from this source: mushroom-tipped stalks adhere strongly but
  demand high engage and disengage forces that disturb the held object, while angled
  wedges attach and detach with minimal interaction force - a real selection rule
  between blk_beetle_mushroom_shaped_fibrillar_pad / blk_low_friction_shearing_mushroom_array
  and a wedge tread for a cleaning gripper. SCALE CAVEAT: the paper reports no organism
  dimensions and no tile size, so bio_scale_mm is my estimate for a gecko toe-pad
  unit and the printed tile parameters are proposals, both flagged above. FDM CAVEAT:
  ULTEM is a filament material and AlSi10Mg tiles are powder-printed, but the text
  names no process, so per the batch rule all three print entries sit in other_print_evidence.
  The brick prints well in PLA/TPU as a tile carrier plus tendon routing; the adhesive
  surface still needs a cast skin, which is why confidence is mid-range rather than
  high. No embedded instructions found in the fetched text.'
provenance:
  query: gecko adhesive gripper
  seed: r121
  source: arxiv
  worker: r121
  batch: 2
---

# Tendon-loaded adhesive tiles with peel release

Organism: Gekkonidae (geckos), directional setal engagement and peel-off detachment.

Structure. A gripper head of two opposed wedge-adhesive tiles held by a bias spring in line with them and compliance springs behind each tile, with a Spectra (UHMWPE) loop wiring the pair together. One load tendon is tied to the middle of that loop, release tendons attach at the tile edges and corners, and the palm sits on a ball-joint wrist controlled by three tendon pairs.

Function. Lets a free-flying or cobot head stick to smooth surfaces with neither force closure nor form closure, hold with zero power draw, and release without imparting momentum to the object - the same profile wanted for touching off a surface and then wiping it, or for capturing a moving target. Two independent tile pairs are carried for redundancy rather than for extra area.

Mechanism. Pulling the load tendon shears the tiles first and only then loads them normally, which collapses the directional wedges onto the surface and switches adhesion on; holding needs no further power. Relaxing the load tendon and gently pulling the corner release tendons rolls a local peel moment into each tile, giving a nearly zero-force release exactly as a gecko peels its setae. A ball joint absorbs about 10 degrees of misalignment in each rotational axis while servo-driven tendons (MKS DS65K for the two load lines, DS75K for release and wrist) do the work.

Scale: organism 5 to 20 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Final flight gripper structure printed in ULTEM, source says only 'printed' and never names the process, Cauligi 2020 (arXiv 2009.09151)
- A dimensionally identical gripper printed in cheaper material to check tolerance, fit and the Astrobee interface before the flight unit, Cauligi 2020 (arXiv 2009.09151)
- Wedge-shaped gecko adhesives cast directly onto the front face of 3D-printed AlSi10Mg tiles (printing process not named), Cauligi 2020 (arXiv 2009.09151)

References:
- Design and Development of a Gecko-Adhesive Gripper for the Astrobee Free-Flying Robot (2020), arXiv:2009.09151

Notes. OVERLAP: the peel-off part repeats blk_gecko_toe_pad_self_peeling_release and the surface repeats blk_gecko_directional_micro_wedge_traction; what is new is the engineered engagement/release topology (one load tendon tied at the midpoint of an inter-tile loop, corner release tendons, in-line bias spring plus back compliance springs, tendon-locked ball joint) plus the 30,000-cycle durability figure and the printed flight hardware. The tendon-locking of the three-axis ball joint also relates to blk_load_tensioned_passive_perching_grasp and to the tendon-lock wrist bricks. TIP-CLASS GUIDANCE from this source: mushroom-tipped stalks adhere strongly but demand high engage and disengage forces that disturb the held object, while angled wedges attach and detach with minimal interaction force - a real selection rule between blk_beetle_mushroom_shaped_fibrillar_pad / blk_low_friction_shearing_mushroom_array and a wedge tread for a cleaning gripper. SCALE CAVEAT: the paper reports no organism dimensions and no tile size, so bio_scale_mm is my estimate for a gecko toe-pad unit and the printed tile parameters are proposals, both flagged above. FDM CAVEAT: ULTEM is a filament material and AlSi10Mg tiles are powder-printed, but the text names no process, so per the batch rule all three print entries sit in other_print_evidence. The brick prints well in PLA/TPU as a tile carrier plus tendon routing; the adhesive surface still needs a cast skin, which is why confidence is mid-range rather than high. No embedded instructions found in the fetched text.
