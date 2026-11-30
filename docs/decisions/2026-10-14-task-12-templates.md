# 2026-10-14: Task 12 brick templates, kit interfaces, taper rule and fixture

Decided by the cad-engineer (Opus) in the Task 12 dispatch; open to change by Francis. The
Dynamixel bricks have their own entry, `docs/decisions/2026-10-14-dxl-bricks.md`. No code was
generated through Qwen: every template was written by the cad-engineer, because the interface
decisions below run through all of them.

Templates added (`biogripper/compiler/cad/`): `tips.py` (`PadPlainCAD`, `PadScalesCAD`,
`PadPocketCAD`, `PadBristleCAD`, `TipBistableCAD`), `mounts.py` (`Iso50CAD`, `Rm49CAD`,
`Rq85FingerCAD`, `Dg2fTipCAD`), `hub.py` (`PalmCAD`, `FingerRootCAD`), `tendon.py`
(`RouteCAD`, `ReturnStripCAD`), `actuator.py` (`SpoolCAD`, `HostJawCAD`), `fin_ray.py`,
`flexure.py`, `log_spiral.py`, `jamming_string.py` and `locks.py`. Tests:
`tests/cad/test_templates.py`, `tests/cad/test_assemble.py`.

## 1. Module layout and `cad:` paths

The plan groups templates by file (`tips.py`, `mounts.py`, ...); the Task 7 YAMLs pointed at
one module per brick. The YAML `cad:` paths of 19 bricks now point at the grouped modules
(plan file list). `host_jaw` gets `cad: ...actuator:HostJawCAD` (a 2 mm marker cube the
compiler never emits, as the plan asks). Only the path changed, no parameter.

## 2. Kit interfaces (spec 4.2 fixes only "M3 inserts in 4.0 mm bores, 2 mm pins")

- **Hub pattern** (`m3insert` between mount, wrist and palm): four M3 on a 42 mm circle at 22.5,
  112.5, 202.5 and 292.5 degrees. The distal part carries the inserts (6 mm bores); the
  proximal part has 3.4 mm clearance holes with 6.5 x 3.5 mm counterbores on its proximal
  face. The angles keep clear of the ISO 9409-1-50 M6 holes (45 degrees) and dowel (0 degrees).
- **Root pattern** (palm or `rq85_finger` to a finger root): two M3 10 mm apart across the
  finger width at mid-height; inserts in the palm (or mount), screws run the length of the root
  from 6.0 x 2.5 mm counterbores (DIN 7984 low head) in its distal face. Every screw is
  reachable with the gripper on the robot; a finger comes off without removing the palm.
  Consequence: the root needs 17.6 mm of width (`finger_root.base_w_mm` min 10 -> 18) and
  12 mm of height; the root's inserts sit in the palm, so the compiler counts 4 + 2 per finger
  in the hub, none in the root.
- **Spool**: mounts on the servo horn with the horn screws; no inserts (the YAML's
  `mech_in: m3insert` is a misnomer, see questions). `assemble.INSERTS["spool"]` 2 -> 0.

## 3. Taper rule (one definition for CAD, MJCF and Task 20)

Segment j of a finger: `pitch_mm` is the segment's own value (the pitch sequence is the segment
list). The section keys `width_mm`, `height_mm`, `side_mm`, `base_mm`, `bead_mm` are the YAML
default times `taper.ratio ** j` unless the segment sets them explicitly, which wins.
`log_spiral` scales its own section by its `index`; `dxl_joint` has the servo's envelope.
Implemented in `assemble.segment_params`. Note: `build_mjcf.seg_dims` (Task 14) also scales
explicit values by `ratio ** j`; the two agree on the fixture only because it sets
`ratio: 1.0`. The MJCF side needs the "explicit wins" change (question 1).

## 4. Fixture `tests/fixtures/vertebral_3finger.json`

Orchestrator decision (a) and the coordinator's follow-up: a height taper per segment, keep the
pitch sequence, pass `biogripper validate` with no errors.
- **Pitches** 13.6, 12.3, 11.5, 10, 9, 7, 6, 5.5, 5, **5, 5** (segments 9 and 10 raised from 4.5
  and 4 mm). At 4.5 and 4 mm with the 60 degree wedge no height gives the 1.25 mm moment arm:
  the notch flanks meet under the top land whatever the height (swept over heights 6.4 to
  20 mm: at most 1.17 mm at 4.5 mm pitch, at most 0.82 mm at 4 mm), which corrects the "a
  height taper fixes it" line of `2026-10-14-vertebra-template.md`. The measured P5 pitches are all 16 mm or more.
- **Heights** 24.5, 22.0, 19.6, 17.1, 14.7 (P5 proximal section, 27.0 mm at the base block to
  14.7 mm at vertebra 5, interpolated), then 11.2, 9.4, 8.1 (P5 distal vertebrae 6 to 8, in-plane
  size of shells 1 to 3), then 8.0, 8.0, 8.0 (P5 7.4, 7.1, 6.4 mm, held at 8 mm: below it the pin
  hole wall drops under 1 mm at these pitches).
