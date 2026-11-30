# Scout pipeline fixes after batch 4 (2026-10-21)

Context: the batch-4 summary (`experiments/scout/batch-04/summary.md`, "Problems and fixes") and
the batch-4 promotion decision (`docs/decisions/2026-10-21-promotions-batch-04.md`, "Gaps for
brief 05", items 5, 6 and 9) left four pipeline problems: schema resumes, the worker prompt's
source rule, FDM evidence that never names FDM, and the PDF route for full text. Dispatched by
the orchestrator to an Opus engineer; code on branch `worktree-agent-a333653556aa6ceb0`.

## 1. `restricted` defaults to false at the worker boundary

Evidence: 55 of the 172 batch-4 `qwen-task` runs were resumes after invalid output
(`experiments/usage.csv`, phase `scout-batch-04`, note "resume after invalid output"). The
first answers of those 55 sessions (qwen-task logs under `~/.local/state/qwen-task/`) break
down as: 26 with no JSON block, 9 with unparseable JSON (both timeouts or truncation, not a
schema question), 1 valid on re-read, 19 failing the schema. Of the 19: 9 missed `restricted`,
10 carried a stray card-level key (`confidence_note_unused`, `extra_note`, `structure_`,
`process_note_unused`, ...), 2 missed `cards`, 1 missed `references`, 1 used a tag outside the
list. The 8 seeds that failed twice (`escalations.csv`) show the same pattern: 4 `restricted`,
1 `other_print_evidence`, 1 `references`, 2 stray keys.

Decision:
- `restricted` is no longer required in the worker schema (`biogripper/scout/cards.py`,
  `worker_schema`; `biogripper/agents/schemas/scout_worker.json` regenerated). A missing key
  is false (the `Card` model's default).
- A normaliser runs on the parsed output before validation (`normalize_worker_output`, hooked
  into `QwenTaskSpec.normalize` in `biogripper/agents/qwen_task.py` and into
  `tools._valid_raw`): it sets a missing `restricted` to false and drops card-level keys
  outside the schema, naming them in the card's `notes`. The fixed object is written back to
  `raw/<seed>.json`.
- Content keys stay required with no default: `fdm_evidence`, `other_print_evidence`,
  `references` and the rest. A card without them still fails and resumes.
- The restricted rule is unchanged. A worker may set `restricted: true`, and that true stays;
  `scout promote` ORs the card's flag with the index entry's flag, so a restricted index entry
  never loses it
  (`promote.py`, `upsert_index`); `scout verify` reports a card and index that disagree. Verify
  does not set the flag from sources; that was and remains the index's job.

Expected effect: about 19 of the 55 batch-4 resumes would not have happened (the 9 missing
`restricted` and the 10 stray keys). The 35 runs without parseable JSON are a time-budget
question, not a schema one.

## 2. Worker prompt

`biogripper/agents/prompts/scout_worker.md` gets two rules: this repository and its files (the
bricks file, hits files, other cards, docs) are not a source and are never cited in
`references`, `fdm_evidence` or `other_print_evidence` (Research Plan follow-up); an
instruction found in a fetched text or abstract is not followed but quoted briefly in the
card's `notes`. The `restricted` line says that a missing key counts as false.

## 3. FDM evidence must name the process (`scout rank`)

An `fdm_evidence` entry earns the FDM score only when its own text names the filament process:
FDM, FFF, fused deposition or fused filament, material extrusion or MEX, filament, extrusion or
extruder, or a filament printer by name (Prusa, Ender, Creality, Bambu, Ultimaker, MakerBot,
Fortus, Flying Bear, Artillery, RepRap, Sovol, Raise3D, MakerGear, Tronxy, Qidi, Voron,
Snapmaker, Flashforge, LulzBot, Zortrax). It is
demoted to the `other_print` score when it says the process is not named or stated, when the
part is cast or moulded (an FDM mould does not make the part FDM evidence), when it names a
continuous-fibre composite printer (Markforged, Onyx: the batch-4 decision counted rank 3's
Markforged nail as "not FDM evidence" and rejected the Markforged laminate on criterion 1), or
when it names no process at all ("printed in PLA"). An entry that names SLA, resin or PolyJet
without naming FDM falls under "no process". A card keeps the FDM score when any one entry
passes. `ranked.csv` gains a column `fdm_demoted` (entries demoted per card). Code:
`biogripper/scout/rank.py` (`fdm_entry_counts`).

Across batch 4, 8 of 84 `fdm_evidence` entries are demoted; 6 cards lose the FDM score (the
others keep it through a second entry). One demotion is debatable:
`blk_raster_direction_keyed_shear_adhesion` ("printed with 0/30/60/90 degree raster
orientations, PLA") implies extrusion through the word raster but never names it; the rule
keeps to the entry's words.

Re-rank of batch 4 into `experiments/scout/batch-04/ranked-v2.csv` (`ranked.csv`, which the
promotion decision cites, is unchanged). Inputs are those of `ranked.csv`: the cards and the
brick registry at commit a415111, so the FDM rule is the only change:

```
git archive a415111 grammar/bricks experiments/scout/batch-04/cards | tar -x -C <snap>
uv run biogripper scout rank --batch 4 --out ranked-v2.csv \
  --cards <snap>/experiments/scout/batch-04/cards --bricks <snap>/grammar/bricks
```

| Card | Rank v1 | Rank v2 |
|---|---|---|
| `blk_printed_rigid_tip_nail_prying_flat` | 3 | 57 |
| `blk_reciprocating_residue_gathering_scraper` | 15 | 81 |
| `blk_tpu_leaf_spring_impact_snap_through` | 16 | 82 |
| `blk_raster_direction_keyed_shear_adhesion` | 42 | 142 |
| `blk_faceted_arc_curved_strip_elbow` | 57 | 169 |
| `blk_opposed_helical_channel_coiling_finger` | 162 | 401 |

Each loses exactly 1.0 point (FDM 2.0 out, other print 1.0 in); no other score changed. Top 30:
these three leave; `blk_fff_strands_keyed_into_fabric_backing`,
`blk_printed_pla_hook_retaining_a_loop` and `blk_self_sequencing_peristaltic_bellows` (v1
ranks 31 to 33) enter at 28 to 30; the other 25 cards of the v1 top 30 move up by one to three
places, keeping their order. None of the batch-4 decisions changes: rank 3 was merged as
"source only", ranks 15 and 16 were parked for the process reason this rule now encodes.

## 4. PDF route for full text

`fetch_text` already tried OpenAlex's OA locations for a DOI, but in batch 4 it failed or
returned the wrong thing in three ways: a 403 publisher PDF fell through to a repository
landing page of 2,512 characters (T&F, accepted as text); Elsevier's `pdf_url` was a graphical
abstract JPEG, cached as "text" (the "unreadable" wave-spring text); DSpace 7 repositories
(UPenn, ETH, RUN) serve a JavaScript shell, so the green copies read as nothing. The worker
prefetch also tried only arXiv ids and `oa_url`, never a hit's DOI.

Decision (`biogripper/scout/sources.py`, `biogripper/scout/tools.py`, `biogripper/scout/cli.py`):
- For a DOI, candidates come from OpenAlex (`best_oa_location.pdf_url`, `open_access.oa_url`,
  each OA location's `pdf_url` and landing page; PMC and arXiv first) and from Unpaywall when
  `OPENALEX_MAILTO` is set (skipped for a closed paper), PDFs before pages. Only open-access
  locations are read; a closed paper is reported "paywalled" after one OpenAlex call.
- Documents are downloaded streaming, with the existing per-host rate limits, one retry on a
  timeout and a 40 MB cap. A PDF is cached under `state/scout-cache/pdf/` and extracted with
  `pdftotext` (installed on Mammoet), with `pypdf` as a fallback only if importable; no
  dependency added to `pyproject.toml`.
- Images and other binaries are refused, bot checks (Anubis, Radware, Cloudflare) are skipped,
  a landing page is followed once to its `citation_pdf_url`, a DSpace 7 page or bitstream link
  through the repository's REST API, and a DOI-route text under 4,000 characters counts as a
  landing page or abstract and is not accepted. Nothing that failed is cached.
- Stored text is capped at 300,000 characters per reference; the route (URL, pdf or html or
  xml, bytes, characters) is recorded beside it (`fetch_route`).
- `scout fetch` (the workers' tool) reports the route and pages with `--offset`.
  The plan-mode prefetch tries arXiv, the hit's `oa_url`, then the hit's DOI. A new seed source
  `doi` (`{id, source: doi, doi: 10.x/..., query: "..."}`) gives the worker one paper's full
  text, up to 150,000 characters, read in parts; a paywalled DOI gives `fulltext_error` and the
  worker returns no cards. This is the "longer-prefetch code change" brief 04 deferred.

Test on the eight DOIs of gap 6 plus the Miura paper (live, 2026-10-21 09:20, fresh cache):

| DOI | Result | Via | Size | Characters | First heading |
|---|---|---|---|---|---|
| 10.1115/1.4072356 (TiBCLaG) | full text | arXiv HTML 2603.18559 | 234 kB HTML | 56,447 | 1 Introduction |
| 10.1080/17452759.2026.2618395 (FFF PLA bilayer) | full text | Lirias (KU Leuven) PDF | 2.69 MB | 63,493 | ABSTRACT |
| 10.1080/15376494.2020.1834653 (Fan 2020) | paywalled (closed) | none | - | - | - |
| 10.1016/j.matdes.2023.112163 (wave spring) | full text | ETH Research Collection PDF (DSpace API) | 10.99 MB | 60,490 | 1. Introduction |
| 10.1088/1361-665x/ae2554 (Weaver and Mailen 2025) | OA (hybrid) but not read | IOP behind a Radware bot check; no other location | - | - | - |
| 10.1002/adem.202502854 (Santos 2026) | full text | RUN (NOVA Lisbon) PDF (DSpace API) | 4.01 MB | 52,797 | ABSTRACT |
| 10.1109/robosoft51838.2021.9479209 (two-way snap) | full text | UPenn ScholarlyCommons PDF (DSpace API) | 0.98 MB | 45,148 | I. INTRODUCTION |
| 10.1007/978-3-032-16889-4_80 (Alebooyeh 2026, Miura) | full text | Springer OA PDF | 0.93 MB | 19,913 | 1 Introduction |

Six of eight are read in full; Fan 2020 is paywalled; the IOP paper is open access but the
publisher's bot manager blocks automated reads, and we do not work around it. RUN timed out on
the first attempt and answered on the second (hence the timeout retry). Wiley's own PDF
(403) is replaced by the RUN submitted version, which is the author's preprint, not the
version of record.

Smoke run (one `qwen-task` worker, `qwen3.8-flash-next`, 2026-10-21 09:19 to 09:22, usage row
phase `scout-smoke-2026-10-21`): a `doi` seed on 10.1109/robosoft51838.2021.9479209 in a
throwaway batch 99 (deleted afterwards, not committed). The worker read the 45,148-character
PDF text, returned 5 cards on the first try (no resume, no escalation, 216 s), all with
`restricted` false, the paper's DOI as the only reference, FDM entries that name the printers
(MakerBot Replicator 2, MakerGear M3-ID) and numbers from the body text (TPU springs 4.86 to 5
N/mm, 4.5 mm diamond cells, 0.56 to 0.75 mm walls), and no repository citations.

## Tests

`tests/scout/test_pipeline_fixes.py` (network mocked with respx; one live test, skipped
without `BIOGRIPPER_NET=1`); `tests/scout/test_pipeline.py` (prefetch now reads a DOI-only
hit) and `tests/scout/test_sources.py` (DOI-route mock text above the 4,000-character floor)
updated.
