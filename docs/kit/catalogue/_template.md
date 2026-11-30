# `<brick>`

Template of a brick page (plan Task 28 step 1). `scripts/make_catalogue.py` writes one page per
brick of `grammar/bricks/` with these sections in this order; `tests/kit/test_kit_catalogue.py`
checks the order. Every field names its source file. A field without data says "not on
record"; nothing is invented. Prose fields say "to be written (writer pass at G1)" until the
writer agent fills them from the cards, the briefs and the calibration report.

Prose has a hand-written home that regeneration keeps: `docs/kit/prose/<brick>.md`, optional,
with any of the level-2 sections Purpose, Biological source notes, Assembly notes, Known failure
modes, Worked example notes (another heading is an error). The generator inserts each section
under the matching place below, after the generated tables, and writes the placeholder only for
a section the file lacks. Example:
`docs/kit/prose/vertebra.md`.

Header table: family, status, the brick YAML, the CAD class (or the rule for a rule brick such
as `taper`), the MJCF hook.

A brick flagged `restricted: true` gets a page with the same headings and its name, family,
status, parameter names and decision entries only: no ranges, defaults, geometry numbers,
calibration values, archive results or card text. A card flagged `restricted: true` appears by
id and status only.

## Purpose

One generated sentence: the family and the YAML `biology` field (and its `notes` if any). What
the brick is for in the kit: writer pass.

## Biological source

The level-1 cards in the YAML `sources`, each with name, organism and status from
`grammar/blocks/index.yaml`, and its references (title, year, DOI or arXiv id) from the card's
front matter.

## Parameters

Table from the YAML `params`: name, range or enum options, default, unit (from the name suffix:
`_mm`, `_deg`, `_pct`, ...). Below it, the inline YAML comments per parameter (they carry the
range changes and their decision entries).

## Printing

- The YAML `printability` contract (minimum wall per material, overhang limit, orientation,
  notes, part orientations).
- The material profiles of the brick's materials from `hardware/print-profiles/materials.yaml`
  (process, filament, nozzle, process overrides) and the slicer-side parameters
  (`infill_pct`, `wall_loops`; `docs/kit/printing.md`).
- Support: no per-brick support fraction exists yet; the page lists the calibration coupon
  plates that carry the brick's coupons with their slicer estimates (time, grams, support grams,
  plate-level support fraction) from `hardware/calibration/coupon-plates/approval-requests*.md`.

## Assembly

Ports and interfaces from the YAML `ports` (2 mm pins, M3 bolts into heat-set inserts, tendon,
Dynamixel 3-pin cable, taxel cable, robot and host flanges; spec section 4.2), the interface notes
in `hardware/interfaces/`, the servo options of Dynamixel bricks from `hardware/servos.yaml`
(model, mass, stall torque at the supply voltage, connector, inventory), and the assembly guides
in `hardware/assembly/` of designs that use the brick. Assembly steps: writer pass.

## Calibration

- Every `hardware/calibration/params.yaml` leaf keyed by the brick (and its materials and
  servos), with its value and `source` (`default`, `default-law`, `default`,
  `datasheet`, `derived`, `fitted <date>`).
- The brick's coupons from `hardware/calibration/coupon-plates/manifest.yaml` (id, elite or
  fixed, test, held out, the params.yaml key it fits, design_id) and the `fits` and `accept`
  lines of `hardware/calibration/coupons.yaml`.
- Measured numbers and fidelity from `hardware/calibration/report.md` once Task 18 writes it.

## Elite archive

From `experiments/bricks/<brick>/elites.yaml`: evaluations, invalid count, seed, elites,
coverage, QD score, best fitness, the two descriptors; the heat map `heatmap.png`; the three
calibration elites; the best elite per descriptor row (row = d2 bin). Candidate archives under
`experiments/bricks/_candidates/` are listed, not summarised.

## Worked example

One design JSON that uses the brick (from `tests/fixtures/`, `tests/sim/data/` or
`experiments/bricks/_candidates/`; a printed design first, then one named after the brick), the
validate and compile commands, and the print logs in `hardware/prints/` of that design with the
final snapshot path (the snapshots live under `state/`, git-ignored, on the lab machine).

## Known failure modes

The five most frequent bench rejection reasons in `experiments/bricks/<brick>/evals.csv`
(numbers replaced by `#`), and up to six sentences from the linked decision entries that name
the brick and a failure word (extracted as written). The summary: writer pass.

## Decision entries

The `docs/decisions/` entries that created or changed the brick and why each is linked: the
brick named in the file name or first heading, cited in the brick YAML, the coupon decision in
`coupons.yaml`, the promotion entry that created it, the promotion entries that merged cards
into it, and the batch-0 entry for bricks built on batch-0 cards.
