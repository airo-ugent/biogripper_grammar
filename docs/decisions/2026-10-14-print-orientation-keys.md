# 2026-10-14: Every declared print orientation resolves

Written by an Opus dispatch of the orchestrator, from open question 2 of
`2026-10-14-passive-wrist-templates.md`. Status: implemented on its branch. No template
(geometry code) changed; brick YAMLs changed only in `printability.orientation`.

## Cause

`critics/dfm.py` looked up `ORIENT_UP.get(key, ORIENT_UP["flat"])`, and so did the slicer
wrapper (`compiler/slice/slice_sh.py`) and the brick benches (`sim/bench.py`). Eight keys that
brick YAMLs declare were not in the table (`flange_down`, `pad_down`, `axis_vertical`,
`pivot_axis_vertical`, `bristles_up`, `spines_up`, `bands_flat`), so those parts were checked
and sliced +Z up without anyone choosing it. For the X-axis wrists that put the disc on its rim.

## Change

- `ORIENT_UP` defines every key in use; `orient_up(key)` raises `UnknownOrientation` for any
  other key. The DfM critic fails the part (`<part>: unknown print orientation '...'`), the
  slicer wrapper refuses it before `slice.sh` runs (like an oversize part), the bench records an
  error, and the validator rejects a design using a brick whose YAML key is unknown
  (`print_orientation`, `grammar/validate.py: orientation_errors`).
- Brick benches (`sim/bench.py: cad_part`): a multi-part brick is now checked part by part at
  each part's orientation (`part_orientations`, else the brick key), worst overhang and thinnest
  wall over the parts, as the compiler emits it. Before, the assembled stack was checked as one
  mesh; at +X the `wrist` stack scored 0.262 (the hub plate over the segments), its parts
  0.138 at most. Per-brick archives of `wrist`, `dxl_wrist`, `dxl_joint`, the passive wrists and
  `tip_nail_scoop` were run with the old proxy; their DfM validity can change on a re-run.
- Test `tests/slice/test_orientation.py`: every `printability.orientation` in `grammar/bricks`
  resolves; the slicer wrapper turns `edge_flat`, `wrist_axis_vertical`, `wrist_axis_reversed`,
  `flange_down` and `proximal_down`; unknown keys fail in all three places.

## Frames and the choice per brick

The templates disagree on the flange normal: the mounts (`mounts.py`) and the palm (`hub.py`)
have it along Z (robot or mount side -Z); `wrist` and `dxl_wrist` along X (x = 0 on the mount
face); `finger_root` and `dxl_joint` use the `base.py` frame (+X distal). One `flange_down`
vector cannot fit them all, so `flange_down` keeps its mount-frame meaning (+Z up) and the
other bricks name their axis. Overhang fractions below are at default parameters (DfM limit
0.25), up vector -> fraction.

| Brick | Key | Up | Why |
|---|---|---|---|
| `rm49`, `rq85_finger`, `palm` | `flange_down` | +Z | robot or mount side on the bed; rm49 0.011, rq85 0.000, palm 0.004 (no bay) |
| `dg2f_tip` | `flange_down` | +Z | mount frame; no template yet (Tesollo drawing) |
| `iso50` | `flange_up` (new) | -Z | the robot side has a 31.5 mm centring boss 2 mm high: boss down leaves the 63 mm rim on supports (0.236); gripper side down 0.000 |
| `finger_root` | `proximal_down` (new) | +X | the palm-side face on the bed, screw bores vertical; 0.008 against 0.047 at +Z |
| `wrist` | `wrist_axis_vertical` | +X | mount face on the bed (ring 0.009, plate 0.009, segments 0.138) |
| `dxl_wrist` | `wrist_axis_reversed` | -X | at +X the output ring fails (0.272, a 7 mm2 footprint); at -X output 0.015, housing 0.151, both pass until `part_orientations` exist |
| `dxl_joint` | `flat` | +Z | +X would stand the fork on a 7 mm2 edge (0.236); +Z gives housing 0.021, fork 0.039 |
| `pad_plain`, `pad_scales`, `pad_pocket`, `tip_bistable` | `flat` (was `pad_down`) | +Z | contact face up: contact face down gives scales 0.166, pocket 0.116 (pocket roof bridged), bistable 0.244 (arch bridged); +Z 0.041, 0.040, 0.115; pad_plain equal (0.044) and was sliced +Z for the first finger |
| `wrist_waterbomb`, `wrist_cross_flexure` | `wrist_axis_vertical` (brick level) | +X | used by the benches only; the parts keep `part_orientations` |
| `spool` | `axis_vertical` | +Z | horn axis Z, horn-side flange on the bed (0.058) |
| `pad_bristle`, `pad_microspine` | `bristles_up`, `spines_up` | +Z | contact side up |
| `rolling_contact` | `bands_flat` | +Z | no template yet; bands in XY, the cad-engineer confirms when it lands |

`pad_down` stays defined (-Z, contact face on the bed) so earlier compiles stay checkable; no
brick declares it now.

## Open (cad-engineer, template changes)

1. `dxl_wrist`: the housing prefers +X (0.051) and the output ring -X (0.015); the brick key
   is -X for both until `part_orientations` give housing `wrist_axis_vertical` and output
   `wrist_axis_reversed`. The brick is `pending_drawing`, so no search uses it yet.
2. `wrist` segments print at +X with 0.138; `pin_axis_vertical` gives 0.027 (`part_orientations`).
3. `palm` with the actuator bay (`spool_count` > 0): +Z stands it on the drum (0.182 in the
   fixture compile); finger side down 0.080. A spool-count-dependent `part_orientations` would
   settle it.
4. `dxl_joint` housing and fork prefer +Z and -X respectively (`part_orientations`).

## First-finger compile (`build/first-finger/a460bbd39fbb`, sliced today)

DfM re-run read-only (no reslice): status `pass` before and after. The design has no mount or
wrist part. `f0_root` 0.047 at the old fallback and at `flange_down` +Z; at the new YAML key
`proximal_down` 0.008. `f0_tip` 0.038 (+Z); 0.037 at the stored `pad_down` key; the new YAML
key `flat` is what was sliced. `f0_spool0` 0.058 unchanged. No verdict changes; the plates
stand. The 3-finger fixture (`build/fixture/db19a0192534`): mount 0.236 -> 0.000 (`flange_up`),
hub 0.182 unchanged, roots 0.047 -> 0.008; no verdict changes.