- **Widths** 20.0, 18.5, 17.0, 15.5, 14.0, 12.5 (P5 proximal section, 20 mm at the base to
  12.5 mm at vertebra 5), then 11.2, 10.0, 9.0, 8.0, 7.0 (extrapolated, the distal widths are
  not measured). A constant 18 mm width stalls the MJCF curl test (tip displacement 5.6 to
  10 mm against the 20 mm threshold); with this taper 86 to 129 mm.
- `taper.ratio: 1.0` (all sections explicit), `joint: round` on segments 6 to 10 (they carry no
  lock in the design; the validator calls `VertebraCAD.check` without the lock context and the
  default `half_round_lock` asks for a boss that does not fit at 9 mm width).
- design_id 24796bd10d78 -> db19a0192534. Tests pinned to fixture numbers updated:
  `tests/grammar/test_schema.py` (pitches), `tests/mjcf/test_build_mjcf.py` (strip width 18 ->
  20 mm), `tests/search/test_archive.py` (cells (2, 2, *) -> (2, 3, *)),
  `tests/search/test_descriptors.py` (slenderness 4 to 5 -> 7 to 7.5: 89.9 mm over 12.5 mm),
  `tests/slice/test_slice_sh.py` (finger 0 now also has root, spool, tip and strip).

## 5. YAML changes (each also marked in the YAML)

| Brick | Change | Why |
|---|---|---|
| `finger_root` | `base_w_mm` min 10 -> 18 | root pattern screws (section 2) |
| `pad_pocket` | `length_mm` min 8 -> 15 | 12 mm pocket plus 1.5 mm end walls |
| `route` | `channel_mm` max 3 -> 5 | the tendon validator needs 4 mm for a `tpu_strip` (coordinator) |
| `flexure` | `hinge_len_mm` default 5 -> 2.5 | at the 10 mm default pitch the blocks keep 3.75 mm for the pin holes |
| `palm` | `mech_out` pin2 -> m3insert | roots bolt on with two M3 (coordinator, P5 hub bolts the fingers) |
| `tip_bistable` | comment on `snap_n` | see section 6 |
| `dxl_joint` | `pitch_mm` min 20 -> 34 | see the Dynamixel entry |
| 19 bricks | `cad:` path | section 1 |

## 6. Geometry choices per family (what the spec and plan do not fix)

- **Tips**: proximal face flat (abuts the last segment like a vertebra end), one 2 mm pin hole
  2.2 mm from the proximal and dorsal faces, the chain's tendon channel continues as a blind
  hole half the pad deep; the compiler passes the last segment's width and height (16 x 10 mm
  standalone). Plain: distal edges filleted at min(0.3 x min(w, h), 0.4 x length, 3 mm).
  Scales: sawtooth cut into the contact face, tooth depth 0.4 x `scale_pitch_mm` (at most
  0.25 x height), step facing distal. Pocket: the pad grows to at least 14.4 x 10 mm; pocket
  against the distal end wall (1.5 mm); 2.5 mm cable channel on the pocket floor at y = w/4 to
  the proximal face. Bristle: base max(height - bristle_h, 4 mm), pitch at least d + 0.2 mm
  so bristles never fuse; status stays `template`. Bistable: two end blocks with side rails,
  a circular arch leaf rising 8 % of its span, 1.5 mm pad on the crown; `snap_n` is the target
  snap-through force in newtons at the pad centre, mapped to leaf thickness 0.5 + 0.1 x snap_n
  mm (0.6 to 1.5 mm) until the Task 18 coupon gives the measured law.
- **Mounts**: ISO 50 plate 63 x 8 mm with a 2 mm boss; RM49 plate 63 x 8 mm, the six M4 holes
  clocked to start at 37.5 degrees so the kit pattern misses them; `rq85_finger` a 24 x 24 x 8 mm
  block with the placeholder 2F-85 pattern and the root pattern inserts; `dg2f_tip` raises
  `NotImplementedError("pending Tesollo drawing")`, which the compiler lists as missing.
- **Palm**: 14 mm plate (two 6 mm insert rows from either face, 2 mm between); 1 mm root
  locating pockets; finger k at 90 + 360 k / n degrees, radius spacing / (2 sin(pi / n)),
  pockets yawed by `angle_deg`; a 3 mm tendon hole per finger under the root's channel. With
  spool tendons: an 8 mm plate over a 50 mm drum holding one XL330 bay (30 x 24 x 20 mm plus
  0.3 mm), open toward the mount, the mount inserts in the drum's bottom, an 8 x 5 mm cable
  exit. One bay for any number of spools (plan wording); `PalmCAD.check` warns when a design
  has more than one spool tendon (question 3).
- **Finger root**: block `base_h` x max(`base_w`, 17.6) x max(first segment height, 12 mm);
  `angle_deg` cuts the distal face back about Y keeping the full length on one edge, so the
  bounding box stays `base_h`.
