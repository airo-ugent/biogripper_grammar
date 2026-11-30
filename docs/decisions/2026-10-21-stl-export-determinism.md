# 2026-10-21: STL export is byte-reproducible (`vertebra` lock boss, `pad_core` cells)

Bricks: `vertebra` (lock boss built one boss per boolean), `pad_core` (core cells cut one cell
per boolean). Geometry unchanged (same B-rep volume, area and bounding box); only the order in
which the solid is assembled. No YAML or parameter change. Decided by the cad-engineer (Opus) on
the orchestrator's dispatch of 2026-10-21 (item 1), from the "Cord routes" note of
`docs/decisions/2026-10-21-strip-in-round-channel.md` and the same note in
`docs/decisions/2026-10-21-pad_miura-template.md`. No Qwen code.

## Finding

The eight `tests/fixtures/*.json` designs compiled twice at 361d1f9 (main at 6033bdf plus
records), each design in its own `biogripper compile` process, two runs in parallel: 269 STLs per
run, 20 differ (18 vertebra segments of `first_finger_cfd08e0de7ef` and `vertebral_3finger`,
the two `pad_core` tips of `core_finger`), as the strip-in-round-channel entry reported.

- Vertebra: the same 3,868 triangles in a different order (sorted triangle sets equal).
- pad_core: the same vertices, but 12 triangles of 624 differ: the rectangular sheet faces
  are split along the other diagonal. Sorting triangles would not fix this one.
- Not a process effect: building the same parameters several times in one process gives 2 to 4
  different face orders (`face.center()` sequence) and STLs. A scan of every registry template
  at its defaults, six builds each in one process, varies for `vertebra` and `pad_core` only.
- Not OCCT threading: forcing `SetRunParallel(False)` on build123d's cut, fuse and common
  leaves the variation.
- The cause: a boolean whose result holds several disjoint pieces. `vertebra` built its twin
  lock bosses in one `BuildPart` (two cones fused into a two-solid compound, then intersected
  with a box) and fused that into the body; `pad_core` drew every core cell in one sketch (a
  multi-face compound clipped by a rectangle) and cut its extrusion. OCCT (OCP 7.9.3, build123d
  0.11.1) orders the pieces of such a result from maps keyed on shape pointers, which differ
  build to build; the order then sets the face order of the body and the start vertex of the
  cut faces' wires, and with them the triangle order and BRepMesh's choice of diagonal on a
  rectangle. Single-piece booleans and one cut with several separate tools (the pin holes) are
  reproducible.

## Fix at the source

- `VertebraCAD.build`: each boss is its own `BuildPart` (one cone, intersected with the box)
  fused into the body in the order of `_lock`'s centres.
- `PadCoreCAD.build`: each cell is its own sketch (the polygon clipped to the core height) and
  its own cut, in the order of `holes()`.

Fixing the order where it arises also fixes the bench meshes (`biogripper/sim/bench.py` calls
`export_stl` itself; not touched) and the STEP files. A canonical triangle sort in
`export_part` was not added: it would not fix the pad_core diagonals, and it would change the
bytes of all 249 STLs that were already reproducible.

## Proof

- Fixtures: the eight designs exported twice more in separate processes, then twice again: all
  four runs give the same 269 STLs byte for byte (sha256 lists equal).
- Against the old run: the 249 STLs that were reproducible are byte-identical; the 20 changed
  ones have the same mesh volume and area (to 1e-6); 12 of them have the same triangle set, the
  other 8 differ only in diagonals of flat faces. Every `compile.json` (part
  volumes, masses, BOM), `channels.json` and `joints.json` is identical.
- Old against new template, 91 parameter sets (every lock_out x lock_in x joint, the three
  cores at the defaults, 40 random draws of each brick over its YAML ranges): B-rep volume,
  area and bounding box equal to 7e-16 relative, same validity and solid count, and 3 to 8
  rebuilds of each new part give one STL.
- `tests/cad/data/nail_scoop_reference.json` and every reference test pass unchanged
  (`tip_nail_scoop` is not touched).

## Tests

`tests/cad/test_export_determinism.py` (44): every non-restricted template at its defaults
exports the same bytes three times in one process; the vertebra lock (both halves, boss only,
recess only) and the three pad_core cores eight times; `first_finger_cfd08e0de7ef` and
`core_finger` (two of the fixtures that varied) compiled in two processes give identical STLs
(marked `slow`). On the old templates nine of these fail (the recess-only case passed already).

## Tests that can become strict byte checks

- The whole-fixture comparisons of the decision entries ("Cord routes": main against a branch,
  all eight fixtures) can now require every STL byte-identical, not "as identical as main is to
  itself".
- `tests/cad/test_nail_geometry.py::test_parts_valid_before_the_shift_are_unchanged` compares
  bounding boxes and volumes with `nail_scoop_reference.json`; the table could carry the STL
  sha256 of each part (taken at the pinned OCP), making it a byte check.
- `tests/cad/test_pad_core.py::test_pad_plain_defaults_are_the_pre_split_geometry` and
  `tests/cad/test_nail_scoop_unbuildable.py::test_buildable_parts_are_unchanged_by_the_flag`
  compare volumes or validity of two builds that should be the same part; both can compare
  STL bytes.
- `tests/cad/test_spool_pulley.py::test_round_drum_ignores_the_context` is a byte check already.

Byte checks hold for one OCP build (`uv.lock`: cadquery-ocp-novtk 7.9.3.1.1); an OCP upgrade
changes tessellation and needs the hashes retaken.

## Open

- Other templates are reproducible at their defaults and in the eight fixtures; a template that
  fuses or cuts a multi-piece result elsewhere in its parameter space would vary again. The
  per-template test above runs at the defaults only. Rule for new templates: one piece per
  boolean, or several separate tools in one cut, never a pre-fused multi-piece tool.
