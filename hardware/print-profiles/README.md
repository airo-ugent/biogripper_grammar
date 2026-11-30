# Print profiles

`materials.yaml` maps each kit material to the environment of
`~/tools/bambu-agent/scripts/slice.sh` for the Bambu H2D, plus project overrides. `biogripper
slice <compile.json>` (`biogripper/compiler/slice/slice_sh.py`) reads it; printing then follows
`docs/kit/printing.md`.

## Mapping (current, from `materials.yaml`; AMS off since 2026-10-15)

Since request 6 (2026-10-15, Raman and Sven) the AMS is off the printer: both nozzles run from
external spools, TPU 95A on the right and PLA on the left; PETG has no feed until a spool is
swapped in (coupon tranche 3 plans that swap on the right nozzle,
`hardware/calibration/coupon-plates/README.md`). `materials.yaml` is the source; this table
was generated from it on 2026-10-21.

| Material | Filament profile | Nozzle | Feed | Status |
|---|---|---|---|---|
| `tpu95a` | `Generic TPU @BBL H2D` with overrides | right (`EXTRUDER: 2`) | external |  |
| `petg` | `Generic PETG @BBL H2D` with overrides | right (`EXTRUDER: 2`) | AMS |  |
| `pla` | `Generic PLA @BBL H2D` with overrides | left (`EXTRUDER: 1`) | external |  |

## Mapping (2026-10-14, superseded)

| Material | Filament profile | Nozzle | Feed | Status |
|---|---|---|---|---|
| `tpu95a` | `Generic TPU for AMS @BBL H2D` with overrides | right (`EXTRUDER: 2`) | AMS | provisional, request 6 in `#request` |
| `petg` | `Generic PETG @BBL H2D` with overrides | right (`EXTRUDER: 2`) | AMS | |
| `pla` | `Generic PLA @BBL H2D` with overrides | right (`EXTRUDER: 2`) | AMS | |

All three use `Bambu Lab H2D 0.4 nozzle`, `0.20mm Standard @BBL H2D` and the
`Textured PEI Plate`. Profile names were checked against `resources/profiles/BBL/` of Bambu
Studio 02.08.02.61; `tests/slice/test_slice_sh.py` checks them again whenever Bambu Studio is
installed.

TPU 95A: the plan put TPU on the left nozzle from the external spool. The slicer refuses
`Generic TPU` on the left nozzle (code -68, `docs/decisions/2026-10-14-qwen-serving.md`), so
TPU 95A is mapped to the right nozzle with the `TPU for AMS` profile until the humans decide
(request 6). That means a TPU 95A spool in an AMS slot. The site notes
(`~/.config/bambu/NOTES.md`) list the left route as untested and no TPU in the AMS, so the
first TPU job is watched closely (layer-3 snapshot and the half-hourly looks of
`docs/kit/printing.md`). When the decision lands, change `FILAMENT`, `EXTRUDER`, `feed` and
remove `pending`.

## Overrides

Values from Seppe Nijs's P1S projects (`assets/nijs/p5/print-settings/`) where they apply:

- TPU 95A (finger plate, Generic TPU): 240 C nozzle, 3.2 mm3/s maximum flow, retraction
  0.4 mm (at most 0.8 mm), 0.15 mm layers, 3 walls, 8 % gyroid infill (his per-finger value),
  5 top and 3 bottom layers, outer wall 20 mm/s.
- PLA (hub) and PETG (handle): the system temperatures; the H2D default of 2 walls and 15 %
  infill matches his; 5 top and 3 bottom layers.
- All three: tree supports on the build plate only at 30 degrees, as he printed them. The H2D
  default process has supports off.

`slice.sh` has no override hook, so `slice_sh.py` builds an overlay: a temporary folder with an
`AppRun` symlink to the real Bambu Studio and `resources/profiles/BBL/` holding symlinks to all
system profiles plus a derived filament and process profile per material (named
`<parent> biogripper <material>`, `inherits` the parent, values broadcast to the parent's
per-extruder list length). `slice.sh` is run with `BAMBU_STUDIO` pointing at the overlay; it
flattens the derived profile like any other. The sliced `.gcode.3mf` records the derived names
in `filament_settings_id` and `print_settings_id`, so a print log can show which settings a
part had.

Override values are strings as in Bambu Studio profiles (`"1"`, `"8%"`, `"0.15"`), never YAML
booleans.

## Build volume

`machine.build_volume_mm` is `[350, 320, 325]` from the flattened `Bambu Lab H2D 0.4 nozzle`
profile (`printable_area`, `printable_height`). Each nozzle reaches less:
`machine.nozzle_area_mm` (left x 0 to 325 mm, right x 25 to 350 mm, both y 0 to 320 mm; height
320 mm left, 325 mm right). Plates are laid out inside 300 x 300 mm.

## Support grams

The slicer reports support weight only for a separate support filament. With one filament,
the support is part of `weight`, and the `support_used` flag in `slice_info.config` only says
supports are enabled (it is true for a 20 mm cube). `slice_sh.py` then estimates support as the
overhang area (faces steeper than 50 degrees from vertical, off the bed, DfM critic) times a
1 mm shell at the material density and sets `support_estimated: true`. Readiness (Task 22)
applies the 20 % TPU and 40 % PLA or PETG limits to `support_g / grams`.

## Adding a material

1. Find the H2D filament profile: `ls "$(dirname "$BAMBU_STUDIO")/resources/profiles/BBL/filament" | grep H2D`.
2. Add an entry with `PRINTER`, `PROCESS`, `FILAMENT`, `EXTRUDER`, `BED`, `feed`,
   `density_g_cm3` and, where needed, `overrides: {filament: ..., process: ...}`.
3. Add its density to `DENSITY` in `biogripper/compiler/cad/base.py` (through the
   cad-engineer) so masses and support estimates agree.
4. Slice a 20 mm cube with it (`biogripper slice` on a one-part `compile.json`) and note time
   and grams in the commit.

## Check of 2026-10-14

20 mm cube through `slice_parts` with this mapping (supports enabled, so slightly above the
Task 4 figures for TPU): PLA 20.4 min 3.60 g, PETG 27.1 min 3.57 g, TPU 95A 31.8 min 3.82 g.
