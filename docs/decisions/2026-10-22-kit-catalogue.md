# 2026-10-22: the brick catalogue is generated from the committed sources

Plan Task 28 steps 1 and 2 (the catalogue template and its generator). Decided by an Opus
engineer on the Fable orchestrator's dispatch of 2026-10-22 morning. Open to change by Francis
and by the writer pass at G1. No Qwen run.

## Decision

1. `docs/kit/catalogue/_template.md` fixes the ten sections of a brick page, in order: purpose,
   biological source, parameters, printing, assembly, calibration, elite archive, worked example,
   known failure modes, decision entries. It says where each field comes from.
2. `scripts/make_catalogue.py` writes `docs/kit/catalogue/<brick>.md` for each of the 38 bricks
   of `grammar/bricks/`, the index `docs/kit/catalogue/README.md` (brick, family, status,
   parameter count, source count, archive coverage and best fitness, last decision entry) and
   `docs/kit/blocks.md` (the 2,467 cards of `grammar/blocks/index.yaml` by status: 18 promoted,
   166 merged with the target brick and variant, 154 parked and 73 rejected with the curator's
   reason, 2,056 verified without a decision; counts per batch 0 to 4).
3. The script writes every table itself and reads nothing outside git: no `state/`, `build/` or
   `scratchpad/`. Its output is byte-reproducible. The `catalogue-tables` Qwen job is optional
   (`--qwen`). It writes to `state/catalogue-qwen/` for comparison and never changes the
   committed pages. It was not run.

## What the generator reads

| Section | Source |
|---|---|
| Header, purpose, parameters, printing contract, ports | `grammar/bricks/<brick>.yaml` (parsed, plus the inline comments of `params:` and the decision files its comments cite) |
| Biological source | the YAML `sources`, `grammar/blocks/index.yaml`, each card's front matter (references) |
| Material profiles | `hardware/print-profiles/materials.yaml` |
| Support | the plate estimates in `hardware/calibration/coupon-plates/approval-requests*.md`, matched to the brick's coupons in `manifest.yaml` (plate-level; no per-brick support fraction exists) |
| Servos, interfaces, assembly guides | `hardware/servos.yaml`, `hardware/interfaces/*.md`, `hardware/assembly/*.md` (by design_id) |
| Calibration | `hardware/calibration/params.yaml` (every leaf keyed by the brick, its materials and its servos, with `source`), `coupon-plates/manifest.yaml`, `coupons.yaml` (`fits`, `accept`); `hardware/calibration/report.md` once it exists (not yet) |
| Elite archive | `experiments/bricks/<brick>/elites.yaml` and `heatmap.png`; candidate archives under `_candidates/` are listed by path |
| Worked example | design JSONs under `tests/fixtures/`, `tests/sim/data/`, `experiments/bricks/_candidates/` (a printed design first); `hardware/prints/*.yaml` by design_id (the snapshot paths only; the images are under `state/`, git-ignored) |
| Known failure modes | the five most frequent invalid reasons of `experiments/bricks/<brick>/evals.csv` (numbers as `#`); up to six sentences of the linked decision entries that name the brick and a failure word, extracted as written |
| Decision entries | `docs/decisions/*.md`: the brick in the file name or first heading (backticked names in the heading win), cited in the YAML or in `coupons.yaml`, the promotion entry that created it, the promotion entries that merged cards into it (the YAML block of each `*promotions*.md`, latest entry per card), the batch-0 entry for bricks on batch-0 cards |
| `blocks.md` | the index, the cards' `provenance.batch`, the promotion YAML blocks (target brick, variant, reason) |

A field without data says "not on record". On 2026-10-22: 16 bricks have no archive (the
mounts, `host_jaw`, `finger_root`, `palm`, `spool`, `route`, `taper`, `return_strip`,
`intervertebral`, `ratchet`, `link_loop`, `coupler`, `pad_miura`); 17 have no design JSON on
record (among them `tip_nail_scoop`, `pad_bristle`, `pad_scales`, `pad_pocket`, `jamming_string`,
`wrist`, `dxl_joint`, the passive wrists); 10 are in a printed design (`cfd08e0de7ef`, print
logs 2026-10-15-a and 2026-10-16-a); no brick has a measured calibration number.

## Left to the writer pass (G1)

The purpose in the kit, the assembly steps and the failure-mode summary say "to be written
(writer pass at G1)". The writer fills them from the cards, the briefs and the calibration
report. Generated sections stay generated. Writer prose needs a home that regeneration keeps,
for example a `prose:` block per brick read by the script. That choice is the writer's dispatch,
not this entry.

## Restricted rule

A restricted brick's page names the brick, its family, its status, its parameter names and its
decision entries. It carries no ranges, defaults, geometry numbers, calibration values, archive
results or card text. A restricted card appears by id and status only, both on the brick pages
and in `blocks.md`.

## Test

`tests/kit/test_kit_catalogue.py` (6 tests):
- regenerating into a temporary folder reproduces the committed files byte for byte, so a stale
  catalogue fails CI;
- every brick of the registry has a page and an index row;
- every page has the template's sections in order;
- a restricted page has no digits above its decision entries and names every parameter;
- restricted card names are absent from `blocks.md`;
- the card count matches the index.

## Regeneration

```
uv run python scripts/make_catalogue.py
uv run pytest -q tests/kit
```

Run both after any change to a brick YAML, a card, `params.yaml`, the coupons, an archive, a
fixture, a print log or a decision file name, and commit the result.

## Addendum, 2026-10-22: a home for writer prose

On the orchestrator's follow-up the same morning. Hand-written prose lives in
`docs/kit/prose/<brick>.md`. The file is optional and has level-2 sections Purpose, Biological
source notes, Assembly notes, Known failure modes and Worked example notes; any other heading
is an error. `scripts/make_catalogue.py` reads the file and puts each section under the
matching place of the generated page, after the generated tables. It writes "to be written
(writer pass at G1)" only for a section the file lacks. The script never writes the prose
files, so regeneration keeps them, and the writer at G1 edits these files, not the pages.

Restricted bricks ignore prose files: their pages stay at name, family, status, parameter
names and decision entries.

Seeded example: `docs/kit/prose/vertebra.md`, from facts already in the repository, each with
its file. It covers the purpose, the P5 lineage, the bench build without loops, the pin-hole
reaming and these failure modes:
- the missing moment arm;
- the hub collision above 50 % of the pull;
- taut loops fighting the tendon;
- the lock and relief clearance;
- the glued strip acting as a tension member.

Tests in `tests/kit/test_kit_catalogue.py` (8 now):
- the byte-identity test covers the vertebra page with its prose;
- every section of every prose file appears verbatim on its page;
- the placeholder count equals the number of sections the file lacks;
- a restricted brick's page carries no prose;
- an unknown section fails.
