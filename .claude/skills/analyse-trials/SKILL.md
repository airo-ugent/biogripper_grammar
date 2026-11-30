---
name: analyse-trials
description: Analyse the locked trial data, the search arms and the archives against the pre-registration; produce summary, QD metrics, tables and figures. Usage /analyse-trials
---
# Analyse trials

Precondition: tag `data-lock` exists. Numbers come only from locked data and the committed
round results.

1. `uv run biogripper analyse trials` writes to `experiments/analysis/`:
   `tables/per_gripper.csv` (success with Wilson intervals), `tables/per_task.csv`
   (per-pair success and quality and the exact paired test of each printed design against
   each baseline), `tables/sim_real.csv` (Spearman over the 24 surface and instrument
   design-pair pairs with rho, p and n), `tables/raters.csv` (Cohen's kappa on the 20%
   sample), `tables/conformance.csv` (force-band conformance against coverage on the surface
   family), `tables/search.csv` (per arm after each batch of 10 simulated candidates: QD-score,
   coverage of the 150 cells, best score, mean score; agent team, MAP-Elites, blind and, if
   run, workers-only; H2 decision values at 100), `tables/archive_cells.csv` (per cell the
   elite of each arm, of the library run and of the union), `tables/bricks.csv` (per brick
   family: coverage and QD-score of its archive before and after the calibration fit),
   `tables/pareto.csv` (Pareto fronts), `tables/funnel.csv`, `tables/usage.csv` (tokens and
   wall-clock per arm and role, `qwen-task` runs included).
2. Figures to `experiments/analysis/figures/`: per-gripper success with intervals;
   per-pair heatmap by family; sim-versus-real scatter with rho; the two Pareto fronts;
   QD-score, coverage and best score against simulated candidates per arm; archive heat maps
   (b2 x b3 per b1 class) per arm and for the library run; per-brick archive heat maps before
   and after the fit; funnel statistics per round; conformance against coverage;
   tokens per arm. Dataviz rules of the Clairo repo apply.
3. Dispatch `experiment-registrar` to write `summary.md`: each hypothesis with its
   pre-registered decision rule, the numbers, and "supported" or "not supported"; the media
   family reported separately; every number with its file path.
4. Dispatch `reviewer` on `summary.md` before anything reaches the writer.
5. Commit. The orchestrator may post the figures to `#show-and-tell`, leaving out any figure
   that shows a restricted brick. The analysis runs on the CPUs.
