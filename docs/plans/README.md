# Plan overview: tasks, gates, who executes

The full plan with steps, tests and code is `2026-10-03-biogripper-grammar-plan.md` (revised
2026-10-05 and 2026-10-14). The team is in `agents/README.md`; the living Research Plan is
`docs/research-plan.md` and the task tracker `docs/tasks.xlsx`, both kept by the orchestrator.
Gates: G0 2026-10-31, G1 2026-11-30, G2 2026-12-20, G3 2027-01-31, G4 2027-02-22, submission
2027-03-01.

| Task | Title | Gate | Who executes | Agents and jobs inside |
|---|---|---|---|---|
| 1 to 3 | Scaffold, agents, skills | done 2026-10-03 | Fable with Francis | none |
| 3b | Phase 0 revision after the brainstorm | done 2026-10-05 | Fable | none |
| 3c | Adoption of the ops spec and the project brief | done 2026-10-14 | Opus with Raman | none |
| 4 | Environment on Mammoet, vLLM with tool calling, pyribs, throughput bench | G0 | Opus | qwen bench |
| 4b | Operations: Slack channels, investigator, reporter, Research Plan, tasks.xlsx, GPU window, print log | G0 | orchestrator | investigator, reporter |
| 5 | Sim back-end spike with the arm scene, Genesis against MuJoCo, decision | G0 | sim-engineer | none |
| 6 | Design schema and design_id, Dynamixel nodes | G0 | Opus | none |
| 7 | Brick registry, statuses, sources, blocks index | G0 | Opus | none |
| 8 | Production rules, mutation, crossover | G0 | Opus | none |
| 9 | Validators including frozen library, reachability and payload | G0 | Opus | none |
| 10 | Blind sampler and MAP-Elites | G0 | Opus | none |
| 11 | CAD base, vertebra template, assembly, channel ports | G0 | cad-engineer | none |
| 12 | Remaining CAD templates (bristle pad, wrist, `dxl_joint`, `dxl_wrist`) | G0 | cad-engineer | none |
| 13 | Slicing through slice.sh, printing through the bambu tools | G0 | Opus | none |
| 14 | MJCF generator: static platform, UR5e, Kinova option, Robotiq host, wrist | G0 | sim-engineer | none |
| 14b | Brick benches and per-brick MAP-Elites | G1 | sim-engineer | none |
| 15 | Qwen one-shot client, qwen-task wrapper, jobs, usage log, DfM critic | G0 | Opus | dfm-summary, critic-explain |
| 16 | Brick scouting pipeline, batch 0 and batch 1, promotions | G0 | Opus build, then /scout-bricks | brick-curator, scout-worker runs, verify, rank |
| 17 | First printed vertebral finger under the print workflow, gate G0 | G0 | lab, orchestrator | reviewer |
| 18 | Calibration on elite coupons, wiping coupon, media models, fits, archive re-run | G1 | sim-engineer, lab | /calibrate-brick |
| 19 | Task set, fixtures, digital twins, procurement | G1 | Opus, Remko | none |
| 20 | Sim protocol on the arm, metrics, score, descriptors, archive, QD metrics, Pareto | G1 | sim-engineer | none |
| 21 | Round orchestration: lead on the archive, swarm, funnel, selection | G1 | Opus | design-lead, designer-worker, critic-explain |
| 22 | Print-readiness critic: servo margin, mass, reachability | G1 | Opus | assembly-guide |
| 23 | Library freeze, pre-registration with QD, sensing, wrist exit, gate G1 | G1 | experiment-registrar, orchestrator | reviewer |
| 24 | Ten agent rounds, isolation audit, MAP-Elites and blind arms, optional workers arm, library run of 2,000 | G2 | /design-round per round | design-lead, designer-worker, dfm-summary, results-table |
| 25 | Shortlist from three b1 cells, finger proofs, panel trio, approval, print queue | G2 | Opus, lab, orchestrator | panel trio, assembly-guide |
| 26 | Print, assemble, fixtures, primitives, baselines, UR5e on the platform | G3 | lab, Remko | assembly-guide |
| 27 | Trial sessions, coverage scoring, data lock, gate G3 | G3 | lab runner, second rater | trial-sheet, coverage script, reviewer |
| 28 | Library and kit documentation with archives | G3 | writer, copy-editor | catalogue-tables |
| 29 | Analysis, QD metrics, tables, figures | G4 | experiment-registrar | reviewer on summary |
| 30 | Paper, video, full panel, submission | G4 | writer, orchestrator | full panel, copy-editor |

"Opus" in the fourth column means an implementation dispatch on Opus following the task's
steps; "lab" means hands-on work by Francis, Remko Proesmans, Raman or the trial runner;
"orchestrator" is the Fable main session. Human decisions go through `#request`.
