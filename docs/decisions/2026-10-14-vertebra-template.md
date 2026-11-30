# 2026-10-14: `vertebra` brick template geometry and pitch range (plan Task 11)

Brick: `vertebra` (`biogripper/compiler/cad/vertebra.py`, `grammar/bricks/vertebra.yaml`).
Decided by the cad-engineer (Opus) in the Task 11 dispatch; open to change by Francis.

## Changes

1. **Joint model: separate pinned segments, not a living hinge.** The Nijs handover decision
   (2026-10-07) left open whether `vertebra` models the P5 proximal section (one TPU solid with
   dorsal living hinges, `assets/nijs/README.md`) or separate pinned vertebrae. The template
   builds one separate segment per vertebra, as the P5 distal vertebrae 6 to 11 are made. Why:
   the brick's ports are `pin2`/`pin2` (spec 4.2, kit convention of separate bolted or pinned
   parts for repairability), the search composes segments one at a time, and the per-brick
   archives and calibration coupons need a single-segment part. A monolithic living-hinge
   section is a different brick (a `flexure` chain or a new curated brick), not a `vertebra`
   variant.
2. **Joint geometry.** Neighbours abut on their end faces below the joint axis, which is the
   apex of a V notch on the flexion side (+Z): each end face above the apex is cut back by
   `wedge_deg / 2`, so the V closes at `wedge_deg` of flexion. The apex height is derived, in
   this priority: the flanks never meet below the flexion face (at least 1 mm of top land, so
   `height_mm` stays a driving dimension), the spine below the apex holds the pin holes, the apex
   lies at least 0.5 mm below the tendon channel (flexion moment arm), and a top land of
   `channel_mm + 2 * wall_mm` (and 30 % of the pitch). The spec fixes none of these.
3. **Pin holes**: two 2 mm holes across the width on the extension side, one per end (one central
   hole when the pitch is too short for two), for the pins that carry the return strip and the
   link loops ("pins through loops and holes", thesis p. 62). The pin clearance is a parameter
   defaulting to 0 until the Task 18 fit classes exist.
4. **Tendon channel** at `wall_mm` below the flexion face (the P5 1.2 mm palmar skin); the
   compiler places segments with flexion faces flush, so channels line up across a height taper.
   `channel_mm` comes from the finger's `route` brick.
5. **Joint types**: the end faces touch below the apex over a central band of 40 % of the width
   for `round` and `half_round_lock` (out-of-plane freedom, p. 61), 70 % for `rectangular`
   (against torsion, p. 52), 100 % for `full_width` (P4, p. 55); 0.4 mm relief outside the band.
6. **Half-round lock** on the notch flanks (fig. 46C): a frustum boss (base radius r, top 0.5 r,
   0.6 r proud) on the distal flank and a recess (+0.2 mm) on the proximal flank of the next
   segment; it engages when the notch closes. Twin bosses either side of the tendon channel or
   one below it, whichever is larger, so the channel never cuts a boss. A frustum and not a
   hemisphere because OCCT tessellates sphere poles into non-watertight STL (the DfM critic
   fails those). A design's `locks` list decides which segments carry boss and recess
   (`lock_out` on segment `after`, `lock_in` on the next), overriding the YAML default
   `joint: half_round_lock`; `intervertebral.boss_r_mm` sets r, clamped to what the flank fits.
7. **Parameter range: `pitch_mm` max 16 -> 20 mm** in `grammar/bricks/vertebra.yaml`. Why: the
   measured P5 hinge pitches are 20.0, 19.3, 17.7 and 16.0 mm (`assets/nijs/README.md`), and the
   grammar must be able to express the P5 as pinned vertebrae; the template builds valid
   solids up to 20 mm (tested at 20 x 20 x 27 mm).

## Known limits, for the validator and the critics

- `VertebraCAD.check(params)` reports parameter sets that build but have no flexion moment arm
  (tendon channel at or below the joint axis): short pitch with a wide wedge, or a low height
  with a thick wall and a wide channel. In a sweep of 76 parameter sets over the YAML ranges
  (route `channel_mm` 1 to 3), all 304 builds were valid single solids with the bounding box
  within 0.3 mm, and 30 sets lacked the moment arm. The fixture
  `tests/fixtures/vertebral_3finger.json` hits it on segments 9 and 10 (pitch 4.5 and 4 mm at
  the default 20 mm height, since the fixture sets only `pitch_mm`); a height taper fixes it.
- The fixture keeps the brief's pitch sequence (13.6 to 4 mm); whether it should switch to the
  measured P5 pitches is a fixture question for Task 6, not decided here.
- Slicing (Task 13): TPU vertebrae slice on the H2D right nozzle; Generic TPU on the left nozzle
  fails with code -68 (Task 4), lab answer pending in `#request`. Print orientation stays the
  YAML's `pin_axis_vertical` (part on its side, as the P5 finger was printed).
