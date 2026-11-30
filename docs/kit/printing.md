# Printing

How a compiled design becomes a printed, confirmed part. Humans and agents follow the same
steps. The skills `print-queue` and `calibrate-brick` and plan Tasks 17, 18, 25 and 26 use this
page; the orchestrator runs the printer steps with the `bambu` skill.

No code in this repo calls the printer (decision D9 in
`docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md`). Printing goes only through the
`bambu` CLI of `~/tools/bambu-agent`; printer configuration and credentials live in
`~/.config/bambu/` and are never read into the repo, printed or posted.

Request templates, channels and the print-log rules are in `docs/kit/operations.md`; the
print-log schema and an example are in `hardware/prints/README.md`. They are not repeated here.

## 1. Slice

```
uv run biogripper compile <design.json> [--root build/x] [--finger 0]
uv run biogripper slice build/x/<design_id>/compile.json
```

`biogripper slice` runs `~/tools/bambu-agent/scripts/slice.sh` once per part (time and grams
for the DfM critic and readiness) and once per plate of each print group, with the material
mapping in `hardware/print-profiles/materials.yaml` (see its README). It writes:

- `<folder>/slice.json`: status (`ok`, `unavailable`, `failed`), totals, `per_part`,
  `per_plate` (file, minutes, grams, support grams, `slicer` settings), `plates` (group to
  file);
- `<folder>/plate-<group>.gcode.3mf`: the file to print, all parts of one print group on one
  plate (`plate-<group>-2.gcode.3mf` and on when they do not fit 300 x 300 mm);
- `<folder>/slice/`: the oriented STL and `.gcode.3mf` of each part.

### Per-part slicer settings (infill)

A print group is a material plus the part's slicer settings. Brick parameters that are slicer
settings rather than geometry (`SLICER_PARAMS` in `biogripper/compiler/cad/base.py`) travel in
`compile.json` as each part's `slicer` record:

| Brick parameter | Bricks | Process-profile key | Plate tag |
|---|---|---|---|
| `infill_pct` | `pad_plain`, `vertebra` (`pad_core` has none: its core is drawn) | `sparse_infill_density` (`30%`) | `infill30` |
| `wall_loops` | none yet (reserved) | `wall_loops` | `walls4` |

Only a value the design sets explicitly goes to the slicer. A part without one prints with its
material's profile (TPU 95A: 8 % gyroid, 3 walls), as before 2026-10-20. Note the mismatch this
leaves: the mass model, the MJCF density and the benches take an absent `infill_pct` as 15 %,
the TPU profile prints 8 %. Setting `infill_pct` explicitly makes print and model agree.

A part with settings is sliced with a derived process profile (its material's profile and
overrides plus the part's settings, written into the same profile overlay as the material
overrides) and goes onto its own plates: `plate-tpu95a-infill30.gcode.3mf` next to
`plate-tpu95a.gcode.3mf`. Each such plate is a separate print job (approval, snapshots,
confirmation) on the same filament. Bambu Studio's CLI has no per-object option, and
`slice.sh` loads one process profile per model; a 3MF with a per-object
`sparse_infill_density` in `Metadata/model_settings.config` was tried on 2026-10-20 (Bambu
Studio 02.08.02.61): as a plain 3MF the setting was ignored (two 20 mm PLA cubes, one at 80 %,
7.17 g with or without it), marked as a Bambu Studio project the CLI crashed. Hence one plate
per (material, settings) group.

Check on the first finger (`tests/fixtures/first_finger_cfd08e0de7ef.json`, finger 0, the tip
and the eleven vertebrae set to one `infill_pct`, 2026-10-20):

| `infill_pct` | `plate-tpu95a-infill<n>` (12 parts) | `f0_seg00` | `f0_tip` | design total |
|---|---|---|---|---|
| 10 | 130 min, 14.43 g | 3.27 g | 0.85 g | 26.13 g |
| 60 | 163 min, 19.99 g | 5.27 g | 1.03 g | 31.55 g |

The PLA plate (root, spool: 7.97 g) and the plain TPU plate (return strip, link-loop sheet:
3.35 g) were the same in both runs.

`unavailable` means `slice.sh` or Bambu Studio is missing (`~/tools/bambu-agent/install.sh
--slicer`, `BAMBU_STUDIO`); nothing is printed then.

Then `uv run biogripper dfm <compile.json> --slice <folder>/slice.json` and, for trial prints,
`biogripper readiness`.

## Readiness

