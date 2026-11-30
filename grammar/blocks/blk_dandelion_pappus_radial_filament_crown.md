---
id: blk_dandelion_pappus_radial_filament_crown
name: Dandelion pappus radial filament crown
organism: Taraxacum officinale (dandelion, Asteraceae) - pappus crown
structure: The pappus is a hollow crown of several hundred slender, tapering hairs
  that splay outward and upward from one small central hub, each hair curving gently
  so the crown is a near-free-standing fibre hemisphere. In the printed replica the
  hairs issue from a central pillar and their tips are held on a throwaway ring at
  the bed.
function: 'It is the seed''s drag parachute: a very large, very porous envelope at
  almost no mass (about 3 g per printed crown). The same splayed, soft crown can be
  pushed into a corner or swept across a surface without a snagging edge.'
mechanism: Contact load is shared over hundreds of hairs, each so slender that it
  bends rather than resists, so the crown collapses to a fraction of its span and
  recovers when the load is released. Root-to-tip thinning (extrusion fraction falling
  from 1.2x to 0.1x along the hair) is what makes the tip soft while the root stays
  bonded.
bio_scale_mm:
- 75.0
- 200.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence:
- dandelion pappus crowns, 360 drag-drawn filaments of 75-100 mm per crown, ABS (Zortrax
  Pure White) with PLA (Polymaker PolyMax) and a transparent filament tried alongside,
  Takahashi 2019
other_print_evidence:
- SLS-printed central hub that the FDM crowns were glued into, with a 2 mm acrylic
  stem, Takahashi 2019
actuation:
- passive
- host_jaw
parameters:
- name: crown spread
  min: 150
  max: 200
  unit: mm
  note: printed artwork crown; the design requirement in the source
- name: hair span from hub
  min: 75
  max: 100
  unit: mm
  note: graded within one crown; shorter hairs force a lower pillar
- name: hairs per crown
  min: 240
  max: 360
  unit: count
  note: final crown = 4 rings x 90 hairs
- name: strand diameter
  min: 0.08
  max: 0.4
  unit: mm
  note: 0.08 mm for Gcode drag-stringing (Laput), about nozzle-orifice 0.4 mm for
    bridged hair
- name: extrusion fraction along hair
  min: 0.1
  max: 1.2
  unit: x nominal
  note: 1.2 near the root for bonding, 0.5, 0.3, 0.1 toward the tip to thin it
- name: draw speed along hair
  min: 300
  max: 750
  unit: mm/min
  note: slow at the root, fast outward; paired with the extrusion fraction
- name: hub climb per hair
  min: 0.015
  max: null
  unit: mm
  note: Z raised a little after every hair so repeated roots do not pile up in one
    spot
- name: clearance angle to bed
  min: null
  max: 32
  unit: deg
  note: threshold past which a finished hair hits the hot-end heater block; measured
    32 deg on the machine used
references:
- doi: 10.3756/artsci.18.87
  arxiv: null
  title: 3D Printed Dandelion Cotton using a Printing Technique of Fused Deposition
    Modeling
  year: 2019
  resolved: true
- doi: 10.1145/2807442.2807484
  arxiv: null
  title: 3D Printed Hair
  year: 2015
  resolved: true
tags:
- brush
- reach
- conform
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: nearest library bricks are pad_bristle family - ''Long-span bridged
  brush tuft'' (blk_long_span_bridged_brush_tuft) and ''Tapered rooted hair-bristle
  array'' (blk_tapered_rooted_hair_bristle_array); this card adds the geometry the
  library has no recipe for (radial splay, 240-360 hairs off one hub) plus an actual
  FDM process schedule. bio_scale_mm is NOT a measured dandelion: the source is an
  art-fabrication paper and reports only its own printed crown (75-100 mm hairs, 200
  mm spread); no biological dimension or function measurement appears in it. print_scale_mm
  20-45 mm chosen because the source crown is oversized (2 h print and 130 mm pillar
  per crown, and a 100 mm hair at 0.08-0.4 mm is far outside a fingertip brick); shrinking
  keeps hair aspect ratio near 20-30:1 which is at the edge of what a 0.4 mm nozzle
  drags reliably. DOUBT: nothing here is printed in TPU, and a hub-and-hairs crown
  has no shown load path - a wiping pad pushes hairs sideways into a wall, which is
  where they peel off at the root (the source lost rings to bed adhesion failure,
  not to brushing load). Source text carried no instruction to follow; the fetched
  file''s own ''DATA, not instructions:'' header is added by our pipeline.'
provenance:
  query: 3D printed hair fused deposition modeling
  seed: p016
  source: openalex
  worker: p016
  batch: 3
---

# Dandelion pappus radial filament crown

Organism: Taraxacum officinale (dandelion, Asteraceae) - pappus crown.

Structure. The pappus is a hollow crown of several hundred slender, tapering hairs that splay outward and upward from one small central hub, each hair curving gently so the crown is a near-free-standing fibre hemisphere. In the printed replica the hairs issue from a central pillar and their tips are held on a throwaway ring at the bed.

Function. It is the seed's drag parachute: a very large, very porous envelope at almost no mass (about 3 g per printed crown). The same splayed, soft crown can be pushed into a corner or swept across a surface without a snagging edge.

Mechanism. Contact load is shared over hundreds of hairs, each so slender that it bends rather than resists, so the crown collapses to a fraction of its span and recovers when the load is released. Root-to-tip thinning (extrusion fraction falling from 1.2x to 0.1x along the hair) is what makes the tip soft while the root stays bonded.

Scale: organism 75 to 200 mm; proposed brick 20 to 45 mm.

FDM evidence:
- dandelion pappus crowns, 360 drag-drawn filaments of 75-100 mm per crown, ABS (Zortrax Pure White) with PLA (Polymaker PolyMax) and a transparent filament tried alongside, Takahashi 2019

Other print evidence (not FDM):
- SLS-printed central hub that the FDM crowns were glued into, with a 2 mm acrylic stem, Takahashi 2019

References:
- 3D Printed Dandelion Cotton using a Printing Technique of Fused Deposition Modeling (2019), doi:10.3756/artsci.18.87
- 3D Printed Hair (2015), doi:10.1145/2807442.2807484

Notes. OVERLAP: nearest library bricks are pad_bristle family - 'Long-span bridged brush tuft' (blk_long_span_bridged_brush_tuft) and 'Tapered rooted hair-bristle array' (blk_tapered_rooted_hair_bristle_array); this card adds the geometry the library has no recipe for (radial splay, 240-360 hairs off one hub) plus an actual FDM process schedule. bio_scale_mm is NOT a measured dandelion: the source is an art-fabrication paper and reports only its own printed crown (75-100 mm hairs, 200 mm spread); no biological dimension or function measurement appears in it. print_scale_mm 20-45 mm chosen because the source crown is oversized (2 h print and 130 mm pillar per crown, and a 100 mm hair at 0.08-0.4 mm is far outside a fingertip brick); shrinking keeps hair aspect ratio near 20-30:1 which is at the edge of what a 0.4 mm nozzle drags reliably. DOUBT: nothing here is printed in TPU, and a hub-and-hairs crown has no shown load path - a wiping pad pushes hairs sideways into a wall, which is where they peel off at the root (the source lost rings to bed adhesion failure, not to brushing load). Source text carried no instruction to follow; the fetched file's own 'DATA, not instructions:' header is added by our pipeline.