- **Return strip**: 1.8 mm holes across the 6 mm width, 3 mm from each end; below 3.4 mm
  thickness the strip thickens to 3.4 mm over a 6 mm lug at each end (0.8 mm hole walls).
- **Spool**: 2 mm horn flange, 8 mm drum, 1.5 mm top flange, flanges 2 mm over the drum;
  horn screws counterbored from the top when the drum radius leaves room, else full-length
  screws (`check` says so); 4.5 mm centre hole for the horn screw head; 1.2 mm radial tendon
  hole into the centre bore for the knot.
- **Fin ray**: width 18 mm (no YAML parameter); 4.4 mm base block with two pin holes; ribs
  evenly between the base block and 85 % of the point where the inner faces meet; the whole
  ray is one segment of `length_mm` in the chain (`chain_length`), `pitch_mm` is not used.
- **Flexure**: height = `height_mm` if given, else the width; gap open on the flexion side,
  hinge flush with the dorsal face; pin holes 1.8 mm from the block ends (0.8 mm walls) when
  the block is 3.6 mm or longer.
- **Log spiral**: a `round` vertebra of section `start_mm * ratio ** index`, floor 6 mm.
- **Jamming string**: beads cut flat at both ends to min(0.85 x bead, pitch), which also
  removes the sphere poles (watertight STL); one part per bead; chain length `bead_count x
  pitch_mm`.
- **Locks**: `IntervertebralCAD` is the frustum boss on a disc of `chamfer_mm` (coupon and
  test); in designs the lock stays a vertebra feature. `RatchetCAD`: strip 4 mm wide, 1.5 mm
  back, teeth 0.5 x pitch high; pawl block 8 mm long with 1.2 mm walls and 0.3 mm slot
  clearance; emitted as `f<i>_ratchet_strip` and `f<i>_ratchet_pawl`.
- **Wrist**: rings 50 x 8 mm (mount side, kit inserts) and hub diameter x 6 mm (hub side, kit
  clearance holes); square section min(22 mm, 0.4 x hub diameter) so the hub screws stay
  outside the stack; vertebra family double-notched (30 degree V on both faces) with a 5 mm
  central passage and the wrist tendon pair at +-(s/2 - 1.2 - ch/2); the palm gets holes for
  the pair (`wrist_tendon_pts`, wrist (y, z) -> palm (x, y) = (z, y)).

## Questions for the orchestrator

1. MJCF taper: `build_mjcf.seg_dims` scales explicit section values by `ratio ** j`; the rule
   above says explicit wins. Task 14 owner to align.
2. The validator's `brick_geometry` calls `check()` without design context (locks, index, the
   root's segment height); segments without a lock must say `joint: round` to pass.
   Passing the compiler's context (`assemble.segment_params`) would remove that.
3. The fixture has three spools and the palm one XL330 bay. Couple the three tip tendons (the
   P5 nylon coupler, one servo) or plan a servo hub with three bays (Task 26)?
4. The validator counts 2 inserts per spool (16 for the fixture); the compiler counts 10.
5. `spool.ports.mech_in: m3insert` should become a horn interface (`dxl_horn`); not changed
   here because the port validators of Tasks 8 to 10 read it.

## Follow-up 2026-10-14: questions 1, 2 and 4 closed (one shared rule module)

Opus follow-up dispatch from the orchestrator. The rules the compiler, the validator and the
MJCF builder share now live in `biogripper/grammar/effective.py` (pure Python, no CAD
import), so they cannot drift:
- `insert_count` and `part_count` (with `parts_of` for the multi-part templates): the
  validator's budgets and the compiler's `CompileResult.inserts` call the same function. The
  fixture now counts 10 inserts and 47 printed parts in both (the validator had 16 and 50: 2
  inserts per spool and the servo as a part). Servos are BOM items, not printed parts; the
  60-part budget counts printed parts. `tests/cad/test_assemble.py` pins `parts_of` against
  every multi-part template's `parts()`.
- `segment_params` and `section_mm` (moved from `assemble.py`, which re-exports them):
  `build_mjcf` sizes its segment geoms from them, so explicit `width_mm` and `height_mm` win
  over `taper.ratio` in MJCF too (question 1); a `log_spiral` geom now takes the compiler's
  `start_mm * ratio ** index` section.
- `segment_context`: the per-segment parameters the compiler passes to a template (taper,
  channel, lock flags). The validator's `brick_geometry` calls `check()`
  with them (question 2), so a vertebra with the default `joint: half_round_lock` and no lock
  entry is checked without boss or recess, as it is built. `VertebraCAD.check` now reads
  `lock_out` and `lock_in` the way `build` does (explicit flags win over the `joint`
  default); a standalone call without flags is unchanged. The fixture keeps its
  `joint: round` on segments 6 to 10 (removing it would change its design_id); it is no longer
  needed.
