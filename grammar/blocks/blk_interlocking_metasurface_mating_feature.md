---
id: blk_interlocking_metasurface_mating_feature
name: Interlocking metasurface mating feature array
organism: None (perspective paper; Velcro and LEGO are cited as already-commercialised
  interlocking arrays, no organism)
structure: 'Both faces of a joint are inscribed with an array of mating features instead
  of a flat plane: T-shaped slots held by dimensional interference, the same T with
  a dome over a complementary dimple so it snaps, arrowheads that bend aside and catch
  on their tips, pins running a zigzag track and snapping at its end, dovetails, and
  conformal pyramids locked by a third helicoidal body inserted through them. Some
  cells are male on one face and female on the other, some are androgynous so both
  faces are identical.'
function: It joins two bodies so that force and constrained motion pass quasi-continuously
  across the whole surface rather than at a seam or at bolt points, yet the joint
  still comes apart and goes back together, with no adhesive, no weld and no separate
  fastener - including on complex surfaces such as lattice faces.
mechanism: 'The unit-cell topology prescribes the engagement and removal trajectory
  (slide parallel to the faces, snap vertically, compound slide, curved path, or slide
  plus rotate) and the holding comes from geometric interference, while the forces
  along the path come from tolerances, interference and snap fits, surface roughness
  and friction. Changing the cell shape alone moves performance a long way: a sliding
  T-slot holds only by tolerance interference, while the same T with a dome adds an
  energy barrier to engagement and stiffens the joint in out-of-plane tension, with
  both failure points where the elastic finite-element model put the Von Mises stress
  peaks.'
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Fifteen demonstrator interlocking metasurface designs printed by polyjet material
  jetting in polymer, plus examples made by projection micro-stereolithography, multiphoton
  lithography and laser powder-bed fusion in 316 stainless steel, Bolmin 2023 - none
  of these is a filament process
actuation:
- passive
parameters:
- name: demonstrator designs surveyed
  min: 15
  max: 15
  unit: count
  note: the paper's own palette, spanning planar and non-planar joints
- name: dovetail engagement angle to the vertical
  min: 45.0
  max: 45.0
  unit: deg
  note: the angle at which the two dovetail faces must be slid past each other to
    assemble
- name: self-mating (androgynous) share of designs
  min: 4
  max: 4
  unit: of 15
  note: designs a, b, d, k have identical top and bottom faces, which is what you
    want for chained printed modules
- name: fully locked designs (all relative motion restrained)
  min: 10
  max: 10
  unit: of 15
  note: designs d through l plus n; the rest leave one motion free on purpose
- name: engagement trajectory
  min: null
  max: null
  unit: null
  note: 'categorical: in-plane slide, vertical snap, compound slide, curved path,
    slide-then-rotate, helicoidal third body'
- name: achievable feature scale
  min: 0.001
  max: 1000.0
  unit: mm
  note: source states AM makes ILMs from micrometres to metres in polymers, ceramics
    and metals; our FDM window is the mm end
- name: governing surface variables
  min: null
  max: null
  unit: null
  note: roughness, dimensional tolerance, interference and snap fit; the paper reports
    that repeated engagement changes them tribologically, so pre-condition the parts
    or coat with solid lubricant
- name: reported performance metrics
  min: null
  max: null
  unit: null
  note: engagement stress, removal stress, tensile strength; effective interfacial
    strength is claimed as a significant fraction of the base-material strength, no
    absolute value in the text supplied
references:
- doi: 10.1007/s10853-022-08015-9
  arxiv: null
  title: Interlocking metasurfaces
  year: 2023
  resolved: true
- doi: 10.1016/j.matdes.2026.116872
  arxiv: null
  title: A systematic review on interlocking structures to enhance dissimilar materials
    joining by additive manufacturing
  year: 2026
  resolved: true
- doi: 10.1177/14644207251389133
  arxiv: null
  title: 'Mechanical interlocking in materials joining by additive manufacturing:
    A short review'
  year: 2025
  resolved: true