```
uv run biogripper readiness <folder>/compile.json [--slice <folder>/slice.json] [--dfm <folder>/dfm.json] [--sim <sim.json>] [--guide] [--design <design.json>]
```

`biogripper/critics/readiness.py` checks the rules of spec section 6.4 and prints
`readiness: pass`, `warn` or `fail`, one line per rule, and writes `<folder>/readiness.json`.
Inputs it does not get are looked up next to `compile.json` (`slice.json`, `dfm.json`,
`sim.json`, `channels.json`, `assembly-guide.md`); the design JSON is found by its `design_id`
when `--design` is not given. A rule without its input is `pending`, and any pending rule
makes the result `warn`; any breach makes it `fail` (exit code 1).

- Budgets: 60 parts, 24 inserts, printed mass under 400 g, total mass with servos under 1 kg,
  total plus the 90 g heaviest target within the UR5e's 5 kg, print time under 30 h. A
  single-finger build is checked against the validator's whole-design estimate.
- Servo margin: tendon force at the force target under 0.6 x stall torque / spool radius;
  a servo brick's peak joint torque under 0.6 x stall torque (`hardware/servos.yaml`). Without
  a simulation result a static estimate is shown and the rule stays pending.
- Reach: IK on the UR5e at the platform height with the design's TCP offset. Until Task 20
  defines the approach poses, five placeholder poses stand in and the rule stays pending.
- Cable routing: every servo segment's `cable_in` meets the previous segment's `cable_out`
  within 0.3 mm; the tendon ports likewise.
- `--guide` writes `<folder>/assembly-guide.md`: the steps and numbers come from the BOM, the
  Qwen `assembly-guide` job writes the text of each step; a step it cannot describe, or whose
  text carries a number that is not in the BOM, reads `unknown` and fails the guide rule.
  Without `QWEN_BASE_URL` the job is skipped with a note.

Trial prints need `readiness: pass`.

## 2. Print (orchestrator, `bambu` skill)

1. `bambu list`; read `~/.config/bambu/NOTES.md`; `bambu status h2d --json` to see which AMS
   slot holds the material (or the external spool on the left nozzle). The material mapping
   says which nozzle and feed each material uses; TPU 95A is provisional (request 6).
2. Post the print approval in `#request` (template in `docs/kit/operations.md`: printer, file,
   filament, time, print class) and wait for Raman, Francis or Elias. Write
   `hardware/prints/<job>.yaml` with `status: approved` and `approved_by`.
3. `bambu snapshot h2d`: the plate must be empty. Attach the snapshot to the thread.
4. `bambu print h2d <folder>/plate-<group>.gcode.3mf --ams-map <slot> --confirm-plate-clear`
   (or `--no-ams` for the external spool). Never pass `--calibrate` unless a human asks: it is
   the printer's vibration and flow calibration, unrelated to the print class.
5. At layer 3 or later, `bambu snapshot h2d`: a part must be visible under the nozzle. If not,
   `bambu pause h2d` and post to `#request`.
6. `bambu wait h2d --interval 30 --snapshot` in the background. Look at a snapshot at least
   every 30 minutes and on any state change. Spaghetti, a detached part or a shifted layer:
   `bambu pause h2d`, post the snapshot in `#request` (paused template), set `status: paused`.
7. On `FINISH`: post the final snapshot in `#request` with the removal notice and the
   success-confirmation request. The part counts as printed only after a human answers; record
   `confirmed_by`, `status: confirmed_ok` or `rejected`, and `removed`.
8. Inspection: the human measures the key features listed in the print log (pin holes, tendon
   channels, walls, servo pockets) with callipers and notes defects. The orchestrator writes
   them into the print log with the nominal values; a deviation above the fit-class clearance
   of Task 18 is a defect. Check the log with
   `uv run biogripper ops print-log check hardware/prints/<job>.yaml`.
9. Post a photo to `#show-and-tell` when the print shows something worth seeing.

## Print classes

`calibration`, `finger_proof` and `first_print` jobs need the `#request` approval only.
`trial` jobs also need, before step 2, `experiments/shortlist-approved.md` written by Francis,
a `readiness: pass` and a finger proof per design; the `print-queue` skill checks them and
refuses otherwise. The class goes into the print log.

## Reference: the first vertebral finger

Finger 0 of `tests/fixtures/vertebral_3finger.json` (eleven vertebrae, TPU 95A), sliced on
2026-10-14 with the provisional TPU mapping: one plate, 178 min, 20.4 g. The printed result
of the G0 finger goes into `hardware/prints/`.
