# Experiments

Folder names as the code writes them (aligned 2026-10-20,
`docs/decisions/2026-10-20-prereg-code-alignment.md`).

- `brief.md`: the cycle-1 design brief (also the workers-only arm's directive every round).
- `scout/`: scouting briefs and batches (cards, `dropped.csv`, `ranked.csv`).
- `bricks/`: per-brick MAP-Elites archives per family (`bench.yaml`, one folder per brick),
  before and after the calibration fit, with heat maps.
- `calibration/`: calibration measurements and fits (the first finger's curl, the coupons).
- `sim/`: dated simulation studies (`<date>-<topic>/`: protocol diagnoses, pad size, cloth
  sheet, fixture twin, media models, masses).
- `mass-model/`: slicer part masses against the mass model.
- `dashboard/`: image audits and reviews for the dashboard.
- `prereg/`: pre-registration (`prereg-v1-draft.md`, `score-weights.yaml`), frozen by tag
  `prereg-v1`, amendments as dated files.
- `rounds/`: agent rounds `round-01` to `round-10` (`biogripper/agents/rounds.py`), each with
  the lead's directive, the workers' proposals, the funnel survivors and statistics, the
  selection (with optional reserves), the results and `summary.json` (replacements of
  selected designs that failed DfM included); `agent-results.csv`, `funnel.csv`, `qd.csv`,
  `designs/`, `isolation-audit.txt`.
- `archive/`: composition archives over the 150 cells and the descriptor files
  (`descriptors.yaml`, the b3 probe surveys). Per arm: `team/` (the agent arm, during the
  rounds); `blind/`, `map_elites/`, optional `workers/` and `library/`, written only after
  round 10 (`biogripper/grammar/cli.py` `arm` commands).
- `arms/`: `blind-results.csv`, `map_elites-results.csv`, optional `workers-results.csv` and
  the `workers/` round folders of the workers-only arm, `library-results.csv` of the
  2,000-evaluation library run; created only after round 10, never shown to the lead or the
  workers.
- `shortlist.md`, `finger-proofs.md` and `shortlist-approved.md` (Francis's approval, required
  by `/print-queue`), `print-queue.csv`.
- `trials/`: fixture poses and platform heights, sessions, order, sheets, logs, coverage
  photos, second-rater files; locked by tag `data-lock`.
- `analysis/`: summary, QD metrics, tables, figures.
- `usage.csv`: tokens per role and model, `qwen-task` runs included.

Raw videos and photos stay on Mammoet and OneDrive.