tags:
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Read in full; it is a design-space map rather than a tested mechanism, and
  its comparative numbers are only between two T-slot variants. OVERLAP: blk_t_slot_extender_with_keyed_lock
  already uses a keyed T-slot as printed adjustability hardware, and the library''s
  fastening convention is currently screwed mounts (iso50, rm49, rq85_finger, dg2f_tip)
  plus blk_angled_groove_swappable_bristle_comb for guided-slide swapping; this card
  contributes the missing selection table - which cell topology locks which degree
  of freedom and along what insertion path - for a swap-on fingertip face or tool
  carrier with no hardware. It is the engineering twin of the stink-bug hook pair
  above, which reaches the same counter-hook from biology. CAVEAT FOR FDM: nothing
  here was printed on a filament machine, and interference-fit and snap behaviour
  is exactly where 0.2 mm layer lines and bead width drift hurt most, hence the lower
  confidence; a PETG or TPU coupon in arrow and dovetail form, tested for engage/disengage
  force over 50 cycles, is the gate before this becomes a brick. The two reviews are
  cited for the classification frame only (micro-features, macro-pins, macro-lattices;
  geometric, frictional, hybrid, material-based), not as print evidence.'
provenance:
  query: printed mechanical interlocking hooks
  seed: p021
  source: openalex
  worker: p021
  batch: 3
---

# Interlocking metasurface mating feature array

Organism: None (perspective paper; Velcro and LEGO are cited as already-commercialised interlocking arrays, no organism).

Structure. Both faces of a joint are inscribed with an array of mating features instead of a flat plane: T-shaped slots held by dimensional interference, the same T with a dome over a complementary dimple so it snaps, arrowheads that bend aside and catch on their tips, pins running a zigzag track and snapping at its end, dovetails, and conformal pyramids locked by a third helicoidal body inserted through them. Some cells are male on one face and female on the other, some are androgynous so both faces are identical.

Function. It joins two bodies so that force and constrained motion pass quasi-continuously across the whole surface rather than at a seam or at bolt points, yet the joint still comes apart and goes back together, with no adhesive, no weld and no separate fastener - including on complex surfaces such as lattice faces.

Mechanism. The unit-cell topology prescribes the engagement and removal trajectory (slide parallel to the faces, snap vertically, compound slide, curved path, or slide plus rotate) and the holding comes from geometric interference, while the forces along the path come from tolerances, interference and snap fits, surface roughness and friction. Changing the cell shape alone moves performance a long way: a sliding T-slot holds only by tolerance interference, while the same T with a dome adds an energy barrier to engagement and stiffens the joint in out-of-plane tension, with both failure points where the elastic finite-element model put the Von Mises stress peaks.

Scale: organism 25 to 60 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Fifteen demonstrator interlocking metasurface designs printed by polyjet material jetting in polymer, plus examples made by projection micro-stereolithography, multiphoton lithography and laser powder-bed fusion in 316 stainless steel, Bolmin 2023 - none of these is a filament process

References:
- Interlocking metasurfaces (2023), doi:10.1007/s10853-022-08015-9
- A systematic review on interlocking structures to enhance dissimilar materials joining by additive manufacturing (2026), doi:10.1016/j.matdes.2026.116872
- Mechanical interlocking in materials joining by additive manufacturing: A short review (2025), doi:10.1177/14644207251389133

Notes. Read in full; it is a design-space map rather than a tested mechanism, and its comparative numbers are only between two T-slot variants. OVERLAP: blk_t_slot_extender_with_keyed_lock already uses a keyed T-slot as printed adjustability hardware, and the library's fastening convention is currently screwed mounts (iso50, rm49, rq85_finger, dg2f_tip) plus blk_angled_groove_swappable_bristle_comb for guided-slide swapping; this card contributes the missing selection table - which cell topology locks which degree of freedom and along what insertion path - for a swap-on fingertip face or tool carrier with no hardware. It is the engineering twin of the stink-bug hook pair above, which reaches the same counter-hook from biology. CAVEAT FOR FDM: nothing here was printed on a filament machine, and interference-fit and snap behaviour is exactly where 0.2 mm layer lines and bead width drift hurt most, hence the lower confidence; a PETG or TPU coupon in arrow and dovetail form, tested for engage/disengage force over 50 cycles, is the gate before this becomes a brick. The two reviews are cited for the classification frame only (micro-features, macro-pins, macro-lattices; geometric, frictional, hybrid, material-based), not as print evidence.
