---
id: blk_shear_loaded_tiles_with_peel_release
name: Shear-loaded tiles with peel release
organism: Gekkonidae (geckos); directional setal engagement and peel-off detachment
  of the toe
structure: A palm carrying two opposed flat tiles whose faces are directional wedge
  adhesive, each tile sprung from behind and tied to its neighbour by one cord, plus
  a tendon-locked ball joint at the wrist. Four tiles in total, wired as two pairs
  that share no load path, worked by three hobby servos.
function: 'Lets a free-flying robot perch on and grasp smooth or gently curved panels
  without pinching or enclosing them, and hand the object back with almost no impulse,
  which matters when the gripper and target are both floating. The tiles hold a grasp
  with zero power draw and are reusable: the wedge adhesive keeps working past thirty
  thousand loading cycles.'
mechanism: Pulling the load cord that is tied to the middle of the cord between the
  two tiles shears both tiles inward first and then presses them normally onto the
  surface, which is exactly the engagement direction of a wedge tread. Releasing that
  tension and pulling gently on release cords tied at the tile corners applies a local
  peeling moment that walks a debond front across each tile, so release is nearly
  force-free. That combination is why the wedge tread was chosen over mushroom-shaped
  tips, which hold well but demand high forces to engage and disengage and would kick
  the target away on release.
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Flight gripper structure printed in ULTEM, with an identical gripper printed in
  cheaper material first for tolerance, fit and interface checks (process stated only
  as 'printed'), Cauligi et al. 2020
- Adhesive tiles 3D-printed in AlSi10Mg with wedge-shaped gecko adhesive cast directly
  onto the front face, a route adopted for ISS flight-safety reasons, Cauligi et al.
  2020
actuation:
- tendon
- servo
- passive
parameters:
- name: tiles_per_gripper
  min: 4
  max: 4
  unit: count
  note: two independent pairs with no load sharing; redundancy preferred because one
    pair already exceeds the holding force needed
- name: load_cord_tie_fraction
  min: 0.5
  max: 0.5
  unit: fraction of inter-tile cord span
  note: tied at the middle so one pull produces shear then normal load on both tiles
    at once
- name: release_cord_tie_points
  min: 4
  max: 4
  unit: count
  note: release cords at the tile corners, which is what introduces the peeling moment
    instead of a flat pull-off
- name: tile_backing_preload
  min: null
  max: null
  unit: null
  note: a tensioning cord held taut through dowel pins with an in-line extension spring
    behind each tile; spring rate not given
- name: wrist_rotational_compliance
  min: 10
  max: 10
  unit: deg
  note: ball-joint travel available in each rotational direction to absorb approach
    misalignment
- name: wrist_locking_tendon_pairs
  min: 3
  max: 3
  unit: count
  note: three pairs on one servo; energised locks pitch, yaw and roll, de-energised
    returns the wrist to free compliance
- name: servos_per_gripper
  min: 2
  max: 3
  unit: count
  note: two servos for the load cords of the two pairs, one common servo for the release
    cords; a servo also rotates the fingertip module for pose alignment
- name: adhesive_reuse_cycles
  min: 30000
  max: 30000
  unit: cycles
  note: stated as 'at least' for the wedge class; the number of cycles before a printed
    TPU tread would fail is the main unknown
references:
- doi: null
  arxiv: '2009.09151'
  title: Design and Development of a Gecko-Adhesive Gripper for the Astrobee Free-Flying
    Robot
  year: 2020
  resolved: true
- doi: 10.1007/s00161-009-0108-2
  arxiv: '0906.1477'
  title: Mechanics of Reversible Unzipping
  year: 2009
  resolved: true
tags:
- adhere
- grasp
- capture
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: direct overlap with blk_tendon_loaded_adhesive_tiles_with_peel (same
  gecko mechanism, same tendon-load and peel-release scheme). What this card adds
  is the topology detail that a template needs - the mid-span load tie that turns
  one pull into shear-then-normal, four corner peel points per tile pair, spring-behind-tile
  preload, the tendon-locked ball joint that is rigid only while energised, and a
  reuse figure of thirty thousand cycles. Cross-check with blk_gecko_toe_pad_self_peeling_release,
  which is the biological version of the same release, and with the ratchet/lock family
  for the tendon-locked wrist. 0906.1477 (abstract only) is cited because it is the
  mechanics behind the corner-peel release: an elastic layer on breakable springs
  under end-point loading switches from incremental debonding to sudden decohesion
  of a whole segment, and its critical debonding threshold is what the corner cords
  exploit; it also explains why a mushroom face lets go unstably (see card 2). print_scale_mm
  30-90 mm: tile 30-45 mm and the opposed pair plus palm to about 90 mm, which is
  the size class of a cobot finger pad; the source gives no tile dimensions in the
  text I read, so this is my proposal. bio_scale_mm [10, 50] is an estimate for a
  gecko toe/toe-pad appendage, NOT a source-reported figure - the paper reports no
  organism dimensions. fdm_evidence is empty deliberately: ''printed in ULTEM'' and
  ''printed in AlSi10Mg'' name materials, not processes, so per the rules they sit
  in other_print_evidence; ULTEM on a fused-filament machine is nonetheless the most
  likely reading and a promotion check should confirm it from the full text, which
  I could not read past the first 20k characters.'
provenance:
  query: gecko-inspired adhesive
  seed: g002
  source: arxiv
  worker: g002
  batch: 3
---

# Shear-loaded tiles with peel release

Organism: Gekkonidae (geckos); directional setal engagement and peel-off detachment of the toe.

Structure. A palm carrying two opposed flat tiles whose faces are directional wedge adhesive, each tile sprung from behind and tied to its neighbour by one cord, plus a tendon-locked ball joint at the wrist. Four tiles in total, wired as two pairs that share no load path, worked by three hobby servos.

Function. Lets a free-flying robot perch on and grasp smooth or gently curved panels without pinching or enclosing them, and hand the object back with almost no impulse, which matters when the gripper and target are both floating. The tiles hold a grasp with zero power draw and are reusable: the wedge adhesive keeps working past thirty thousand loading cycles.

Mechanism. Pulling the load cord that is tied to the middle of the cord between the two tiles shears both tiles inward first and then presses them normally onto the surface, which is exactly the engagement direction of a wedge tread. Releasing that tension and pulling gently on release cords tied at the tile corners applies a local peeling moment that walks a debond front across each tile, so release is nearly force-free. That combination is why the wedge tread was chosen over mushroom-shaped tips, which hold well but demand high forces to engage and disengage and would kick the target away on release.

Scale: organism 10 to 50 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- Flight gripper structure printed in ULTEM, with an identical gripper printed in cheaper material first for tolerance, fit and interface checks (process stated only as 'printed'), Cauligi et al. 2020
- Adhesive tiles 3D-printed in AlSi10Mg with wedge-shaped gecko adhesive cast directly onto the front face, a route adopted for ISS flight-safety reasons, Cauligi et al. 2020

References:
- Design and Development of a Gecko-Adhesive Gripper for the Astrobee Free-Flying Robot (2020), arXiv:2009.09151
- Mechanics of Reversible Unzipping (2009), doi:10.1007/s00161-009-0108-2

Notes. OVERLAP: direct overlap with blk_tendon_loaded_adhesive_tiles_with_peel (same gecko mechanism, same tendon-load and peel-release scheme). What this card adds is the topology detail that a template needs - the mid-span load tie that turns one pull into shear-then-normal, four corner peel points per tile pair, spring-behind-tile preload, the tendon-locked ball joint that is rigid only while energised, and a reuse figure of thirty thousand cycles. Cross-check with blk_gecko_toe_pad_self_peeling_release, which is the biological version of the same release, and with the ratchet/lock family for the tendon-locked wrist. 0906.1477 (abstract only) is cited because it is the mechanics behind the corner-peel release: an elastic layer on breakable springs under end-point loading switches from incremental debonding to sudden decohesion of a whole segment, and its critical debonding threshold is what the corner cords exploit; it also explains why a mushroom face lets go unstably (see card 2). print_scale_mm 30-90 mm: tile 30-45 mm and the opposed pair plus palm to about 90 mm, which is the size class of a cobot finger pad; the source gives no tile dimensions in the text I read, so this is my proposal. bio_scale_mm [10, 50] is an estimate for a gecko toe/toe-pad appendage, NOT a source-reported figure - the paper reports no organism dimensions. fdm_evidence is empty deliberately: 'printed in ULTEM' and 'printed in AlSi10Mg' name materials, not processes, so per the rules they sit in other_print_evidence; ULTEM on a fused-filament machine is nonetheless the most likely reading and a promotion check should confirm it from the full text, which I could not read past the first 20k characters.
